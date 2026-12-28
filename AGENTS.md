# Flutter release workflow

- Work on `dev`, or merge a feature branch into `dev` first.
- `main` is reserved for approved releases. Only pull requests from this repository’s `dev` branch may merge into `main`.
- Never push directly to `main`, bypass protection, or disable the required release source check.
- Merging to `main`, uploading to TestFlight, or publishing a release requires explicit user authorization. These are separate actions; pushing to `dev` does not publish a build.
- Do not commit generated `.flutter-plugins-dependencies` changes unless specifically needed.

The release policy workflow uses `pull_request_target` only to inspect PR metadata. Never add checkout of PR code or execute PR-controlled code in this workflow.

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
