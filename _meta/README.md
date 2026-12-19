# Metadata

This directory contains machine-readable and cross-cutting metadata for ABPHI.

- `manifest.yaml` indexes documents with stable IDs and taxonomy fields.
- `manifest.schema.json` defines the manifest structure.
- `glossary.md` standardizes terms.
- `selection-algorithm.md` describes how an agent should retrieve the smallest sufficient knowledge set.

The manifest is generated from Markdown frontmatter by `scripts/generate-index.py`. Update canonical document frontmatter first; do not treat the manifest as a second source of truth.
