# Pull Request Template

The PR is public. Describe the site changes only. Do not include review points, open questions, document content that is not published, NDA references or internal information.

Title: `docs: update to <NEW-REV> guidance - <short summary>`

```markdown
Updates the site to the <NEW-REV> revision of the non-x86 integration guidance (previous: <PREV-REV>).

## Changes
- **<Area>:** <what changed on the site, one line per area>
- ...

## Menu Structure
<Only if the menu changed: the new tree in a code block. Otherwise "Unchanged".>
Existing page URLs are unchanged.

## Verification
- `mkdocs build --strict` passes.
- Reviewed offline with the review zip (CHANGES.html).
```
