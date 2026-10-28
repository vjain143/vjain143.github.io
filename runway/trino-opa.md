Reusable prompt: Trino OPA vs file-based ACL equivalence testing
Paste everything below the line into a new Claude chat.
------------------------------------------------------------------

I'm migrating Trino authorization from file-based ACL (rules.json) to OPA.
Today Trino runs in AUDIT mode: the file ACL enforces, and OPA runs as
"always allow" (shadow) so its decisions are captured in OPA decision logs.
I have multiple roles with different permissions per dataset.

Build me a test harness (Python + Rego + docker compose) that proves OPA is
equivalent to the existing file ACL. It must run ad hoc (CLI/pytest -k) and
in a CI pipeline (Makefile + GitHub Actions, JUnit + markdown reports).

Design:
1. One test matrix (tests/matrix.yaml): personas (one per role + multi-role,
   no-group, admin) x datasets (catalog/schema/table/columns) x probe kinds,
   plus custom_probes. Expand it into stable probe ids user/kind/object.
2. Probe kinds: SHOW CATALOGS/SCHEMAS/TABLES/COLUMNS (compare exact rows),
   SELECT * and SELECT per column (compare rows, catches masks/row filters),
   zero-row INSERT ... WHERE false, DELETE ... WHERE false, optional DDL with
   cleanup, system table access. DENIED only on PERMISSION_DENIED; other
   errors mean authz passed; network/auth errors = HARNESS_ERROR (fail).
3. Three layers:
   a) Rego unit tests per role (opa test), incl. input-shape edge cases.
   b) Differential: same probes on a file-ACL Trino and an OPA-enforce Trino
      (docker compose, memory catalog, shared groups file, seed script);
      compare -> OPA_MORE_PERMISSIVE / OPA_MORE_RESTRICTIVE / RESULT_MISMATCH.
      Support a golden baseline file from the file-ACL cluster.
   c) Audit replay: read OPA decision logs from shadow paths (trino/allow,
      trino/batch), re-evaluate each input against enforce paths
      (trino/enforce/allow, trino/enforce/batch), and join them with what
      the file ACL did (probe results or system.runtime.queries export) by
      user + time window, assigning each decision to exactly one query.
      Report coverage by operation.
4. Policy split: package trino.enforce (real decisions) and package trino
   (shadow, always allow, batch returns all indices; FilterColumns indices
   refer to columns).
5. tests/expected_differences.yaml: accepted diffs with reason + ticket
   -> reported as ACCEPTED/xfail, not failures.

Must-know gotchas to handle and document:
- In access-control.config-files, OPA must be listed BEFORE the file ACL in
  audit mode, or file-ACL denies never reach OPA (you can't detect OPA being
  more permissive).
- ExecuteQuery has no "resource" field (use object.get).
- The file ACL always lists the "system" catalog and hides
  information_schema from non-admins in SHOW SCHEMAS.
- The file ACL is first-match-wins; OPA policies are often
  most-specific-wins, so multi-role users differ.
- OPA needs --watch in docker to pick up policy edits.

Also give me a phased test plan (inventory, test design, baseline, 3 layers,
audit rollout dev->UAT->prod, triage/governance, pipeline, cutover criteria
with zero OPA_MORE_PERMISSIVE, rollback).

Actually run it end to end (Trino + OPA in docker) and fix what it finds.

