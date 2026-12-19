# Repository conventions

## Naming

- Use descriptive PascalCase directory names where already established.
- Use uppercase kebab-case filenames for major specifications, for example `CHECKPOINT-PROTOCOL.md`.
- Use `README.md` as the directory entry point and `SELECTION-RULES.md` when the directory needs routing logic.
- Keep filenames unambiguous and reasonably short. Canonical cross-domain routing is `docs/ROUTING.md`; the map is singular: `docs/RepoMap.html`.
- Avoid duplicate canonical documents and unexplained abbreviations.

## Document structure

A substantive document states purpose, scope, prerequisites, procedure, decision points, outputs, failure modes, verification, and related material where relevant. Avoid filler sections that do not add usable information.

Use YAML frontmatter for reusable knowledge documents with:
`id`, `title`, `type`, `domain`, optional `layer`, `tags`, and `related`.
IDs are stable lowercase kebab-case identifiers and must be unique.

## Links and relationships

- Use relative Markdown links for files inside this repository.
- Every cross-link must resolve to an existing path.
- Use frontmatter `related` for machine-readable relationships and Markdown links for human navigation.
- Do not copy content just to make a cross-link convenient.
- External links must use canonical upstream or official documentation URLs where possible.

## Quality

- Keep examples realistic and label illustrative values as examples.
- Date-sensitive facts must include a source and a verification date.
- Distinguish provider-reported data from estimates.
- Mark untested capabilities as planned or unverified.
- Avoid hard-coded assumptions about a model, provider, operating system, or agent client.
- Generated files must be reproducible from their source data.

## Comments

Directory and file annotations in planning trees should be one line. Source comments should explain why a non-obvious behavior or constraint exists, not narrate the code.
