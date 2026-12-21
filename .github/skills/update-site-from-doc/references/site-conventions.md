# Site Conventions

Rules for turning document text into site pages. Follow them so updates match the existing pages.

## Structure

- Menu (`nav` in `mkdocs.yml`): Home, Hardware Considerations, Wi-Fi Integration (Driver Integration › Native Build, Cross-Compilation; Firmware Installation), Bluetooth Integration (Driver Integration, Firmware Installation), Platform-Specific Guidance, Wi-Fi Configuration, Releases, Troubleshooting.
- `navigation.indexes` is enabled: a section whose first page is an `index.md` opens that page when the section title is clicked, and the page has no separate menu entry.
- Document section to page mapping: `section_map` in `doc-source.yml`. Update it when sections move.
- **Never change the path of an existing page.** URLs are public and linked from release notes. A redirect plugin would be a new dependency, outside the components approved for this project. New pages are fine.
- Do not add MkDocs plugins or Markdown extensions. The approved components are listed in `requirements.txt` and `mkdocs.yml`.

## Never Publish

- Cover page, legal notices, "Intel Confidential" marks, table of contents, page numbers, revision history.
- Section numbers and cross-references ("refer to Section 3.3.2.4") — replace with links to the page.
- NDA material: RDC document numbers, EPS names, NDA-only tools or procedures (for example DRTU), internal links.
- Auto-generated image alt text such as "AI-generated content may be incorrect".
- Anything in tracked deletions or comments of the `.docx`.

## Release-Specific Values

- Release branch, clone and update commands come only from the `includes/release.md` snippets: `--8<-- "release.md:note"`, `"release.md:clone"`, `"release.md:update"`, `"release.md:dt-binding"`. Never hard-code a `release/core…` branch in a page.
- If the document shows a different example branch or release, keep the snippet and list it as a deviation.

## Writing Style

- One `#` title per page. Keep existing page titles unless the reviewer agrees to rename them.
- Commands in fenced code blocks with a language: `bash` for commands, `ini` for config file lines, plain fences for command output. No `$` or `#` prompts.
- Placeholders as `<name>` inside code, explained in a "Where:" bullet list below the block.
- Inline code for file names, paths, kernel modules, config symbols and commands.
- Document "NOTES" boxes become `!!! note "Title"`; cautions become `!!! warning "Title"`. Indent admonition bodies by 4 spaces.
- Nested lists indent by 4 spaces.
- Product names: "Intel® Wi-Fi 7 BE200", "Intel® Wi-Fi 6E AX210"; "Intel®" on the first product mention in a paragraph.
- Links are relative `.md` paths (`../firmware/installation.md`, `page.md#anchor`).
- Keep the reviewed site wording where the document text is unchanged. Apply document wording only where the document changed.

## Images

- Store in `docs/assets/images/` with descriptive kebab-case names (`bluetooth-software-stack.png`).
- Compare by content hash (see `doc_diff.py` output). An image with the same hash as an existing asset is unchanged; reuse the existing file.
- Remove an asset only when no page references it any more.

## Verification

- `mkdocs build --strict` must pass (broken links and snippets fail the build).
- Cheap fact checks are encouraged: URLs, repository paths, file names in commands. Report doubts as review points; do not change technical content beyond what the document says.
