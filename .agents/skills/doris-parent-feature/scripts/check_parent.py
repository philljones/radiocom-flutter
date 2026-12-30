import re


def check(head, base, sha, same_repo, registry):
    """Return the associated parent or None for an ordinary PR."""
    slug = r"[a-z0-9]+(?:-[a-z0-9]+)*"
    parents = {}
    for entry in registry.split():
        name, _, approval = entry.partition("@")
        if (not re.fullmatch("codex/" + slug + r"(?:@[0-9a-f]{40})?", entry)
                or name in parents):
            raise ValueError("Invalid or duplicate Doris parent registration")
        if any(name.startswith(p + "-") or p.startswith(name + "-") for p in parents):
            raise ValueError("Overlapping Doris parent names")
        parents[name] = approval

    if head in parents:
        if not same_repo or base != "dev" or not sha or parents[head] != sha:
            raise ValueError("Parent integration requires authorisation for this exact head into dev")
        return head

    # Also recognise single-hyphen children of registered parents.
    parent = next((p for p in parents if head.startswith(p + "-")), None)
    if head.startswith("codex/") and "--" in head:
        encoded, task = head.split("--", 1)
        if encoded not in parents or not re.fullmatch(slug, task):
            raise ValueError("Unregistered parent or invalid child name")
        parent = encoded
    if parent:
        if parents[parent]:
            raise ValueError("Parent is frozen for final review")
        if not same_repo or base != parent:
            raise ValueError("Child PR must target " + parent + " in this repository")
        return parent
    if base in parents:
        raise ValueError("Only this parent's own child branches may target it")
    return None


def main():
    import argparse
    import os
    import subprocess

    parser = argparse.ArgumentParser(description="Check an intended Doris PR without opening it")
    parser.add_argument("--parent", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--integration-authorised", action="store_true")
    args = parser.parse_args()
    parent, head, base = args.parent, args.head, args.base
    if args.integration_authorised:
        if head != parent or base != "dev":
            parser.error("Only the parent can integrate into dev")
    elif head == parent or base != parent:
        parser.error("A child must target its specified parent")
    registry = os.environ.get("DORIS_PARENT_BRANCHES", "")
    # Reject an unregistered parent or wrong task before contacting origin.
    if parent not in [item.partition("@")[0] for item in registry.split()]:
        parser.error("Read the repository's current DORIS_PARENT_BRANCHES registration")
    if not args.integration_authorised and check(head, base, "", True, registry) != parent:
        parser.error("The source does not belong to this feature")
    refs = ["refs/heads/" + name for name in (head, base)]
    result = subprocess.run(["git", "ls-remote", "--heads", "origin", *refs],
                            check=True, capture_output=True, text=True, timeout=30)
    remote = {ref: oid for oid, ref in map(str.split, result.stdout.splitlines())}
    if any(ref not in remote for ref in refs):
        parser.error("Head and base must both exist on origin")
    sha, base_sha = (remote[ref] for ref in refs)
    if sha == base_sha or check(head, base, sha, True, registry) != parent:
        parser.error("No distinct, authorised head for this parent")
    print(f"head={head} {sha} base={base} {base_sha}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error))
