"""Bounded synthetic-only acquisition. No external source adapter."""
import hashlib
import json
import os
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

from profile_csv import profile

RESOURCE = "synthetic-resource"
HEADER = ["entity_id", "period", "amount"]
MAX_BYTES = 64 * 1024 * 1024
VARIANTS = {
    "baseline": b"entity_id,period,amount\nSYN-001,2025,100.00\nSYN-002,2025,0.00\nSYN-003,2025,-25.50\n",
    "changed": b"entity_id,period,amount\nSYN-001,2025,101.00\nSYN-002,2025,0.00\nSYN-003,2025,-25.50\n",
}


def _chunks(variant):
    yield VARIANTS[variant]


def _digest(path, limit):
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            size += len(chunk)
            if size > limit:
                raise ValueError("Byte limit exceeded")
            digest.update(chunk)
    return digest.hexdigest(), size


def _json(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, sort_keys=True, indent=2)
        stream.write("\n")


def _read_json(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("JSON byte limit exceeded")
    return json.loads(data), hashlib.sha256(data).hexdigest()


def _is_digest(value):
    return isinstance(value, str) and len(value) == 64 and all(
        c in "0123456789abcdef" for c in value)


def acquire(workspace: Path, *, authorization_reference: str,
            authorized: bool = False, variant: str = "baseline",
            max_bytes: int = MAX_BYTES) -> dict:
    """Acquire a built-in fixture; authorization is a local synthetic gate only."""
    if authorized is not True or not authorization_reference.strip():
        raise PermissionError("Synthetic acquisition not authorized")
    if variant not in VARIANTS:
        raise ValueError("Unknown synthetic fixture")
    if not 0 < max_bytes <= MAX_BYTES:
        raise ValueError("Invalid byte limit")
    workspace = workspace.resolve()
    # Never write runtime artifacts inside a Git working tree.
    if any((p / ".git").exists() for p in (workspace, *workspace.parents)):
        raise ValueError("Workspace must be outside Git working tree")
    workspace.mkdir(mode=0o700, parents=True, exist_ok=True)
    event_id = uuid.uuid4().hex
    with tempfile.TemporaryDirectory(dir=workspace, prefix=".pending-") as temp:
        pending = Path(temp)
        source = pending / "snapshot.csv"
        digest = hashlib.sha256()
        size = 0
        with source.open("xb") as stream:
            for chunk in _chunks(variant):
                size += len(chunk)
                if size > max_bytes:
                    raise ValueError("Byte limit exceeded")
                stream.write(chunk)
                digest.update(chunk)
        checksum = digest.hexdigest()
        if _digest(source, max_bytes) != (checksum, size):
            raise ValueError("Snapshot integrity mismatch")
        report = profile(source, source_id=RESOURCE, release=variant,
                         key=HEADER[:2], encoding="utf-8",
                         expected_sha256=checksum, max_bytes=max_bytes)
        if (report["parser"]["header"] != HEADER or
                report["key"]["missing_rows"] or
                report["key"]["duplicate_excess"] or
                not report["row_count"] or
                any(v["count"] for v in report["missing"].values())):
            raise ValueError("Synthetic contract rejected")
        snapshot = workspace / "snapshots" / RESOURCE / checksum / "snapshot.csv"
        snapshot.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        try:
            os.link(source, snapshot)
        except FileExistsError:
            if _digest(snapshot, max_bytes) != (checksum, size):
                raise ValueError("Existing snapshot integrity mismatch")
        event = workspace / "events" / event_id
        event.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        event.mkdir(mode=0o700)
        manifest = {
            "manifest_version": "1", "event_id": event_id,
            "resource_id": RESOURCE, "source_kind": "synthetic",
            "authorization_reference": authorization_reference,
            "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
            "byte_count": size, "sha256": checksum,
            "snapshot_reference": snapshot.relative_to(workspace).as_posix(),
            "contract_version": "synthetic-1",
            "profiler_version": hashlib.sha256(Path(__file__).with_name("profile_csv.py").read_bytes()).hexdigest(),
            "profile_report_reference": (event / "profile.json").relative_to(workspace).as_posix(),
            "acquisition_status": "SYNTHETIC_COMPLETED",
        }
        _json(pending / "profile.json", report)
        manifest["profile_sha256"] = _digest(pending / "profile.json", MAX_BYTES)[0]
        _json(pending / "manifest.json", manifest)
        if (pending / "manifest.json").stat().st_size > 64 * 1024:
            raise ValueError("Manifest byte limit exceeded")
        os.link(pending / "profile.json", event / "profile.json")
        os.link(pending / "manifest.json", event / "manifest.json")
        return manifest


def inspect_workspace(workspace: Path) -> dict:
    """Read-only inventory; incomplete events and orphan snapshots are not accepted."""
    workspace = workspace.resolve()
    accepted = []
    incomplete = []
    referenced = set()
    for event in sorted((workspace / "events").glob("*")):
        try:
            manifest, _ = _read_json(event / "manifest.json", 64 * 1024)
            checksum = manifest["sha256"]
            if not _is_digest(checksum):
                raise ValueError("Invalid digest")
            snapshot = workspace / "snapshots" / RESOURCE / checksum / "snapshot.csv"
            report, report_digest = _read_json(event / "profile.json", MAX_BYTES)
            if (manifest["manifest_version"] != "1" or
                    manifest["contract_version"] != "synthetic-1" or
                    not isinstance(manifest["authorization_reference"], str) or
                    not manifest["authorization_reference"].strip() or
                    not _is_digest(manifest["profiler_version"]) or
                    not isinstance(manifest["retrieved_at_utc"], str) or
                    datetime.fromisoformat(manifest["retrieved_at_utc"]).utcoffset() != timezone.utc.utcoffset(None) or
                    manifest["profile_sha256"] != report_digest or
                    manifest["event_id"] != event.name or
                    manifest["resource_id"] != RESOURCE or
                    manifest["source_kind"] != "synthetic" or
                    manifest["acquisition_status"] != "SYNTHETIC_COMPLETED" or
                    manifest["snapshot_reference"] != snapshot.relative_to(workspace).as_posix() or
                    manifest["profile_report_reference"] != (event / "profile.json").relative_to(workspace).as_posix() or
                    report["sha256"] != checksum or
                    report["input_bytes"] != manifest["byte_count"] or
                    _digest(snapshot, MAX_BYTES) != (checksum, manifest["byte_count"])):
                raise ValueError("Inconsistent event")
            accepted.append(event.name)
            referenced.add(snapshot)
        except (OSError, ValueError, KeyError, TypeError, RecursionError):
            incomplete.append(event.name)
    return {"accepted_events": accepted, "incomplete_events": incomplete,
            "orphan_snapshots": sorted(p.relative_to(workspace).as_posix()
                                       for p in (workspace / "snapshots").glob("*/*/snapshot.csv")
                                       if p not in referenced),
            "pending_workspaces": sorted(p.name for p in workspace.glob(".pending-*"))}
