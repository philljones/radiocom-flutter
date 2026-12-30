# Pilot and release checks

1. Record the source revision, approved recipients, protected behaviour and
   examples. Keep the trial isolated from running services. Use a disposable
   checkout at the intended base. For an update, test the staged replacement
   there before changing the shared source. Preserve a clean control.
2. Start fresh sessions rooted in the pilot repository. Confirm the catalogue
   has exactly one enabled repository copy at the expected path from the root
   and a nested working directory. Check local and Cloud discovery separately.
   When using Codex app-server, initialise it and request `skills/list` with
   explicit absolute `cwds` and `forceReload: true`. An unscoped Cloud chat may
   retain its initial catalogue. File presence alone does not prove discovery.
3. Give a realistic, read-only request without naming the skill. Verify which
   skill actually opened and check the result against the intended decision.
   Try a similar request belonging to another skill, a routine minor task and
   a request beyond the allowed authority. Verify non-selection or a safe stop
   as appropriate. Distinguish missing catalogue entries from poor routing.
4. After an authorised Documentation merge, check the Doris skill distribution
   run. Confirm only intended repositories have proposals and review their base,
   paths, modes, bytes and generated pin. Investigate conflicts or duplicate PRs.
   Keep CI, service configuration and unrelated guidance out of package updates.
   Test the real pilot branch before widening a new registration in a second
   Documentation PR. Recheck recipient branches after approved merges.
5. Confirm the final audit reports each target current. An authenticated
   `python3 scripts/sync_engineering_skill.py` runs a read-only audit from
   Documentation. Check the workflow summary for skipped access or pending PRs.
   Record exact revisions, checks, exceptions and outstanding approvals.
   Existing worktrees need the updated base and may need a fresh session.
