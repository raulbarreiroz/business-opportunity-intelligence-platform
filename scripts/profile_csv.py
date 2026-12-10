#!/usr/bin/env python3
"""Profile a local CSV without publishing its rows or attempting network access."""
import argparse
import csv
import hashlib
import json
import io
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def profile(path: Path, *, source_id: str, release: str, key: list[str], encoding: str = 'utf-8-sig', delimiter: str = ',', expected_sha256: str | None = None, max_bytes: int = 64 * 1024 * 1024, max_keys: int = 100_000) -> dict:
    if len(key) != len(set(key)):
        raise ValueError('Duplicate key columns')
    if not source_id.strip() or not release.strip():
        raise ValueError('source_id and release are required')
    if len(delimiter) != 1:
        raise ValueError('delimiter must be exactly one character')
    if max_bytes <= 0 or max_keys <= 0:
        raise ValueError('Resource limits must be positive')
    digest = hashlib.sha256()
    total = 0
    with tempfile.TemporaryFile(mode='w+b') as snapshot:
        with path.open('rb') as binary:
            for chunk in iter(lambda: binary.read(1024 * 1024), b''):
                total += len(chunk)
                if total > max_bytes:
                    raise ValueError('Input byte limit exceeded')
                digest.update(chunk)
                snapshot.write(chunk)
        checksum = digest.hexdigest()
        if expected_sha256 and checksum.lower() != expected_sha256.lower():
            raise ValueError('SHA-256 mismatch: file content differs from approved snapshot')
        snapshot.seek(0)
        stream = io.TextIOWrapper(snapshot, encoding=encoding, newline='')
        reader = csv.DictReader(stream, delimiter=delimiter, restkey=None, restval=None, strict=True)
        fields = reader.fieldnames
        if not fields:
            raise ValueError('CSV has no header')
        if len(fields) != len(set(fields)) or any(not f.strip() for f in fields):
            raise ValueError('CSV header contains duplicate or blank column names')
        missing_keys = sorted(set(key) - set(fields))
        if missing_keys:
            raise ValueError('Unknown key columns: ' + ', '.join(missing_keys))
        rows = 0
        missing = Counter({name: 0 for name in fields})
        seen = set()
        key_missing = 0
        extra_field_rows = 0
        complete_key_rows = 0
        for row in reader:
            rows += 1
            if None in row:
                extra_field_rows += 1
            for name in fields:
                val = row[name]
                if val is None or val.strip() == '':
                    missing[name] += 1
            if key:
                values = tuple(row[name] for name in key)
                if any(v is None or v.strip() == '' for v in values):
                    key_missing += 1
                else:
                    complete_key_rows += 1
                    if values not in seen and len(seen) >= max_keys:
                        raise ValueError('Distinct key limit exceeded')
                    seen.add(values)
        if extra_field_rows:
            raise ValueError(f'{extra_field_rows} CSV rows have extra fields; inspect delimiter/schema')
        duplicate_excess = complete_key_rows - len(seen) if key else None
        return {
            'source_id': source_id, 'release': release,
            'input_name': path.name, 'sha256': checksum,
            'input_bytes': total, 'limits': {'max_bytes': max_bytes, 'max_keys': max_keys},
            'profiled_at_utc': datetime.now(timezone.utc).isoformat(),
            'parser': {'encoding': encoding, 'delimiter': delimiter, 'header': fields},
            'row_count': rows,
            'missing': {name: {'count': missing[name], 'rate': missing[name] / rows if rows else None} for name in fields},
            'key': {'columns': key, 'missing_rows': key_missing if key else None,
                    'complete_rows': complete_key_rows if key else None,
                    'distinct_complete_keys': len(seen) if key else None,
                    'duplicate_excess': duplicate_excess,
                    'duplicate_excess_rate': duplicate_excess / complete_key_rows if key and complete_key_rows else None},
            'limitations': ['Local file provenance and use rights must be verified separately.',
                            'A checksum proves byte identity, not authenticity or semantic validity.',
                            'Missing values are not zero; uniqueness only assessed for supplied key columns.']
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path, help='Authorized local CSV snapshot')
    parser.add_argument('--source-id', required=True)
    parser.add_argument('--release', required=True)
    parser.add_argument('--key', action='append', default=[], help='Key column; may be repeated')
    parser.add_argument('--encoding', default='utf-8-sig')
    parser.add_argument('--delimiter', default=',')
    parser.add_argument('--expected-sha256', default=None)
    parser.add_argument('--output', type=Path, help='Write summary JSON, not the source rows')
    args = parser.parse_args(argv)
    if args.output and (args.output.resolve() == args.csv.resolve() or (args.output.exists() and args.output.samefile(args.csv))):
        parser.error('Output must not overwrite input CSV')
    result = profile(args.csv, source_id=args.source_id, release=args.release,
                     key=args.key, encoding=args.encoding, delimiter=args.delimiter,
                     expected_sha256=args.expected_sha256)
    summary = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('x', encoding='utf-8') as output:
            output.write(summary)
    else:
        print(summary, end='')


if __name__ == '__main__':
    main()
