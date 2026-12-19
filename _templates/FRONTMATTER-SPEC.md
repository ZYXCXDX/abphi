# Frontmatter specification

Reusable Markdown knowledge documents should start with a YAML frontmatter block.

```yaml
---
id: stable-kebab-case-id
title: Human-readable title
type: skill
domain: coding
layer: optional-subdomain
tags: [one, or, more]
related:
  - other-stable-id
---
```

## Required fields

- `id`: unique, stable lowercase kebab-case identifier. Do not change it merely because a title changes.
- `title`: concise human-readable name.
- `type`: one of skill, reference, catalog, blueprint, prd, adr, guide, policy, template, workflow, or schema.
- `domain`: canonical top-level domain or documented shared scope.

## Optional fields

- `layer`: taxonomy sublayer.
- `tags`: searchable concepts.
- `related`: stable document IDs, not raw file paths.

Use `status` and `version` only when a lifecycle or compatibility contract requires them. Do not add dates that will become stale unless they express a real verification event. Never put secrets or personal data in frontmatter.
