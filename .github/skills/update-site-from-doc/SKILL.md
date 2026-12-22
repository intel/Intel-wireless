---
name: update-site-from-doc
description: 'Update the Intel-wireless MkDocs site from a new revision of the integration guidance Word document (.docx). Use when: a new guidance document revision is available; update the site according to the doc; apply doc changes to MkDocs; build the offline review zip with CHANGES.html; open the docs update PR. Applies only what changed between the previously applied revision and the new one, so the site is updated, not mirrored.'
argument-hint: 'Path to the new .docx revision'
---

# Update the Site from a New Document Revision

Apply the changes between the **previously applied** document revision and the **new** one to the site, produce an offline review zip with `CHANGES.html`, and after approval open a PR.

**Update, not mirror.** The site has reviewed wording, a different page structure and intentional deviations from the document. Change only what changed in the document. Never "re-sync" unchanged sections to the document text.

## Rules

- Ask the questions in each step and **stop at every STOP**. Do not continue on assumptions.
- **Confidentiality:** the `.docx` files and their conversions are confidential. Keep them in the work directory outside the repository and never commit them. The repository and the PR are public. See "Never Publish" in [site conventions](./references/site-conventions.md).
- Follow [site conventions](./references/site-conventions.md) for structure, wording, release snippets and images.
- Respect `deviations`, `site_only` and `open_items` in `doc-source.yml` unless the user decides otherwise.
- Do not change technical content beyond the document. Report doubts as review points.
- Never push to `main`, never force-push, never merge. Push and open the PR only after explicit confirmation.

## Prerequisites

Run in the repository root and report anything missing:

```bash
command -v git pandoc mkdocs zip gh
python3 -c "import yaml, material"
gh auth status
```

Install the docs toolchain with `pip install -r requirements.txt` and `pip install pyyaml`.

## Procedure

### 1. Intake

Read `doc-source.yml`, then ask (one round, using the ask-questions tool):

1. **New document:** the path to the new `.docx` on disk, and the revision label (propose it from the file name, for example `V1P3`).
2. **Previous document:** the path to the `.docx` recorded as `current` in `doc-source.yml`. Show its file name and revision.
3. **Work directory:** where to keep conversions and the review zip. Propose `../doc-update-<new-rev>/` next to the repository (must be outside the repository).
4. **Branch name:** propose `docs/<new-rev-lowercase>-update`.

Then check:

- The SHA-256 of the previous file matches `current.sha256`. If not, tell the user and ask whether to continue with this file or provide the right one.
- The working tree is clean (`git status --short`). If not, STOP and ask.
- `git fetch origin`, then create the branch from `origin/main`.

### 2. Compare the Documents

```bash
S=.github/skills/update-site-from-doc/scripts
bash $S/docx_to_md.sh "<previous.docx>" "<work>/previous"
bash $S/docx_to_md.sh "<new.docx>" "<work>/new"
python3 $S/doc_diff.py "<work>/previous" "<work>/new" -o "<work>/doc-diff.md"
```

Read `doc-diff.md` in full. The revision history in the front matter of the new document often summarizes the changes; use it as a cross-check, not as the source of truth.

### 3. Plan

Map every changed, added, removed and renamed section to site pages using `section_map`. Present a plan table:

| Document section | Change | Site page | Planned action |
|---|---|---|---|

Ask the user to decide:

- **New chapters or sections** without a mapping: new page (proposed path and menu position) or part of an existing page.
- **Removed sections:** remove the site content, or keep it (record it as a deviation).
- **Conflicts with `deviations`:** keep the site version or adopt the document.
- **Problems found in the document** (errors, contradictions, outdated examples): keep the document text and add a review point, or keep the current site text.
- **New or changed images:** confirm file names.

**STOP** until the user approves the plan.

### 4. Apply

- Edit only the planned pages and sections. Keep everything else unchanged.
- Images: copy new ones from `<work>/new/media/` with descriptive names; reuse unchanged ones (same hash).
- Update `mkdocs.yml` `nav` for new or removed pages. Update cross-links on other pages (`grep -rn` for old page names and anchors).
- Update `README.md` (topics, folder tree) only if the structure changed.

### 5. Verify

```bash
mkdocs build --strict -d /tmp/site-check
# Leaked document text; must print nothing:
grep -rn -E 'Intel Confidential|\bRDC\b|\bEPS\b|DRTU|[Ss]ection [0-9]+(\.[0-9]+)+|AI-generated' docs/ includes/
```

Do cheap fact checks for anything new: URLs resolve, repository paths and file names in commands exist. List what you could not verify.

### 6. Review Package

1. Commit locally on the branch (message: `docs: update to <new-rev> guidance - <summary>`).
2. Write `<work>/review.yml` (format in the header of [make_changes.py](./scripts/make_changes.py)): per changed page the document section and 1–4 summary bullets; `other_files` notes; `review_points` with every decision, deviation kept, document problem and unverified item.
3. Build the zip:
   ```bash
   bash $S/build_review_zip.sh "<work>/review.yml" "<work>/Intel-wireless-docs-<new-rev>.zip"
   ```
4. Tell the user the zip path: open `index.html` for the site and `CHANGES.html` for the page map, diffs and review points.

**STOP.** Wait for review feedback. For each round of changes: edit, commit, rebuild the zip, report what changed.

### 7. Record the Revision

After the user approves the content, update `doc-source.yml` and commit:

- Move `current` to the top of `history`; set `current` to the new revision, file name, SHA-256 (`<work>/new/sha256`) and today's date. Set `pr` after step 8.
- Update `section_map`, `site_only`, `deviations` and `open_items` from the decisions.
- Public file: names, hashes and neutral one-line notes only.

### 8. Publish

Ask for explicit confirmation to push and open the PR, showing the PR title and body from the [PR template](./references/pr-template.md). Then:

```bash
git fetch origin && git rebase origin/main
mkdocs build --strict -d /tmp/site-check
git push -u origin <branch>
gh pr create --repo intel/Intel-wireless --base main --head <branch> --title "<title>" --body-file <work>/pr-body.md
```

Set `current.pr` in `doc-source.yml` to the PR number, commit and push. Report the PR link. A human reviews and merges.

### 9. After Merge (if asked)

Merging to `main` triggers the "Deploy MkDocs to GitHub Pages" workflow. Each job waits about 2–3 minutes for an Intel runner. Check with `gh run list --repo intel/Intel-wireless --limit 3`, then confirm the changed pages load on https://intel.github.io/Intel-wireless/.

## Files

- [docx_to_md.sh](./scripts/docx_to_md.sh): `.docx` to Markdown (tracked changes accepted), images, SHA-256.
- [doc_diff.py](./scripts/doc_diff.py): section-level document diff with rename detection and image hashes.
- [make_changes.py](./scripts/make_changes.py): `CHANGES.html` page map and diffs.
- [build_review_zip.sh](./scripts/build_review_zip.sh): offline site build from the committed branch, `CHANGES.html`, link check, zip.
- [site-conventions.md](./references/site-conventions.md): structure, never-publish list, style, images.
- [pr-template.md](./references/pr-template.md): public PR title and body.
- `doc-source.yml` (repository root): applied revision, section map, deviations, open items.
