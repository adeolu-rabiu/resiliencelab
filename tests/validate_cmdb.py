#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ASSETS_FILE = ROOT / "docs/cmdb/assets.yml"
FLOWS_FILE = ROOT / "docs/cmdb/flows.yml"
CHECKLIST_FILE = ROOT / "docs/phase-2-verification.md"

VALID_TYPES = {
    "hypervisor",
    "server",
    "database",
    "application",
    "network",
    "storage",
    "client",
}

VALID_CRITICALITY = {"C1", "C2", "C3", "C4"}

REQUIRED_ASSET_FIELDS = {
    "id",
    "name",
    "type",
    "trust",
    "role",
    "os",
    "owner",
    "criticality",
    "recovery_priority",
    "rto_hours",
    "rpo_hours",
    "phase_built",
    "depends_on",
}

REQUIRED_FLOW_FIELDS = {
    "id",
    "source",
    "destination",
    "protocol",
    "ports",
    "purpose",
}


def load_yaml(path):
    with path.open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def validate():
    errors = []

    try:
        asset_data = load_yaml(ASSETS_FILE)
        flow_data = load_yaml(FLOWS_FILE)
    except (OSError, yaml.YAMLError) as exc:
        print(f"ERROR: Unable to load CMDB files: {exc}")
        return False

    assets = asset_data.get("assets") if isinstance(asset_data, dict) else None
    flows = flow_data.get("flows") if isinstance(flow_data, dict) else None

    if not isinstance(assets, list):
        errors.append("The assets.yml file must contain an assets list.")
        assets = []

    if not isinstance(flows, list):
        errors.append("The flows.yml file must contain a flows list.")
        flows = []

    asset_ids = []
    asset_names = []
    flow_ids = []

    for index, asset in enumerate(assets, start=1):
        if not isinstance(asset, dict):
            errors.append(f"Asset entry {index} is not a valid mapping.")
            continue

        missing = REQUIRED_ASSET_FIELDS - asset.keys()
        if missing:
            errors.append(
                f"Asset entry {index} is missing fields: {', '.join(sorted(missing))}"
            )
            continue

        asset_ids.append(asset["id"])
        asset_names.append(asset["name"])

        if asset["type"] not in VALID_TYPES:
            errors.append(f'{asset["id"]}: invalid asset type "{asset["type"]}".')

        if asset["criticality"] not in VALID_CRITICALITY:
            errors.append(
                f'{asset["id"]}: invalid criticality "{asset["criticality"]}".'
            )

        if not isinstance(asset["owner"], str) or not asset["owner"].strip():
            errors.append(f'{asset["id"]}: owner must not be empty.')

        if not isinstance(asset["depends_on"], list):
            errors.append(f'{asset["id"]}: depends_on must be a list.')

        for field in ("rto_hours", "rpo_hours"):
            value = asset[field]
            if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0:
                errors.append(f'{asset["id"]}: {field} must be a non-negative number.')

        priority = asset["recovery_priority"]
        if not isinstance(priority, int) or isinstance(priority, bool) or priority not in range(1, 5):
            errors.append(f'{asset["id"]}: recovery_priority must be between 1 and 4.')

    if len(asset_ids) != len(set(asset_ids)):
        errors.append("Duplicate asset IDs found.")

    if len(asset_names) != len(set(asset_names)):
        errors.append("Duplicate asset names found.")

    known_asset_ids = set(asset_ids)
    known_asset_names = set(asset_names)

    for asset in assets:
        if not isinstance(asset, dict) or "id" not in asset:
            continue
        dependencies = asset.get("depends_on", [])
        if isinstance(dependencies, list):
            for dependency in dependencies:
                if dependency not in known_asset_ids:
                    errors.append(
                        f'{asset["id"]}: unknown dependency "{dependency}".'
                    )

    for index, flow in enumerate(flows, start=1):
        if not isinstance(flow, dict):
            errors.append(f"Flow entry {index} is not a valid mapping.")
            continue

        missing = REQUIRED_FLOW_FIELDS - flow.keys()
        if missing:
            errors.append(
                f"Flow entry {index} is missing fields: {', '.join(sorted(missing))}"
            )
            continue

        flow_ids.append(flow["id"])

        if flow["source"] not in known_asset_names:
            errors.append(
                f'{flow["id"]}: unknown source asset "{flow["source"]}".'
            )

        if flow["destination"] not in known_asset_names:
            errors.append(
                f'{flow["id"]}: unknown destination asset "{flow["destination"]}".'
            )

    if len(flow_ids) != len(set(flow_ids)):
        errors.append("Duplicate flow IDs found.")

    print(f"Assets checked: {len(assets)}")
    print(f"Flows checked: {len(flows)}")

    if errors:
        print(f"\nValidation failed: {len(errors)} issue(s)")
        for error in errors:
            print(f"  - {error}")
        return False

    print("\nCMDB validation passed.")
    return True


def create_checklist():
    content = """# Phase 2 Verification Checklist

Generated by the ResilienceLab CMDB validator.

## Discovery baseline

- [x] CMDB asset inventory validated
- [x] CMDB network flows validated
- [ ] Network diagrams reviewed
- [ ] Dependency map reviewed
- [ ] Architecture decisions documented
- [ ] Risks and assumptions reviewed

## Phase 2 readiness

- [ ] Proxmox resource availability confirmed
- [ ] VM and network build plan reviewed
- [ ] Backup and recovery approach reviewed
- [ ] Security boundaries reviewed
- [ ] Phase 2 implementation approved

## Validation

Run `python tests/validate_cmdb.py` to validate the CMDB again.
"""

    CHECKLIST_FILE.write_text(content, encoding="utf-8")
    print(f"Checklist created: {CHECKLIST_FILE.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description="Validate the ResilienceLab CMDB.")
    parser.add_argument(
        "--checklist",
        action="store_true",
        help="Generate the Phase 2 verification checklist after validation.",
    )
    args = parser.parse_args()

    if not validate():
        return 1

    if args.checklist:
        create_checklist()

    return 0


if __name__ == "__main__":
    sys.exit(main())
