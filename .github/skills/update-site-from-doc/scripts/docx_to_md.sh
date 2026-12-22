#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-only
# Convert a guidance .docx revision to Markdown with all tracked changes accepted.
# Usage: docx_to_md.sh <document.docx> <output-dir>
# Output: doc.md, doc-tracked.md (tracked changes kept), media/, sha256.
# The output contains confidential material: keep it outside the repository.
set -euo pipefail

if [[ $# -ne 2 ]]; then
    echo "Usage: $0 <document.docx> <output-dir>" >&2
    exit 2
fi

docx=$1
out=$2
mkdir -p "$out"
out=$(readlink -f "$out")

pandoc "$docx" -t gfm --wrap=none --track-changes=accept \
    --extract-media="$out" -o "$out/doc.md"
pandoc "$docx" -t gfm --wrap=none --track-changes=all -o "$out/doc-tracked.md"
sha256sum "$docx" | cut -d' ' -f1 > "$out/sha256"

echo "Converted: $out/doc.md ($(wc -l < "$out/doc.md") lines, $(ls "$out/media" 2>/dev/null | wc -l) images)"
echo "SHA-256:   $(cat "$out/sha256")"
