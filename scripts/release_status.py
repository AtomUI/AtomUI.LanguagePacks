"""Read the release operator's gate receipts (GitHub commit statuses) for one immutable language-pack artifact.

Adapted from AtomUI/AtomUI scripts/verification/release_status.py. Language packs have no C# API, so the AtomUI
gates G2 (version compatibility) and G3 (public API quality) do not apply; G1, G4, G5 and G6 are required.
"""
import json
import os
import re
import subprocess
import time

GATES = frozenset({"G1", "G4", "G5", "G6"})


def is_full_commit_id(commit: str) -> bool:
    # Git repositories use either SHA-1 or SHA-256 object IDs.
    return len(commit) in (40, 64) and re.fullmatch("[0-9a-f]+", commit) is not None


def missing_gates(pages, prefix, actor_id, digest):
    # GitHub returns the most recent status for each context first, including on retries.
    latest = {}
    for page in pages:
        for status in page:
            context = status["context"]
            if context.startswith(prefix):
                latest.setdefault(context[len(prefix):], status)
    if latest.keys() - GATES:
        raise ValueError("Unexpected release gate for this artifact.")
    for gate, status in sorted(latest.items()):
        if str(status["creator"]["id"]) != actor_id or status["description"] != f"sha256:{digest}":
            raise ValueError(f"{gate} does not match the dispatching user or the release manifest.")
        if status["state"] != "success":
            raise ValueError(f"{gate} has state {status['state']}.")
    return sorted(GATES - latest.keys())


def main():
    env = os.environ
    if env["BUILD_RESULT"] != "success" or env["CONSUMERS_RESULT"] != "success":
        raise SystemExit("Incomplete gate evidence. Check the package build and consumer jobs.")
    commit, digest = env["SOURCE_COMMIT"], env["MANIFEST_SHA256"].lower()
    run, artifact, actor = env["GITHUB_RUN_ID"], env["ARTIFACT_ID"], env["GITHUB_ACTOR_ID"]
    if (not is_full_commit_id(commit) or not re.fullmatch("[0-9a-f]{64}", digest)
            or not all(value.isdecimal() for value in (run, artifact, actor))):
        raise SystemExit("Missing or invalid release identity.")
    prefix = f"atomui/i18n/{run}/{artifact}/"
    endpoint = f"repos/{env['GITHUB_REPOSITORY']}/commits/{commit}/statuses?per_page=100"
    deadline = time.monotonic() + 45 * 60
    print(f"Checking {prefix}{{{','.join(sorted(GATES))}}} for {commit} and sha256:{digest}", flush=True)
    while True:
        pages = json.loads(subprocess.check_output(["gh", "api", endpoint, "--paginate", "--slurp"], timeout=60))
        missing = missing_gates(pages, prefix, actor, digest)
        if not missing:
            print("All release gates have matching receipts.")
            return
        if time.monotonic() >= deadline:
            raise SystemExit(f"Missing release gates: {missing}")
        print(f"Waiting for {missing}", flush=True)
        time.sleep(30)


if __name__ == "__main__":
    main()
