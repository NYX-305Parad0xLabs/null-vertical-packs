from __future__ import annotations

import json
from pathlib import Path
import sys


REQUIRED_KEYS = {
    "pack_id",
    "name",
    "vertical",
    "version",
    "summary",
    "target_personas",
    "integrations",
    "approval_policy",
    "monetization",
    "success_metrics",
    "artifacts",
}


def validate_manifest(path: Path) -> list[str]:
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    missing = REQUIRED_KEYS - data.keys()
    if missing:
        errors.append(f"{path.name}: missing keys {sorted(missing)}")
    artifacts = data.get("artifacts", {})
    for key in ("overview", "dashboard", "demo_flow"):
        target = artifacts.get(key)
        if not target:
            errors.append(f"{path.name}: missing artifact reference {key}")
            continue
        artifact_path = path.parent / target
        if not artifact_path.exists():
            errors.append(f"{path.name}: missing artifact file {target}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent
    manifests = sorted(root.glob("packs/*/manifest.json"))
    errors: list[str] = []
    for manifest in manifests:
        errors.extend(validate_manifest(manifest))
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Validated {len(manifests)} manifests successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
