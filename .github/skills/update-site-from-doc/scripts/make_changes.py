#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Generate CHANGES.html (page map + per-page diffs) for the offline review zip.

Usage: make_changes.py --review review.yml --out CHANGES.html [--base origin/main] [--head HEAD]

Pages and their status come from mkdocs.yml and git; review.yml (written by the
agent, kept outside the repository) adds the summaries and review points:

  source: {previous: V1P2, new: V1P3}
  pages:
    docs/index.md: {doc_section: "1.0", summary: ["..."]}
  other_files:
    mkdocs.yml: "..."
  review_points: ["..."]

Text may use `code` spans; everything else is HTML-escaped.
"""
import argparse
import difflib
import html
import re
import subprocess
from datetime import date

import yaml

STATUS = {'A': 'New', 'M': 'Updated', 'D': 'Removed', 'R': 'Renamed'}
BADGE = {'New': 'new', 'Updated': 'upd', 'Removed': 'rem', 'Renamed': 'upd', 'Unchanged': 'unc'}


def git(repo, *args):
    r = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def text(s):
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', html.escape(str(s)))


def walk(nav, parents=()):
    for item in nav or []:
        if isinstance(item, str):
            yield parents, item, item
        elif isinstance(item, dict):
            for title, val in item.items():
                if isinstance(val, str):
                    yield parents, title, val
                else:
                    yield from walk(val, parents + (title,))


def nav_pages(repo, rev):
    cfg = yaml.safe_load(git(repo, 'show', f'{rev}:mkdocs.yml')) or {}
    pages = []
    for parents, title, path in walk(cfg.get('nav')):
        if path.endswith('.md') and '://' not in path:
            pages.append((' \u203a '.join(parents) or title, title, 'docs/' + path))
    return pages


def changes(repo, base, head):
    result = {}
    for line in git(repo, 'diff', '--name-status', '-M', base, head).splitlines():
        parts = line.split('\t')
        code = parts[0][0]
        if code == 'R':
            result[parts[2]] = ('Renamed', parts[1])
        else:
            result[parts[1]] = (STATUS.get(code, 'Updated'), parts[1])
    return result


def html_path(md):
    return md[len('docs/'):-len('.md')] + '.html'


def anchor(md):
    return re.sub(r'[^a-z0-9]+', '-', md.lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--base', default='origin/main')
    ap.add_argument('--head', default='HEAD')
    ap.add_argument('--review', required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args()

    with open(args.review, encoding='utf-8') as f:
        review = yaml.safe_load(f) or {}
    notes = review.get('pages') or {}
    source = review.get('source') or {}
    rev = git(args.repo, 'rev-parse', '--short', args.head).strip()
    branch = git(args.repo, 'rev-parse', '--abbrev-ref', args.head).strip()
    changed = changes(args.repo, args.base, args.head)

    pages = nav_pages(args.repo, args.head)
    listed = {p for _, _, p in pages}
    for section, title, path in nav_pages(args.repo, args.base):
        if path not in listed and changed.get(path, ('',))[0] == 'Removed':
            pages.append((section, title, path))
            listed.add(path)

    differ = difflib.HtmlDiff(tabsize=4, wrapcolumn=80)
    rows, diffs = [], []
    for section, title, path in pages:
        status, old_path = changed.get(path, ('Unchanged', path))
        note = notes.get(path) or {}
        items = note.get('summary') or []
        link = (f'{html.escape(title)} <span class=muted>(removed)</span>' if status == 'Removed'
                else f'<a href="{html_path(path)}">{html.escape(title)}</a>')
        summary = ('<ul>' + ''.join(f'<li>{text(i)}</li>' for i in items) + '</ul>' if items
                   else '<span class=muted>No changes</span>' if status == 'Unchanged' else '')
        diff_link = f'<a href="#{anchor(path)}">diff</a>' if status != 'Unchanged' else ''
        rows.append(f'<tr><td>{html.escape(section)}</td><td>{link}</td>'
                    f'<td><span class="badge {BADGE[status]}">{status}</span></td>'
                    f'<td>{text(note.get("doc_section", ""))}</td><td>{summary}</td><td>{diff_link}</td></tr>')
        if status != 'Unchanged':
            old = git(args.repo, 'show', f'{args.base}:{old_path}').splitlines()
            new = git(args.repo, 'show', f'{args.head}:{path}').splitlines()
            table = differ.make_table(old, new, f'{args.base} (live site)', f'{rev} (update)',
                                      context=True, numlines=2)
            diffs.append(f'<h3 id="{anchor(path)}">{html.escape(section)} \u203a {html.escape(title)} '
                         f'<span class="badge {BADGE[status]}">{status}</span> <code>{path}</code></h3>'
                         f'{table}<p><a href="#top">&uarr; back to page map</a></p>')

    other_notes = review.get('other_files') or {}
    other = ''.join(
        f'<tr><td><code>{html.escape(p)}</code></td><td>{s}</td>'
        f'<td>{text(other_notes.get(p, ""))}</td></tr>'
        for p, (s, _) in sorted(changed.items()) if p not in listed)
    points = ''.join(f'<li>{text(p)}</li>' for p in review.get('review_points') or [])
    title = f"{source.get('previous', '?')} \u2192 {source.get('new', '?')}"

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Intel-wireless docs - {html.escape(title)} changes</title>
<style>
body {{ font-family: -apple-system, "Segoe UI", Roboto, sans-serif; margin: 24px 40px; color: #222; }}
h1 {{ color: #0071c5; margin-bottom: 4px; }}
h2 {{ border-bottom: 2px solid #0071c5; padding-bottom: 4px; margin-top: 36px; }}
h3 {{ margin-top: 32px; }}
.muted {{ color: #888; }}
table.map, table.other {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
table.map th, table.map td, table.other th, table.other td {{ border: 1px solid #ccc; padding: 6px 8px; vertical-align: top; }}
table.map th, table.other th {{ background: #f0f4f9; text-align: left; }}
table.map ul {{ margin: 0; padding-left: 18px; }}
.badge {{ padding: 2px 8px; border-radius: 10px; font-size: 12px; font-weight: 600; white-space: nowrap; }}
.new {{ background: #e3f6e3; color: #1b6e1b; }} .upd {{ background: #fff3d6; color: #8a5a00; }}
.rem {{ background: #fde2e2; color: #a12020; }} .unc {{ background: #eee; color: #666; }}
.info {{ background: #f0f4f9; border-left: 4px solid #0071c5; padding: 10px 14px; }}
table.diff {{ font-family: Consolas, monospace; font-size: 12px; border: 1px solid #ccc; border-collapse: collapse; width: 100%; }}
table.diff td {{ padding: 1px 4px; vertical-align: top; white-space: pre-wrap; }}
table.diff th {{ background: #f0f4f9; padding: 4px; }}
.diff_header {{ background: #f7f7f7; color: #999; text-align: right; }}
td.diff_next {{ display: none; }}
.diff_add {{ background: #d8f5d8; }} .diff_chg {{ background: #fff1b8; }} .diff_sub {{ background: #fcd4d4; }}
</style></head><body>
<h1 id="top">Intel-wireless docs &ndash; {html.escape(title)}</h1>
<p class="muted">Branch <code>{html.escape(branch)}</code> at <code>{rev}</code>, compared with <code>{html.escape(args.base)}</code> (live site).
Generated {date.today().isoformat()}.</p>
<div class="info">Open <a href="index.html">index.html</a> to browse the updated site. Use the page map to jump to a page or to its diff.
In the diffs: <span class="diff_add">green</span> = added, <span class="diff_sub">red</span> = removed, <span class="diff_chg">yellow</span> = changed text within a line.</div>
<h2>Page Map</h2>
<table class="map"><tr><th>Menu Section</th><th>Page</th><th>Status</th><th>Document Section</th><th>Changes</th><th>Diff</th></tr>
{''.join(rows)}
</table>
<h2>Other Files</h2>
<table class="other"><tr><th>File</th><th>Status</th><th>Change</th></tr>{other or '<tr><td colspan=3 class=muted>None</td></tr>'}</table>
<h2>Points for Review</h2>
<ul>{points or '<li class=muted>None</li>'}</ul>
<h2>Page Diffs</h2>
<p class="muted">Diffs show the Markdown source of each page, with 2 lines of context around each change.</p>
{''.join(diffs) or '<p class=muted>No page changes.</p>'}
</body></html>
"""
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f'CHANGES.html: {sum(1 for r in rows if "badge unc" not in r)} changed pages, {args.out}')


if __name__ == '__main__':
    main()
