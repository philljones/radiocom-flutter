---
name: doris-parent-feature
description: >-
  Create or continue a Doris parent feature, route independent child PRs to
  that parent, or prepare an explicitly requested parent integration into dev.
  Use for work assigned to a parent feature and for PR destination checks.
  Ordinary standalone changes follow the repository's usual workflow.
---

# Doris parent features

Apply the repository's AGENTS.md and shared Doris principles. This workflow
covers Admin, API, Automation, Infrastructure, Playout, Presenter, the public
website and RadioCom Flutter. Documentation hosts this skill and keeps its
normal PR workflow. Preserve all existing review and release safeguards.

## Establish the parent

- Resolve the intended repository and parent from the user's instruction or
  established feature context. Keep that parent for subsequent work on this
  feature. If missing or ambiguous, stop before creating a PR and ask.
  Never substitute `dev`, the default branch or an unrelated parent.
- For a new feature, create `codex/<feature>` from current `origin/dev`.
  Use the prefix once. Use lowercase alphanumeric words separated by single
  hyphens for feature and task names. Verify existing branches and open PRs
  before reuse. Never reset a branch, repurpose an open PR source or change
  a PR's base without authorisation. Creating the parent opens no PR.
- Reserve the parent for integration. On an authorised remote setup, register
  the parent as described below. Check every repository independently.
  Never infer permission to publish, merge or deploy from a branch request.

## Route each task

1. Start **every** change, including the first, from the current parent tip.
   Give it its own sibling branch `codex/<feature>--<task>`. The double hyphen
   separates names unambiguously even if registration is lost. For example,
   `codex/studio-refresh--alerts` and `codex/studio-refresh--status` both
   target `codex/studio-refresh`. Keep unrelated changes out of each diff.
2. Before opening a PR, verify the destination repository, origin, remote
   refs, branch history and task diff. Record the parent tip at branching.
   Verify it is an ancestor of the child even if a sibling has since merged.
   The preflight checks routing and remote tips only. Check for an existing
   PR for this head. Obtain the
   current repository Actions variable `DORIS_PARENT_BRANCHES` through
   authorised GitHub access. Pass its exact value in the environment.
   Run [the read-only preflight](scripts/check_parent.py) from the target
   checkout with the skill directory in `SKILL`.

   ```sh
   python3 "$SKILL/scripts/check_parent.py" --parent codex/studio-refresh \
     --head codex/studio-refresh--alerts --base codex/studio-refresh
   ```

3. If the check fails or the required registration is unavailable, report
   the blocker. Do not create or merge the PR. On success use the exact
   checked head and base explicitly in the GitHub request. Verify the
   resulting PR and SHAs. Report any mismatch and stop before merging.
4. Review and test each child independently. Recheck the actual PR pair,
   current revisions, approval and checks before merging. Merge only when
   the user authorises that child, pin the reviewed head and verify the
   result on the parent. Keep `dev` unchanged. Test the combined parent.

## Final integration

Only an explicit user request to open the combined PR permits the parent
as head and `dev` as base. Confirm the authorised parent SHA, record it in
the registry, and repeat the preflight using `--head` equal to `--parent`,
`--base dev` and `--integration-authorised`. Summarise the included children,
tests and residual risks. Stop adding work to a parent under final review.
A changed tip requires refreshed authorisation and applicable re-review.

Apply all checks to the final diff, including Playout's independent audio
review where required. Obtain separate explicit merge authority. A merge
never grants deployment or release permission. Follow repository closeout
and rollback rules for any separately authorised deployment.

## GitHub configuration

The eight repositories use the same metadata-only `Doris PR destination`
check. After the workflow is merged and has run, make the check required
on `dev` and active parents through approved branch protection or rulesets.
Preserve existing protections and require PRs for changes. Protect the
workflow itself through trusted review. GitHub Actions runs after a PR is
created. It flags wrong destinations and does not silently retarget PRs.

Use the repository Actions variable `DORIS_PARENT_BRANCHES` as a
whitespace-separated list of full branch names. Keep other entries intact.
Register `codex/studio-refresh` on creation. Registration also reserves
its single-hyphen prefix for older children. Avoid overlapping parent names.
Without registration the Action cannot distinguish the parent itself or its
legacy single-hyphen children from standalone branches. Double-hyphen child
PRs fail closed even then. Never put tokens in the variable.
Only change repository settings with authority. If you lack access, request
the specific registration from a repository administrator.

For final integration only, replace the entry with `codex/studio-refresh@<sha>`
using the authorised tip's full 40-character lowercase SHA. This records
permission for the PR destination only and freezes new child checks.
Changing the variable does not invalidate previous successful checks. Before
pinning, resolve outstanding children. Recheck open PRs against the current
registry after each edit and verify the live head before any merge. Remove
the entry only after the feature and all child PRs are closed and retirement
is authorised.

Keep the `check` function in the preflight and the eight inline workflow
copies identical. Run [the tests](scripts/test_check_parent.py) and check
the inline copies against the same cases when changing either.
