"""Command-line entry points for safe preflight and dataset validation."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import jsonschema
import torch

from .config import load_preregistration, validate_execution_readiness
from .model import ModelVerificationError, verify_architecture
from .provenance import runtime_manifest, write_manifest


def _parser():
    parser = argparse.ArgumentParser(prog="c1-mi")
    sub = parser.add_subparsers(dest="command", required=True)
    preflight = sub.add_parser("preflight", help="Inspect runtime and preregistration blockers.")
    preflight.add_argument("--config", default="preregistration.yaml")
    preflight.add_argument("--output", default="artifacts/preflight-manifest.json")
    dataset = sub.add_parser("validate-dataset", help="Validate JSONL records against the prompt schema.")
    dataset.add_argument("--schema", default="dataset/schema/prompt.schema.json")
    dataset.add_argument("files", nargs="+")
    arch = sub.add_parser("verify-architecture", help="Check a loaded config against expected dimensions.")
    arch.add_argument("--config", default="preregistration.yaml")
    arch.add_argument("--model-config-json", required=True,
                      help="Local JSON exported from the immutable model revision; no network access.")
    return parser


def main(argv=None):
    args = _parser().parse_args(argv)
    try:
        if args.command == "preflight":
            config = load_preregistration(args.config)
            manifest = runtime_manifest(args.config)
            manifest["readiness_blockers"] = validate_execution_readiness(config)
            manifest["cuda_device_count"] = torch.cuda.device_count()
            write_manifest(manifest, args.output)
            print(json.dumps(manifest, indent=2))
            return 0
        if args.command == "validate-dataset":
            schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
            validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
            count = 0
            seen_ids, family_splits = set(), {}
            for filename in args.files:
                path = Path(filename)
                expected_split = path.stem if path.stem in {"train", "validation", "test"} else None
                with path.open(encoding="utf-8") as handle:
                    for line_no, line in enumerate(handle, 1):
                        if not line.strip():
                            continue
                        record = json.loads(line)
                        errors = sorted(validator.iter_errors(record), key=lambda e: list(e.path))
                        if errors:
                            raise ValueError(f"{filename}:{line_no}: {errors[0].message}")
                        if expected_split and record["split"] != expected_split:
                            raise ValueError(
                                f"{filename}:{line_no}: record split {record['split']} "
                                f"does not match file split {expected_split}."
                            )
                        if record["example_id"] in seen_ids:
                            raise ValueError(f"Duplicate example_id: {record['example_id']}")
                        seen_ids.add(record["example_id"])
                        previous = family_splits.setdefault(record["family_id"], record["split"])
                        if previous != record["split"]:
                            raise ValueError(f"Family leakage: {record['family_id']} spans splits.")
                        count += 1
            print(json.dumps({"valid_records": count, "unique_families": len(family_splits)}))
            return 0
        if args.command == "verify-architecture":
            config = load_preregistration(args.config)
            model_config = json.loads(Path(args.model_config_json).read_text(encoding="utf-8"))
            actual = verify_architecture(
                type("Config", (), model_config)(),
                config["model"]["expected_blocks"],
                config["model"]["expected_hidden_dimension"],
            )
            print(json.dumps({"layers": actual.layers, "hidden_size": actual.hidden_size}))
            return 0
    except (ValueError, OSError, json.JSONDecodeError, ModelVerificationError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
