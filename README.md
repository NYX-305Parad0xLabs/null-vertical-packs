# null-vertical-packs

`null-vertical-packs` is the structured catalog of monetizable business automation packs for the Parad0x ecosystem. Each pack is docs-first, installable, and organized for real deployment, marketplace distribution, and operator review.

## Included Starter Verticals

- creator operations
- dealership operations
- e-commerce operations
- recruiting operations
- support/helpdesk operations
- founder research operations

## Pack Contract

Every vertical pack includes:

1. use case overview
2. trigger/action map
3. required integrations
4. approval policy suggestions
5. monetization strategy
6. sample dashboards
7. install manifest
8. success metrics

## Repo Layout

```text
null-vertical-packs/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── CATALOG.md
│   └── INSTALL_FLOW.md
├── packs/
│   ├── creator-ops/
│   ├── dealership-ops/
│   ├── ecommerce-ops/
│   ├── recruiting-ops/
│   ├── support-helpdesk-ops/
│   └── founder-research-ops/
├── schema/
│   └── pack-manifest.schema.json
├── templates/
│   ├── pack-template.md
│   └── manifest-template.json
└── validate_manifests.py
```

## Validation

Run:

```powershell
cd null-vertical-packs
python validate_manifests.py
```

This validates that each pack manifest contains the required fields and artifact references.

## Docs

- [Architecture](./docs/ARCHITECTURE.md)
- [Catalog](./docs/CATALOG.md)
- [Install flow](./docs/INSTALL_FLOW.md)
