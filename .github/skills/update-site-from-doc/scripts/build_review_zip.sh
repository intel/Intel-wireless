#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-only
# Build an offline review zip of the committed site (HEAD), with CHANGES.html.
# Usage: build_review_zip.sh <review.yml> <output.zip> [base-ref]
# Only committed files are used, so untracked files in docs/ never leak into the zip.
set -euo pipefail

if [[ $# -lt 2 ]]; then
    echo "Usage: $0 <review.yml> <output.zip> [base-ref]" >&2
    exit 2
fi

review=$(readlink -f "$1")
out=$(readlink -f "$2")
base=${3:-origin/main}
scripts=$(dirname "$(readlink -f "$0")")
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

mkdir "$work/src"
git -C "$repo" archive HEAD | tar -x -C "$work/src"

# Page links as .html files, so the site opens from disk without a web server.
printf 'INHERIT: mkdocs.yml\nuse_directory_urls: false\n' > "$work/src/.review-mkdocs.yml"
(cd "$work/src" && mkdocs build --strict -q -f .review-mkdocs.yml -d "$work/site")

python3 "$scripts/make_changes.py" --repo "$repo" --base "$base" --head HEAD \
    --review "$review" --out "$work/site/CHANGES.html"

# 404.html links to absolute site paths by design; it is skipped.
python3 - "$work/site" <<'EOF'
import os, re, sys
root, bad = sys.argv[1], []
for d, _, files in os.walk(root):
    for f in files:
        if f.endswith('.html') and f != '404.html':
            page = os.path.join(d, f)
            for h in re.findall(r'href="([^"#:?]+\.html)', open(page, encoding='utf-8').read()):
                if not os.path.exists(os.path.normpath(os.path.join(d, h))):
                    bad.append(f'{os.path.relpath(page, root)} -> {h}')
if bad:
    print('Broken links:', *bad, sep='\n  ')
    sys.exit(1)
print('Links: all internal links resolve')
EOF

rm -f "$out"
(cd "$work/site" && zip -qr "$out" .)
echo "Review zip: $out"
