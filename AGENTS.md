# Flutter release workflow

- By default, work on `dev`, or merge a feature branch into `dev` first.
- `main` is reserved for approved releases. Only pull requests from this repository’s `dev` branch may merge into `main`.
- Never push directly to `main`, bypass protection, or disable the required release source check.
- Merging to `main`, uploading to TestFlight, or publishing a release requires explicit user authorization. These are separate actions; pushing to `dev` does not publish a build.
- Do not commit generated `.flutter-plugins-dependencies` changes unless specifically needed.

The release policy workflow uses `pull_request_target` only to inspect PR metadata. Never add checkout of PR code or execute PR-controlled code in this workflow.

## Parent feature branches

When the user requests a parent feature branch or assigns work to one,
use [doris-parent-feature](.agents/skills/doris-parent-feature/SKILL.md).
If absent from the catalogue, read the local skill and its linked preflight
at the same revision. If either file is missing, retrieve both from the same
verified [Documentation main](https://github.com/philljones/aber-radio-documentation/tree/main/.agents/skills/doris-parent-feature)
revision. Stop if the destination cannot be verified.

- Create `codex/<feature>` from current `origin/dev` for integration only.
  Every task, including the first, gets a separate `codex/<feature>--<task>`
  branch from the current parent and an independently reviewed PR into it.
- Never open a child PR against `dev`. Run the skill's destination check
  before opening or merging. Specify the parent as base explicitly.
  If the parent is unclear, ask. If verification fails, stop.
- Merge only authorised, approved children. Test the combined parent.
  Only open the parent PR into `dev` on explicit user request. Its merge
  requires separate authorisation. Preserve all review and deployment rules.
  Ordinary standalone work follows the existing repository workflow.

## Doris engineering workflow

Handle spelling, wording, formatting and other clearly scoped minor fixes
directly without opening the skill.

Use `doris-engineering-task` for substantial Doris reviews, migrations,
multi-stage implementation and investigations that may change approved
behaviour. Apply it even to an initially small task when these risks arise.

- If audio timing is at risk, assess peak load and verify handoff continuity.
- If a narrow fix grows to hundreds of lines or spans unrelated components,
  pause, identify the smallest viable correction and justify any extra
  complexity. Count tests separately from production changes.
- Apply the same proportionality assessment to investigation, validation
  and elapsed time as to code changes. Technical progress alone does not
  justify continuing an unnecessarily expensive approach.
- Pause after two successive independent reviews with unresolved blockers,
  or immediately if a review fix causes a regression. Pending reviews and
  non-blocking comments do not count as rejections.

If the skill is missing from the catalogue, report that and read the
[workflow](.agents/skills/doris-engineering-task/SKILL.md) at the same
repository revision. If the file is unavailable, apply the shared principles
and local safeguards directly and identify any unverified steps. Never delay
authorised urgent broadcast recovery because the skill is unavailable.

## Shared Doris engineering principles

Before implementation or engineering review, read and apply the
[shared principles](https://github.com/philljones/aber-radio-documentation/blob/main/docs/engineering/principles.md).

Use a local checkout verified against the documentation repository's
current main branch, or retrieve the file through an authenticated
GitHub connection. If you cannot verify the local copy, use GitHub.

If retrieval fails, report the limitation and identify any decisions
that depend on the missing guidance. Defer those decisions and continue
work that can safely proceed under the applicable local instructions.
Never delay authorised urgent broadcast recovery because documentation
is unavailable.

Mandatory repository safeguards remain in force. If guidance conflicts,
preserve those safeguards and report the conflict. The shared principles
grant no permission to deploy, publish or change a running service.
