"""Read-only Git inventory; never print matched secret values."""
import json
import re
import subprocess

def git(*args):
    return subprocess.check_output(["git", *args])

def main():
    refs = git("for-each-ref", "--format=%(refname) %(objectname)").decode().splitlines()
    objects = git("rev-list", "--objects", "--all").splitlines()
    patterns = {
        "private_key": rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
        "github_token": rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})",
        "aws_key": rb"(?:AKIA|ASIA)[A-Z0-9]{16}",
        "generic_assignment": rb"(?i)(?:password|api[_-]?key|secret|token)\s*[:=]\s*[\"'][^\"'\r\n]{12,}[\"']",
        "email": rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    }
    inventory = git("ls-tree", "-r", "-l", "HEAD").decode(errors="replace").splitlines()
    findings = []
    skipped = []
    scanned = 0
    for entry in objects:
        oid, _, path = entry.partition(b" ")
        sha = oid.decode("ascii")
        if git("cat-file", "-t", sha).strip() != b"blob":
            continue
        size = int(git("cat-file", "-s", sha))
        if size > 8 * 1024 * 1024:
            skipped.append({"object":sha,"size":size})
            continue
        data = git("cat-file", "blob", sha)
        scanned += 1
        for name, pattern in patterns.items():
            if re.search(pattern, data):
                findings.append({"object":sha,"category":name})
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise RuntimeError("Shallow history is not acceptable for baseline screening")
    report = {"head":git("rev-parse","HEAD").decode().strip(),
        "ref_count":len(refs),"inventory_count":len(inventory),"reachable_objects":len(objects),
        "scanned_blobs":scanned,"skipped":skipped,"findings":findings,
        "limitations":"Pattern-based screening only; no binary extraction, rights determination or server alert access."}
    print(json.dumps(report, indent=2))
    return report

if __name__ == "__main__":
    main()
