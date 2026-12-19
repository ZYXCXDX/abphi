# Contributing

Contributions should make ABPHI more useful, precise, maintainable, and verifiable without turning it into an indiscriminate collection of documents.

## Before opening a change

- Search for an existing canonical document or skill before creating a new one.
- Confirm the target domain, document type, owner, and intended reader.
- Prefer improving an existing canonical source over copying it into another location.
- For external projects, link to upstream and record the license and review scope. Do not paste their skills or source code into ABPHI without a documented license review and attribution.
- Keep claims about provider limits, model capabilities, pricing, and supported clients dated and sourced.

## Document requirements

A substantive document should state its purpose, scope, practical method, constraints, failure modes, and verification approach. Use frontmatter where required by the document type. Related paths must be real links or identifiers, not informal references.

Use the templates in [_templates]( _templates/README.md ) and follow [docs/CONVENTIONS.md](docs/CONVENTIONS.md).

## Quality checks

Run:

```bash
python -m pip install pyyaml
python scripts/validate-repository.py
python -m unittest discover -s tests -v
```

Review generated changes from `python scripts/generate-index.py` and `python scripts/generate-repomap.py` before committing.

## Pull requests

A useful change description includes:

- problem and intended outcome;
- canonical files changed;
- compatibility and migration notes;
- test and validation evidence;
- external sources and license implications;
- known limitations.

Do not describe untested behavior as verified. Small focused pull requests are preferred, but a cross-cutting change may update several files when required for consistency.
