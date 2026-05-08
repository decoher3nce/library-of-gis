# Contributing to self

This is a personal reference. Rules below are for the future-self who is adding entries.

## Adding a new entry

1. Pick the right home — see [`ORGANIZATION.md`](../ORGANIZATION.md). When in doubt, prefer the most specific subdirectory.
2. Copy the matching template from [`templates/`](../templates/):
   - Data source → `templates/data-source-entry.md`
   - Processing tool/algorithm → `templates/processing-entry.md`
   - Insight pattern → `templates/insight-entry.md`
3. Fill the template. Empty fields are fine — write `[unknown]` or `[not applicable]` rather than skipping.
4. Add a one-line entry in the parent directory's `README.md`.
5. Cross-link to related entries (`Related:` section).
6. Commit with a message like `add: <category>/<entry-name>` or `update: <path>`.

## Quality bar

Every entry must answer the **first question a user has** about this thing — usually "what is it, why would I use it, and what is the gotcha." If the entry doesn't answer those, it is incomplete.

## Code in the repo

- **Original code** authored here is MIT — add no header.
- **Adapted code** carries the upstream license header and a short note describing the adaptation.
- **Snippets > 50 lines** that are adapted from upstream go in their own file with the upstream notice; do not embed them in a markdown entry.
- **Examples in `examples/`** must run end-to-end against publicly available data.
- **Snippets in `snippets/`** must be self-contained — runnable in isolation given a clear AOI/inputs.

## Data files

Never commit data. The `.gitignore` excludes the common geospatial extensions.
If an example needs sample data, the script downloads it on first run and caches under `cache/` (which is gitignored).

## When an entry goes stale

Mark it. Add a `**Status: STALE (YYYY-MM)**` line under the title. Do not delete unless the upstream is genuinely dead.

## When you find a duplicate

Merge. Delete the lower-quality one. Update inbound links.

## Reviewing what you have

Periodically run a sweep:
- Are the README index lines current?
- Are there orphan entries with no inbound links?
- Are there links to dead upstream pages? (Run a link checker.)
- Are there entries whose `Status:` line is older than a year?

## Out-of-scope creep

The library scope is **data → processing → insight**, weighted toward small-customer value. If something doesn't fit, push back rather than expanding scope. Examples of things that *don't* belong:

- Instrument design and satellite operations
- Ground segment / tasking infrastructure
- Pure cartography and styling
- General GIS basics that have no remote-sensing context
