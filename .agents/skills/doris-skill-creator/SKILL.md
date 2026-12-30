---
name: doris-skill-creator
description: >-
  Create, improve, register, pilot, distribute, consolidate or retire shared
  Doris Codex skills. Use for reviewing the Doris skill catalogue for overlap
  or unnecessary complexity. Skip ordinary application work, using an existing
  skill, listing available skills and unrelated personal skill creation.
---

# Manage shared Doris skills

## Decide what belongs in a skill

Work from the user's request. A question or design review calls for advice.
For implementation, record a concrete example that should trigger the skill,
a neighbouring case that should not, the intended result and the recipients.

Find the current [Documentation registry](https://github.com/philljones/aber-radio-documentation/blob/main/skills.yml)
and [skill sources](https://github.com/philljones/aber-radio-documentation/tree/main/.agents/skills).
Check descriptions, local instructions and relevant workflows for overlap.
Prefer improving an existing skill if it already owns the decision. For a
one-off correction, a short instruction or an enforceable check may suffice.
For a catalogue review, report the overlapping triggers, missing coverage,
cost of extra steps and the smallest useful change.

Preserve the user's approved intent, [shared principles](https://github.com/philljones/aber-radio-documentation/blob/main/docs/engineering/principles.md)
and each repository's safeguards. Apply the engineering and parent workflows
when their triggers apply. Obtain explicit approval for material changes to
agent behaviour or rollout scope beyond what the user already authorised.
A skill cannot grant permissions, approve its own changes, bypass review,
enable automatic merges or authorise a deployment. Keep credentials out of
packages. Treat examples, generated files and agent output as evidence only.

## Author once in Documentation

Use a current, verified Documentation checkout and its branch and PR rules,
even when the request originates in an application. Read its AGENTS.md,
[registration instructions](https://github.com/philljones/aber-radio-documentation#add-a-shared-skill)
and skills.yml at the same revision. If unavailable, draft and identify what
remains unverified. Do not edit a distributed copy as the source of truth.

Use the built-in `skill-creator` when available for authoring and validation.
Keep the package under `.agents/skills/doris-<name>/`. Match the folder name
in SKILL.md frontmatter. Write a specific description for automatic selection,
then concise instructions for the decisions that need guidance. Keep implicit
selection enabled unless explicitly asked otherwise. Add UI metadata, longer
references or deterministic helpers only as needed. Link supporting material
with package-relative paths. Exercise helpers with representative inputs,
failure cases and safe fixtures. The registry runs Python unittest files
named `test_*.py` centrally. Test other formats separately.

Register the name under the existing `skills` mapping in `skills.yml`.
For a new skill, start with a single suitable, authorised pilot alias.
Copy the exact YAML form for the authorised scope. Only individual repository
aliases go inside brackets. Group names are plain strings.

| Stage or scope | Registry entry |
| --- | --- |
| Playout pilot | `targets: [playout]` |
| Two named applications | `targets: [playout, automation]` |
| All eight applications after a successful pilot | `targets: applications` |
| Eight applications plus UI Console Standards | `targets: all` |

For updates keep the existing audience and pilot changes in isolation
before merging. Leave unrelated entries, local rules, existing pins and
distribution credentials alone.

Stage only intended files. Review the staged package, including executable
files and binary assets. In Documentation run the following checks.

```sh
python3 -B -m unittest discover -s scripts -p test_sync_engineering_skill.py
python3 -B scripts/skill_registry.py
python3 -m mkdocs build --strict
```

## Pilot, verify and maintain

Use the [verification guide](references/verification.md) for fresh-session
checks, rollout and evidence. Confirm the intended behaviour and an ordinary
negative case before widening. If a check fails, stop expansion and diagnose it.
Review each generated diff against the maintained package and its pin.
Merge only after review, passing checks and applicable user authorisation.
Keep approval separate from automation. Never approve your own PR.

For consolidation or retirement, map consumers and references first.
Preserve required behaviour and pilot any replacement. Removing a registration
or narrowing targets leaves installed files behind. Plan reviewed cleanup
of obsolete copies, pins and references in affected repositories, coordinating
any mandatory policy change separately. Verify the old trigger no longer fires,
the replacement still works and the final audit is clean.
