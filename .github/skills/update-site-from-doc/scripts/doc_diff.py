#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Section-level diff of two guidance document revisions converted by docx_to_md.sh.

Usage: doc_diff.py <previous-dir> <new-dir> [-o report.md]

Sections are keyed by their heading path, so renamed or moved sections show up
as renames when their content is similar. Images are compared by content hash,
so renumbered images are not reported as changes.
"""
import argparse
import difflib
import hashlib
import os
import re
import sys

HEADING = re.compile(r'^(#{1,6})\s*(.*?)\s*$')
IMAGE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)[^)]*\)')
FRONT = '(front matter: cover, legal notice, revision history, contents - not published)'
RENAME_RATIO = 0.45  # calibrated on V1P0 -> V1P2: true renames >= 0.45, false matches below


def md5(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()


def norm_title(title):
    title = re.sub(r'<[^>]+>', '', title)
    title = re.sub(r'^\d+(\.\d+)*\s+', '', title)
    title = re.sub('[\u2010-\u2015]', '-', title)
    title = re.sub(r'[\s.:]+$', '', title)
    return re.sub(r'\s+', ' ', title).strip()


def clean(line, media_dir):
    def image(m):
        path = m.group(1)
        if not os.path.isabs(path):
            path = os.path.join(media_dir, path)
        h = md5(path)[:8] if os.path.exists(path) else 'missing'
        return f'[image md5:{h}]'

    line = IMAGE.sub(image, line)
    line = re.sub(r'<[^>]+>', ' ', line).replace('\u200b', '')
    if re.fullmatch(r'[\s|:-]*', line):
        return ''
    return re.sub(r'\s+', ' ', line).strip()


def parse(doc_dir):
    """Return {heading path: [lines]} in document order."""
    sections = {FRONT: []}
    stack = []
    key = FRONT
    with open(os.path.join(doc_dir, 'doc.md'), encoding='utf-8') as f:
        for raw in f:
            m = HEADING.match(raw)
            if m:
                title = norm_title(m.group(2))
                if title:
                    level = len(m.group(1))
                    stack = [s for s in stack if s[0] < level] + [(level, title)]
                    key = ' > '.join(t for _, t in stack)
                    while key in sections:
                        key += ' (2)'
                    sections[key] = []
                continue
            line = clean(raw, doc_dir)
            if line:
                sections[key].append(line)
    return sections


def images(doc_dir):
    media = os.path.join(doc_dir, 'media')
    result = {}
    if os.path.isdir(media):
        for name in sorted(os.listdir(media)):
            result.setdefault(md5(os.path.join(media, name)), name)
    return result


def similarity(a, b):
    return difflib.SequenceMatcher(None, '\n'.join(a), '\n'.join(b)).ratio()


def rename_score(old_key, old_lines, new_key, new_lines):
    title = difflib.SequenceMatcher(None, old_key.split(' > ')[-1].lower(),
                                    new_key.split(' > ')[-1].lower()).ratio()
    if not old_lines or not new_lines:
        # Empty chapter headings: only a near-identical title counts.
        return title if title >= 0.8 and not (old_lines or new_lines) else 0.0
    return (title + similarity(old_lines, new_lines)) / 2


def udiff(a, b):
    return '\n'.join(difflib.unified_diff(a, b, 'previous', 'new', n=1, lineterm=''))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('previous')
    ap.add_argument('new')
    ap.add_argument('-o', '--output')
    args = ap.parse_args()

    old, new = parse(args.previous), parse(args.new)
    old_by_lower = {k.lower(): k for k in old}
    pairs = {k: old_by_lower[k.lower()] for k in new if k.lower() in old_by_lower}
    removed = [k for k in old if k not in pairs.values()]
    added = [k for k in new if k not in pairs]
    changed = [k for k in pairs if old[pairs[k]] != new[k]]
    unchanged = [k for k in pairs if old[pairs[k]] == new[k]]

    scores = sorted(((rename_score(r, old[r], a, new[a]), r, a) for r in removed for a in added),
                    reverse=True)
    renamed = []
    for score, r, a in scores:
        if score < RENAME_RATIO:
            break
        if r in removed and a in added:
            renamed.append((r, a))
            removed.remove(r)
            added.remove(a)

    old_img, new_img = images(args.previous), images(args.new)

    out = [f'# Document diff: {args.previous} -> {args.new}', '',
           f'Sections: {len(changed)} changed, {len(renamed)} renamed/moved, '
           f'{len(added)} added, {len(removed)} removed, {len(unchanged)} unchanged.', '',
           'Heavily rewritten sections may still appear as a removed + added pair; '
           'compare Removed and Added Sections before treating content as new.', '',
           '## Images', '']
    for h, name in new_img.items():
        state = 'unchanged' if h in old_img else 'NEW'
        out.append(f'- {state}: md5:{h[:8]} new file media/{name}'
                   + (f' (previous media/{old_img[h]})' if h in old_img else ''))
    for h, name in old_img.items():
        if h not in new_img:
            out.append(f'- REMOVED: md5:{h[:8]} previous file media/{name}')

    out += ['', '## Added Sections', '']
    for k in added:
        out += [f'### {k}', '', '```', *new[k], '```', '']
    out += ['## Removed Sections', '']
    for k in removed:
        out += [f'### {k}', '', '```', *old[k], '```', '']
    out += ['## Renamed or Moved Sections', '']
    for r, a in renamed:
        out += [f'### {r}', f'-> {a}', '']
        if old[r] != new[a]:
            out += ['```diff', udiff(old[r], new[a]), '```', '']
    out += ['## Changed Sections', '']
    for k in changed:
        title = k if pairs[k] == k else f'{pairs[k]} -> {k}'
        out += [f'### {title}', '', '```diff', udiff(old[pairs[k]], new[k]), '```', '']
    out += ['## Unchanged Sections', ''] + [f'- {k}' for k in unchanged]

    text = '\n'.join(out) + '\n'
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f'Report: {args.output} ({len(changed)} changed, {len(renamed)} renamed, '
              f'{len(added)} added, {len(removed)} removed)')
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
