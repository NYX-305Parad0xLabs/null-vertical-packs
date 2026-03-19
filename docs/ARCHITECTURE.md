# Architecture

## Catalog Diagram

```mermaid
flowchart LR
    Catalog["Vertical Pack Catalog"] --> Manifests["Install manifests"]
    Catalog --> Docs["Business docs"]
    Catalog --> Dashboards["Sample dashboards"]
    Catalog --> Demos["Demo flows"]
    Manifests --> Marketplace["Marketplace / installer"]
    Docs --> Operators["Operators / buyers"]
    Dashboards --> Dashboard["OS dashboard / analytics surfaces"]
```

## Design

- docs-first pack organization
- reusable manifest contract
- artifact references kept local to each pack
- validator enforces structural consistency
- pack content optimized for install review and monetization packaging
