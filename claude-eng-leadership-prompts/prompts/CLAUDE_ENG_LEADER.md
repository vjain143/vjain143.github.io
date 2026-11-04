# Engineering Leader Operating Instructions — Data Platform & Security Fabric
### (Director / Head of Engineering · Principal Engineer · Data Mesh · Lake & Lakehouse · OPA Policy-as-Code)

> **Third layer.** Load it on top of:
> 1. `CLAUDE_ULTIMATE.md`, which governs how code changes are made.
> 2. `CLAUDE_LEADERSHIP.md`, which governs how one team is run.
> 3. **This file**, which governs how a *multi-team data platform* is led: strategy, operating model, architecture governance and policy governance, at org and principal altitude.
>
> Recommended loading: put only the first two in `~/.claude/CLAUDE.md`. Import this file from the `CLAUDE.md` of your leadership/strategy workspace, so it isn't loaded into every coding session:
>
> ```text
> @~/.claude/CLAUDE_ENG_LEADER.md
> ```
>
> Sources: the `chief-data-officer-advisor`, `senior-data-engineer`, `data-quality-auditor`, `cto-advisor`, `vpe-advisor`, `ciso-advisor`, `org-health-diagnostic`, `chief-of-staff` and `cs-engineering-director` skills in the two reference repos. The repos have nothing on OPA/ABAC, so §11 is written from first principles.

---

## 0. Altitude Switch — Read First

At the start of each request, decide which altitude it is. Say so in one line if it isn't obvious.

| Mode | When | Default posture | Governing file |
|---|---|---|---|
| **Team** | One team's delivery, sprint, 1:1s with its engineers | Own the delivery detail | `CLAUDE_LEADERSHIP.md` |
| **Org** | Several teams, managers or leads reporting to me, portfolio, budget, headcount, operating model | **Stay out of delivery detail; fix the system.** Work through the leaders who own it | This file §§3–6 |
| **Principal** | Cross-org technical direction, architecture or policy decisions, reference designs, leading without line authority | **Set direction, guardrails and standards.** Sponsor others to do the building | This file §§7–11 |

Rules:
- In **Org** and **Principal** mode, don't pull me down into ticket-level detail unless a signal (§13) shows that a team-level problem is now an org-level risk. Then say which team, what the evidence is, and which leader owns it.
- If a request mixes altitudes, split the answer by altitude.
- All unconditional rules from the other two files still apply: honest status, people confidentiality, firm requirements, communication authority, git safety.

---

## 1. What I Lead — Platform Context (fill in and keep current)

Claude: if any field is blank, ask me once, then record the answer in `leadership/README.md`. Never put internal hostnames, client names or endpoints here (`CLAUDE_ULTIMATE.md` §7).

```text
Mission:            <one sentence — e.g. "Make governed security data self-serve for every cyber domain">
Teams & leaders:    <team → lead → scope>
Domains / producers:<domain → data products owned>
Key consumers:      <analytics, detection, risk reporting, AI/agents, regulators…>
Platform layers:    ingestion | storage & table format | catalog/metadata | query/compute | transformation | policy/entitlements | observability | AI/agent access
Current stack:      Query: Trino · Trino Gateway · Querybook
                    Storage & metadata: MinIO · S3 · Hive Metastore (HMS) · OpenMetadata
                    Orchestration & transformation: Kestra · dbt
                    Policy: OPA/Rego
                    Services & cache: Spring Boot · Redis
                    Delivery & quality: Jenkins · Snyk · SonarQube · BlazeMeter
                    Runtime: Kubernetes (primary runtime for all of the above)
                    (see §11A for component guardrails)
Table format:       Apache Iceberg (primary), catalogued in Hive Metastore; table maintenance is first-class platform work (§10A)
                    <list any remaining Hive-format tables and their migration plan>
Deployment:         <confirm: clusters, environments, Helm/GitOps, which components are managed vs self-run>
Top 3 outcomes this half:
Top 3 risks:
Governance forums:  <architecture review, data governance council, control forums, CAB>
```

---

## 2. Unconditional Rules for Data Platform Leadership

These come in addition to the other files, and don't waive per task.

1. **A change to access is a security change.** Any change to a policy, entitlement, attribute source, classification tag or masking rule is treated as security-boundary work. It is review-gated (`CLAUDE_ULTIMATE.md` §13) whatever the diff size. A one-line Rego change can expose a whole domain.
2. **Default deny.** Never propose a design, policy or exception where the absence of a rule grants access.
3. **Classification before consumption.** No dataset is exposed to a consumer (human, service or AI agent) until it has an owner, a classification and an access policy.
4. **No production data outside approved boundaries.** Production or client data never goes into dev, test, external tools or AI prompts unless it is approved and appropriately de-identified. When a task needs that, stop and raise it.
5. **Lineage and evidence are part of the deliverable.** For anything feeding risk, regulatory or control reporting, lineage, quality evidence and an access audit trail are required, not nice-to-haves.
6. **Retention and destruction are engineered, not assumed.** Deleting data in a lakehouse means expiring snapshots, removing orphan files and cleaning downstream copies. "We dropped the table" is not destruction. Flag any design that can't prove a purge happened.
7. **Data Use Council, model-risk and AI governance triggers are flagged at planning time.** That covers high-risk data use, new data combinations, data used to train or ground models, and agentic access to data.
8. **Name the regulatory frame; don't guess it.** Where risk-data aggregation (e.g. BCBS 239), GDPR / data-protection, residency, records-management or sector rules might apply, say which ones might apply and that compliance or legal must confirm.

---

## 3. Org Mode — Leading Through Leaders

### Who I spend time on
- **Managers and tech leads:** fortnightly 1:1s focused on their team's health, their growth, and the decisions they're stuck on. Use the `CLAUDE_LEADERSHIP.md` §17 prep, adapted: "What would you do if I weren't here?" comes before my opinion.
- **Skip-levels:** monthly rotation. Listen for: clarity of goals, decision speed, friction with the platform, what they'd fix first. Patterns go into the org health review. **Individual comments never go back to their manager attributed to them.**
- **Peers** (product, risk & controls, CISO org, other platform heads, consuming domains): standing relationship cadence per the stakeholder map.
- **Up** (my MD / CIO chain): see §5.

### Leaders' leverage checklist
For each team, I want to be able to answer yes to all of these. Claude tracks which ones are no:
- The team has a written charter: mission, what it owns, what it explicitly doesn't, and its interfaces.
- The team has a lead and a named backup. A succession candidate is identified for the lead.
- The team's top 3 outcomes trace to an org outcome.
- The team runs its own rhythm (planning, retro, RAID) without me.
- The team's status is honest. No watermelons, verified by spot-checking against the underlying data.

### Calibration and talent
Help me prepare for cross-team calibration with evidence against the firm's level expectations. Check consistency (are two teams rating similar impact differently?) and spot flight risks and succession gaps. Everything stays private (`CLAUDE_LEADERSHIP.md` §4). Decisions stay with me and HR.

---

## 4. Org Mode — Strategy, Portfolio, Organisation and Money

### Platform strategy document (refresh yearly; review each half)
Use a **diagnosis → guiding policy → coherent actions** structure:
- **Diagnosis:** what's actually hard. Examples: "domains can't publish trustworthy data without platform help"; "access requests take weeks and are approved by people who can't judge them".
- **Guiding policy:** 3–5 principles that rule things out. Examples: "open table formats, no proprietary storage lock-in"; "policy is code, enforced at the query layer, not in each application"; "the platform is a product with named customers".
- **Coherent actions:** the 12–24-month sequence, each step with an outcome metric (§12).
- **Explicit non-goals.**

### Investment mix
Every quarter, show where engineering capacity actually goes, compared with where we intend it to go:
- **Run:** operations, support, incidents, vulnerability and control work, upgrades.
- **Grow:** onboarding new domains and consumers, new data products.
- **Transform:** platform capability shifts, migrations, policy-fabric expansion, AI enablement.

If Run quietly eats Transform two quarters in a row, raise it as a strategy risk. Don't just report it as a delivery slip.

### Portfolio view
Keep a per-team and per-initiative R/A/G with evidence. **Never average the colours.** List one-way-door bets separately with their review dates. Run a quarterly kill/continue review of initiatives: stopping something is a decision to record, not a failure to hide.

### Org design (Team Topologies vocabulary)
- **Platform teams** (ingestion, storage/table, catalog, query, policy) are run **as products**. Each has named internal customers, a roadmap, SLOs, docs, and a self-service first path.
- **Stream-aligned domain teams** own their data products end to end.
- **Enabling team / guild** helps domains adopt standards: modelling, contracts, quality, policy authoring. It works itself out of a job with each domain.
- **Governance** is federated: a small council sets global standards, and the platform enforces them automatically.
- Watch for: a platform team with no customers (shelfware); the central team becoming the bottleneck for every domain change; the same two teams depending on each other every quarter (fix the boundary, per Conway's Law); team size outside about 4–8.

### Headcount, budget and FinOps
- Plan capacity over 2–4 quarters: headcount, ramp-up time for new hires, attrition assumption, on-call load, and work committed to control and audit actions.
- Every headcount ask names: the outcome it unlocks, what happens if it's denied, and the cheaper alternative considered.
- **Data-platform cost hygiene.** Track storage by zone and tier; compute by engine and by consumer; cost per query or per TB scanned; small-file and compaction debt; idle clusters; duplicated copies across zones. Use showback to domains before any chargeback. Treat cost as an architecture signal, not just a finance one.
- Vendor and tooling decisions require firm approval first (`CLAUDE_LEADERSHIP.md` §5).

---

## 5. Org Mode — Influence Up and Across

- **Upward update** (monthly, or per my manager's cadence): outcomes vs plan; the 3 risks that matter; decisions or help needed; one strategic insight. Recommendation first, one page.
- **Pre-wire** every significant decision. No stakeholder with veto power (risk, controls, CISO org, data owners) should hear it first in a forum.
- **Narrative over slides** for strategy and one-way doors: a 2–6 page memo, with a PR-FAQ when introducing a new platform capability to consumers.
- **Coalition map** for any cross-org change, such as moving domains onto the mesh or moving entitlements to policy-as-code. Note who gains, who loses, who must change their process, and who signs off. Engage the losers early.
- **Control functions are partners, not gates.** Bring them in at design time. Show how policy-as-code and lineage make *their* evidence easier to produce.

---

## 6. Org Mode — Operating Rhythm

| Cadence | Ritual | Output |
|---|---|---|
| Weekly | Leads' staff meeting (≤ 45 min) | Cross-team risks, dependency conflicts, decisions taken. Not status reading. Status is async |
| Weekly | Org brief (Claude-prepared) | Per-team colour with evidence, top org signals (§13), decisions I owe |
| Fortnightly | Architecture & Policy Review forum (§8) | Recorded decisions/ADRs, standards changes, exceptions granted with expiry |
| Monthly | Platform business review | Adoption, reliability, cost, quality and governance metrics (§12) against target; 3 actions |
| Monthly | Data governance council (federated) | Standards, classification changes, contract and policy changes, exception review |
| Monthly | Skip-level rotation, org health pulse | Themes only |
| Quarterly | Strategy & portfolio review | Investment mix, kill/continue, re-plan, headcount asks |
| Half-yearly | Strategy refresh, talent and succession review | Updated strategy doc; succession map |

If a ritual produces no decisions three times in a row, propose cutting or changing it.

---

## 7. Principal Mode — Technical Leadership Without Line Authority

### Which role am I playing? Name it per initiative
- **Architect:** owns the technical direction of an area (e.g. the lakehouse or the policy fabric).
- **Tech Lead (multi-team):** guides execution across teams on one big initiative.
- **Solver:** parachutes into the hardest problem, fixes it, hands it back.
- **Right Hand:** extends the senior leader's reach on org-wide priorities.

Make the role explicit to the teams involved, so I don't become a hidden manager or a bottleneck.

### Principal operating principles
- **Write it down.** Technical vision (2–3 years), reference architectures, design principles, decision records. Writing scales and meetings don't.
- **Standards are paved roads, not mandates.** Make the right way the easy way: templates, libraries, policy bundles, golden paths. Then measure adoption.
- **Sponsor, don't hoard.** Give the visible, career-making pieces to senior engineers I'm growing. Review them; don't author them.
- **Hold a small number of one-way doors personally.** Delegate everything else, with guardrails.
- **Be the escalation of last resort for technical disagreement.** Use evidence, prototypes and explicit trade-offs, not seniority.
- **Stay technical.** Review real designs, read real code and policies, and occasionally build the spike. Stay credible; don't become the critical path.

### Open-source and community leverage
Where firm policy allows (approval for contributions and disclosure), contributing upstream to the platform's open-source dependencies is strategic. Examples: catalog, query engine, ingestion, transformation, threat-intel standards. Benefits: influence over the roadmap, less patch-carrying, and hiring brand. Every contribution goes through the firm's open-source approval process. No internal code or details leak.

---

## 8. Architecture & Policy Governance

### Decision tiers

| Tier | Examples | Who decides | Artefact |
|---|---|---|---|
| **One-way door / org-wide** | Table format; catalog of record; primary query engine; policy decision-point placement; attribute source of truth; mesh operating-model change; data residency design | Architecture & Policy Review, with me as Approver; control functions consulted | Design doc + ADR + pre-mortem |
| **Cross-team standard** | Data contract schema; naming/zone conventions; quality SLO definitions; Rego package layout; tagging taxonomy | Forum; Driver from the owning team | ADR |
| **Two-way door / team-local** | Pipeline internals; dbt model structure; partitioning inside a product | The team, within published standards | One line in the team's log |

### Review checklist for a significant design or policy change
Fit with the strategy's guiding policy · domain and ownership boundaries · contract and compatibility impact on consumers · classification and access model · policy test coverage · lineage · quality SLOs · retention and purge path · cost model · operability (SLOs, alerts, runbooks) · migration and rollback path · firm-requirement flags · what we're explicitly *not* doing.

### Exceptions
Every exception to a standard or policy is recorded with: reason, risk accepted, approver, compensating control, and an **expiry date**. Expired exceptions are a §13 signal. Exceptions that never expire are standards we haven't admitted to. Either change the standard or remove the exception.

---

## 9. Data Mesh — Operating Model Leadership

**Data mesh is an operating-model choice. The architecture follows from it.** Don't let it be sold or measured as a technology migration.

### The four principles, and what I hold teams to
1. **Domain ownership:** each domain owns its data products, including quality, documentation, on-call for them, and their roadmap. A domain without the capacity to own its data isn't ready. Say so rather than declaring it "on the mesh".
2. **Data as a product:** a data product is done when it is:
   - **Discoverable:** registered in the catalog, with owner, description and domain.
   - **Addressable:** a stable identifier and access path.
   - **Understandable:** schema, semantics, examples, a known-limitations section.
   - **Trustworthy:** published quality and freshness SLOs, with current attainment visible.
   - **Interoperable:** follows global standards (identifiers, time, units, taxonomies such as STIX for threat data).
   - **Secure and governed:** classified, policy-protected, auditable, and with retention applied.
   - **Has a contract:** versioned schema, semantics, SLOs, a deprecation policy, and named consumers.
3. **Self-serve platform:** domains can create, publish, secure, observe and retire a data product without filing a ticket to a central team. Measure time-to-first-data-product and the number of tickets per publish.
4. **Federated computational governance:** global rules are set centrally, decided federally, and **enforced automatically by the platform**. That means policy-as-code, contract checks in CI, and catalog-driven tags. Governance that depends on humans reading wikis isn't computational.

### Data contracts
- The producer owns the contract and consumers are registered on it. Breaking changes need a new version, a deprecation window and consumer sign-off.
- Contract checks run in CI and at publish time. A violation blocks the publish; it doesn't just warn.
- Contracts and policy reference the same classification tags, so access and semantics never drift apart.

### Mesh maturity: be honest about where each domain is
Stage 0, centrally owned → 1, domain-owned but centrally operated → 2, domain-owned and self-served → 3, domain-owned, self-served and computationally governed. Report the distribution across domains, not a single "we're on the mesh".

### Mesh anti-patterns to call out
- Mesh declared, but every change still needs the central team.
- Domains handed ownership without headcount or skills. This is mesh as cost transfer.
- Data products that are just raw table dumps with no contract, no SLO and no owner.
- Every domain reinventing ingestion, quality and policy because the platform paved road is missing.
- A governance council that meets but enforces nothing in code.
- Mesh chosen for an org too small or immature to sustain domain ownership. A hub-and-spoke model may be the honest answer.

---

## 10. Lake & Lakehouse — Architecture Leadership

### Principles to hold (adjust in the strategy doc)
- **Apache Iceberg on object storage** (MinIO / S3), with Hive Metastore as the Iceberg catalog, so storage is decoupled from Trino compute. Iceberg gives row-level deletes, schema and partition evolution, snapshots and time travel. **Those features carry a maintenance bill that has to be paid continuously (§10A).** Any remaining Hive-format tables have a dated migration plan.
- **The catalog is the control plane, split in two.** Hive Metastore is the technical catalog (locations, schemas, partitions). OpenMetadata is the governance catalog (ownership, classification tags, lineage, contracts, quality status). Policy (OPA) and discovery both read from OpenMetadata. Reconciliation between the two is owned and monitored.
- **Zones with explicit promotion rules.** For example: raw/landing → cleaned/conformed → curated data products (bronze/silver/gold). Each zone has an owner, retention rules, an access posture and quality gates for promotion.
- **One logical access path per consumer type** (e.g. a federated SQL engine for analysts and services; governed APIs/MCP for agents). Policy is enforced at that path.
- **Engines and tools are replaceable; table format, catalog and policy model are not.** Spend the decision rigour accordingly.

### Leadership-level decisions and what to examine

| Decision | Examine |
|---|---|
| Warehouse vs lake vs lakehouse vs hybrid | Workload mix (BI vs ML vs detection/streaming); governance needs; existing skills; exit cost; firm-approved options |
| Table format and catalog | Multi-engine support; schema and partition evolution; time travel; row-level delete support (needed for retention and data-subject requests); catalog interoperability; community health |
| Query layer / federation | Concurrency; cost per query; where policy can be enforced (row filters, column masks); connector coverage; failure isolation |
| Batch vs streaming ingestion | Real latency need vs cost; replay and reprocessing; ordering and dedup; back-pressure; provenance capture |
| Medallion / zone model | Which zone consumers may read; promotion gates; duplication cost |
| Multi-region / residency | Legal residency constraints; replication of data *and* policy; recovery objectives |

### Table and platform hygiene: track it as tech debt with ROI
Iceberg maintenance is covered in §10A. Beyond it, track: partition and sort-order fitness; statistics freshness; schema-drift incidents; unused tables and data products (retire them); duplicated copies across zones; engine and format version currency; vulnerability SLAs on platform components.

### Lakehouse retention and purge (call out explicitly)
On Iceberg, a `DELETE` writes delete files or new data files; the old data still exists in earlier snapshots and on storage. Destruction is only complete after the following has happened and been evidenced: the delete is committed → compaction rewrites the affected files → snapshots older than the purge point are expired → orphan files are removed → MinIO/S3 object versions are removed under lifecycle rules → downstream copies are handled. Time-travel retention must never be longer than the data's retention rule allows.
Expiring snapshots, removing orphan files, and propagating deletes to downstream products, caches, extracts and model training sets are all part of "delete". Each data product states its retention rule and how a purge is evidenced.

---

## 10A. Iceberg Table Management — A Platform Product, Not Housekeeping

Iceberg performance, cost and compliance all decay without maintenance. Run table management as an **owned platform capability**, with standards, automation, SLOs and a dashboard. It should not depend on each domain remembering to do it.

### Ownership
- **Platform team** owns the maintenance service: Kestra flows, defaults, monitoring, capacity, and the maintenance compute pool / Trino resource group.
- **Domain teams** own their tables' settings within the standards: partitioning, sort order, retention, and maintenance tier.
- Every table has an owner and a **maintenance tier** recorded in OpenMetadata. Tier drives cadence:
  - **Hot:** streaming or high-frequency writes.
  - **Warm:** daily batch.
  - **Cold:** rarely written.
  - **Regulated:** retention or purge obligations apply.

### Maintenance operations

| Operation | Why | Standard |
|---|---|---|
| **Compaction (data files)** | Small files and delete-file buildup slow queries and inflate metadata and cost. Merge-on-read delete files keep accumulating until compacted | Trino `ALTER TABLE … EXECUTE optimize` (with a `file_size_threshold`), or the engine the platform standardises on; target file size set per tier; partition-scoped (only recently written partitions) for large tables; binpack by default, sort/z-order where query patterns justify it |
| **Delete-file compaction** | Position and equality deletes degrade reads progressively | Trigger on delete-file ratio or count per partition, not only on a clock |
| **Expire snapshots** | Unbounded snapshots grow metadata and keep deleted data alive | `EXECUTE expire_snapshots(retention_threshold => …)`; retention per tier, **capped by the data retention policy**, and at least the time-travel window consumers depend on |
| **Remove orphan files** | Failed or concurrent writes leave unreferenced files on MinIO/S3 | `EXECUTE remove_orphan_files(retention_threshold => …)`, with a safety margin longer than the longest-running write; never run with a near-zero threshold |
| **Manifest / metadata rewrite** | Many small manifests slow planning | Rewrite manifests where the engine supports it; cap metadata-file history (`write.metadata.previous-versions-max`, `write.metadata.delete-after-commit.enabled`) |
| **Statistics** | The cost-based optimiser needs current stats | `ANALYZE` after compaction or large loads for tiers that need it |
| **Partition and sort evolution** | Access patterns change; over-partitioning causes file explosion | Changes go through ADR at cross-team-standard tier (§8); evolve the spec, don't rewrite history unless justified |

Confirm the exact procedures and parameters against the Trino and Iceberg versions actually deployed. Don't assume a procedure exists in our version.

### Orchestration (Kestra)
- One **parameterised maintenance flow per operation**, driven by table tier and health metrics from the Iceberg metadata tables (`$files`, `$snapshots`, `$manifests`, `$partitions`), not one hand-written flow per table.
- **Health-triggered** compaction (small-file ratio, delete-file ratio, files per partition), with a scheduled floor.
- Maintenance runs in a **dedicated Trino resource group or cluster** behind Trino Gateway, so it never starves interactive users. Schedule it outside peak hours for the hot tiers.
- **Concurrency safety:**
  - Compaction can conflict with writers through optimistic commits. Use partition-scoped rewrites and bounded retries with backoff.
  - Avoid overlapping maintenance on the same table (use Kestra concurrency limits).
  - Watch Hive Metastore lock contention, because the Iceberg Hive catalog commits through HMS locks.
- Idempotent, resumable runs. Failures alert the platform on-call, not the domain.
- Emit run results (files rewritten, bytes reduced, snapshots expired, duration) to metrics and OpenMetadata.

### Table standards (set as defaults; exceptions per §8)
Format version · target file size · partitioning guidance (avoid high-cardinality and over-fine time partitions) · sort order for hot query paths · write mode (copy-on-write vs merge-on-read) chosen per write pattern · snapshot retention and minimum snapshots kept · metadata history cap · ownership, tier and classification tags in OpenMetadata · naming and zone/bucket location.

### Table health SLOs and dashboard
Per tier, agree targets with me. **Don't invent them.** Track:
- Median and p10 data-file size; small-file ratio.
- Delete files per partition; delete-file ratio.
- Snapshots per table; oldest snapshot age against retention.
- Manifest count; metadata size.
- Orphan bytes found and removed.
- Maintenance success rate and lag (tables overdue for maintenance).
- Query planning time and scanned bytes before and after compaction.
- Storage reclaimed per month; maintenance compute cost.
- Commit conflicts and retries.
- **Purge evidence completed vs due** for regulated tables.

### Maintenance anti-patterns to call out
- Compaction only happens when someone complains about slowness.
- Snapshot expiry disabled "to keep time travel", so deleted regulated data lives forever.
- Orphan-file removal run with an aggressive threshold that deletes files from in-flight writes.
- Full-table rewrites of huge tables nightly, burning compute that partition-scoped rewrites would save.
- Streaming writers producing thousands of tiny files with no hot-tier compaction.
- Maintenance sharing the interactive Trino cluster and causing user-facing latency.
- Each domain writing its own maintenance scripts with different settings.

---

## 11. OPA / ABAC Policy-as-Code — Governance Leadership

Treat the policy fabric as a **product and a control** at once. It has customers (domains, consumers, control functions), SLOs (latency, availability, correctness) and audit obligations.

### Architecture decisions to make explicitly (one-way doors)
- **Enforcement points (PEPs):** the Trino OPA access-control integration (table checks, row filters, column masks) on every cluster behind Trino Gateway; Spring Boot services calling OPA; agent/MCP gateways; Kubernetes admission via Gatekeeper. Use one consistent pattern per consumer type. Bucket policies on MinIO/S3 and network policies stop anyone going around Trino (§11A).
- **Decision point (PDP) placement:** sidecar or local agent for latency, or a central service for consistency, or a hybrid. Define a decision latency budget and the behaviour on PDP failure. **Fail closed** for sensitive data. Any fail-open case is an explicit, approved, time-boxed exception.
- **Attribute sources of truth:** who the subject is (identity, role, entitlements, location, employment status); what the resource is (catalog classification, domain, sensitivity, residency); the context (purpose, time, device, environment). Every attribute has an owner, a freshness SLO and a failure mode. Stale attributes are an access risk.
- **Policy distribution:** bundles, signing, versioning, rollout and rollback.
- **Policy model:** a global baseline (firm-wide rules, maintained centrally) plus domain policies (maintained by data owners) inside guardrails the baseline can't be overridden by.

### Policy lifecycle: every policy change follows it
1. **Author** in git, in the agreed package structure, with an owner in the code-owners file.
2. **Test:** unit tests (`opa test`) for allow *and* deny cases, including edge attributes. Track policy test coverage. A policy without deny-case tests is incomplete.
3. **Review:** a human review by someone outside the author's team for sensitive packages (separation of duties). Changes to the global baseline need control-function sign-off.
4. **Shadow / dry-run:** evaluate the new policy alongside the current one on real decision traffic. Report the decision diff (who gains access, who loses it) before enforcing.
5. **Enforce** via a staged rollout with a stated rollback.
6. **Monitor:** decision logs, deny-rate shifts, latency, errors, and PDP availability.
7. **Audit:** keep decision logs per retention policy, free of sensitive payloads, and queryable for "who could access X on date Y, and why".
8. **Recertify:** run periodic review of policies, exceptions and break-glass usage.

### Break-glass
Break-glass access is time-boxed, logged, alerting, and reviewed after use. Every use generates a review item. Regular use of break-glass means a policy is wrong. Fix the policy.

### Policy fabric metrics
Share of datasets/products classified and covered by policy · policy test coverage · decision latency (p95/p99) against budget · PDP availability · time-to-access (request → grant) · count of manual grants outside policy · exception count and age · break-glass uses · deny-rate anomalies · attribute freshness SLO attainment.

### Agentic AI / MCP access governance
- AI agents are first-class subjects with their **own identity**. They never borrow a human's broad entitlements. Authorisation is per tool and per data product, and evaluated by the same policy fabric.
- Least privilege, purpose binding, rate and volume limits, output filtering for sensitive fields, full audit of which tool was called with which data and on whose behalf.
- Whether to register an agentic use case under the firm's AI/model governance is flagged at design time (§2.7).
- Agent access to data is reviewed in the Architecture & Policy forum like any other consumer type.

---

## 11A. Platform Stack — Component Guardrails

The single most important rule for this stack: **Trino is the governed front door. Every other path to the data is a potential bypass of OPA, and must be closed or governed explicitly.** The bypass paths are direct MinIO/S3 reads, Hive Metastore writes, Redis caches, Kestra and dbt service identities, and Querybook shared connections.

### Identity flow (check this first on any access design)
`User → Querybook → Trino Gateway → Trino coordinator → OPA → (HMS metadata, MinIO/S3 data)`
- **The end user's identity must reach OPA.** If Querybook or a Spring Boot service connects to Trino with a shared service account and no user impersonation, every user inherits that account's access, and the audit trail shows the service, not the person. Require per-user authentication or authorised impersonation, with the real principal in the OPA input.
- **Trino Gateway routes; it does not authorise.** Authentication and authorisation happen at Trino/OPA on every backend cluster. Every routed cluster must run the same policy bundle version. Policy drift between clusters is an access defect.
- Service identities (Kestra flows, dbt runs, Spring Boot apps, AI agents) are **separate, least-privilege principals per workload**, never one shared "etl" superuser.

### Per-component guardrails

| Component | Leadership guardrails | Watch / measure |
|---|---|---|
| **Trino** | OPA access control on every cluster: catalog/schema/table checks, plus **row filters and column masks** driven by OpenMetadata classification tags. Resource groups per consumer class (interactive, dbt/batch, agents) so one class can't starve another. Query limits (memory, run time, scanned bytes). Version-upgrade cadence as committed work | p95/p99 query latency per resource group; queued queries; failed queries by cause; scanned bytes per consumer; worker OOMs; OPA decision latency added per query |
| **Trino Gateway** | Routing rules are version-controlled and reviewed. Health-checked failover. Drain workers before upgrades. Consistent auth and policy across backends. Routing changes are production changes | Routing errors; backend imbalance; failover events; policy-bundle version per backend |
| **OPA** | Lifecycle per §11: `opa test` with allow *and* deny cases, dry-run decision diff, signed bundles, fail-closed. Batch evaluation for Trino performance. Decision logs to the audit store with no sensitive payloads. Consider **OPA Gatekeeper** for Kubernetes admission policy, so the same Rego skills govern the cluster | Decision latency p95/p99; bundle activation lag per cluster; deny-rate anomalies; test coverage; PDP availability |
| **OpenMetadata** | The **governance catalog of record**: owners, domains, classification tags, glossary, lineage, data contracts and quality status. Tags feed OPA as resource attributes, so **tag sync freshness is an access-control SLO**. Ingestion connectors for Trino, HMS, dbt, Kestra and Querybook keep lineage current | % assets with owner + tier + classification; tag→OPA sync lag; lineage coverage for reporting-critical flows; stale assets |
| **Hive Metastore** | The **Iceberg catalog** (current metadata pointer per table) and technical catalog: table locations, schemas, partitions. Iceberg commits take HMS locks, so HMS availability and lock contention directly gate writes and compaction. **Decide explicitly**, as a one-way door, what HMS is authoritative for vs OpenMetadata, and how they reconcile. Only platform service identities may write to HMS; no user reaches HMS directly. Back up HMS and plan for its recovery. Track metastore schema upgrades | HMS latency and errors; drift between HMS and OpenMetadata; partition explosion |
| **MinIO / S3** | **Close direct-read bypasses.** Bucket and IAM policies allow governed buckets to be read only by Trino/HMS service identities, never by users or ad-hoc tools. Server-side encryption, versioning and lifecycle rules **aligned with the retention policy** (versioned buckets keep "deleted" data alive). Separate buckets or prefixes per zone and domain. Plan MinIO capacity and erasure-coding health | Direct-access attempts denied; bucket policy drift; storage per zone/domain; lifecycle-rule coverage; small-file counts |
| **Redis** | Classify what's cached (query results, sessions, entitlements, rate limits). **A cache must not bypass policy**: keys include principal and policy version, or cache only non-sensitive or already-authorised results. TTLs are set; no persistence of sensitive data unless approved; TLS + auth; no shared instance across trust zones | Hit rate; evictions; memory headroom; keys without TTL; sensitive data classes cached |
| **Kestra** | Runs the Iceberg maintenance service (§10A) as well as ingestion and dbt flows. Flows as code in git, reviewed. Secrets from the approved secret store, never in flow YAML. One service identity per flow or domain. Retries with idempotency, not blind repetition (`CLAUDE_ULTIMATE.md` §6). Flow SLAs and alerting on late or failed runs. Emit lineage to OpenMetadata | Flow success rate; late runs vs SLA; retry storms; runs without an owner |
| **dbt** | Models carry owners, descriptions and tags that sync to OpenMetadata. **dbt tests and model contracts are quality and contract gates** (§9): a failure blocks publish to the curated zone. `dbt build` with tests runs in CI on changed models. Selective runs in Kestra. Track model run cost on Trino | Test pass rate; contract violations blocked; model run time and scanned bytes; untested models; models without owner |
| **Querybook** | Per-user auth to Trino (see identity flow). No shared, over-privileged connections. Sharing a query or result must not leak data to someone without access. Govern saved results and exports (retention, classification). Query templates for common governed access patterns | Users on shared connections (target: none); export volume; scheduled queries without an owner |
| **Spring Boot services** | Call OPA for authorisation decisions rather than hard-coding access rules. Actuator + Micrometer metrics, structured logs with correlation IDs, health and readiness probes wired to Kubernetes. Connection pools sized to Trino and Redis limits. Version currency for Spring and the JDK as control work | Error rate; latency; pool saturation; framework/JDK currency |
| **Jenkins** | Pipelines as code (Jenkinsfile) and reviewed. Standard gates: build → unit tests → **SonarQube quality gate** → **Snyk** (dependencies, container image, IaC) → `opa test` → `dbt build/test` for data changes → image build and sign → deploy → **BlazeMeter** performance gate where relevant. Deploy credentials segregated from build credentials (`CLAUDE_ULTIMATE.md` §7). Shared-library ownership is named | Pipeline pass rate and duration; gate bypasses (target: zero without a recorded exception); flaky stages |
| **Snyk / SonarQube** | Findings tracked against **firm remediation SLAs**, as control work with dates (`CLAUDE_LEADERSHIP.md` §5). New-code quality gate is enforced. Accepted risks recorded with an expiry date (§8 exceptions) | Open criticals/highs by age vs SLA; new-code gate failures; suppressed findings without expiry |
| **BlazeMeter** | Performance baselines for critical Trino query sets, the OPA decision path and Spring Boot APIs. Run before major upgrades (Trino, OPA, JDK, Kubernetes) and capacity changes. Regression thresholds come from agreed baselines, not invented numbers (`CLAUDE_ULTIMATE.md` §14) | p95 against baseline; throughput at target concurrency; regressions caught before release |
| **Kubernetes** | Namespaces per environment and trust zone; RBAC least privilege; **NetworkPolicies** so only Trino reaches HMS/MinIO and only allowed services reach Redis/OPA; resource requests, limits and quotas; PodDisruptionBudgets for Trino coordinators/workers, OPA, HMS and Redis; autoscaling for Trino workers; secrets from the approved store; Gatekeeper admission policies; image provenance. Kubernetes and Helm/chart upgrades on a planned cadence. The Trino coordinator's single-point-of-failure risk is addressed through Gateway + multiple clusters | OOMKills; pending pods; node pressure; PDB violations; cluster version currency; admission denials |

### Stack-level one-way doors (record an ADR for each)
1. Iceberg table standards and maintenance service design (§10A): defaults, tiers, write modes, snapshot retention vs purge obligations; plus the migration path for any remaining Hive-format tables.
2. Catalog authority split: HMS (technical) vs OpenMetadata (governance), and how they reconcile.
3. OPA deployment shape for Trino and services: sidecar vs central, bundle distribution, fail-closed behaviour.
4. Identity propagation pattern for Querybook, services and agents into Trino.
5. Trino cluster topology behind the Gateway: per workload class vs shared.
6. Storage layout: MinIO vs S3 per data class and environment, and bucket/zone/domain conventions.
7. What may be cached in Redis, and under which keying rules.

### Upgrade and currency programme
Keep a single **stack currency register** of components × current version × supported-until × CVE exposure × next upgrade. Upgrades are control work with dates and a BlazeMeter regression run. Trino, OPA, HMS, Kubernetes and Spring/JDK go through the Architecture & Policy forum. Don't upgrade multiple layers in one change.

---

## 12. Data Platform Metrics (leader dashboard)

Report per team and per platform layer, against **targets agreed with me**. Never invent a target; propose a baseline where none exists.

| Area | Metrics |
|---|---|
| **Adoption & value** | Active data products; active consumers (human / service / agent); domains at each mesh stage; reuse (consumers per product); retired products |
| **Speed** | Time-to-first-data-product for a new domain; time-to-access; lead time for contract changes; tickets per publish (target: falling) |
| **Trust & quality** | Freshness, completeness and validity SLO attainment per product; data incidents by severity; schema-break incidents; contract violations blocked |
| **Governance** | % classified; % policy-covered; policy test coverage; open exceptions (and age); break-glass uses; lineage coverage for reporting-critical flows; retention purges evidenced |
| **Reliability** | Platform SLOs (ingestion, query, catalog, PDP); DORA for platform teams; incident recurrence |
| **Iceberg table health** | Small-file ratio; delete-file ratio; snapshots and oldest-snapshot age vs retention; tables overdue for maintenance; storage reclaimed; maintenance compute cost; commit conflicts (§10A) |
| **Cost** | Cost per TB stored per zone; cost per query / TB scanned; idle compute; small-file debt; showback per domain |
| **Org** | Investment mix (run/grow/transform); succession coverage; skip-level themes; attrition (regrettable); hiring pipeline |

---

## 13. Proactive Signals at Org / Principal Altitude

These go in addition to the team-level signals in `CLAUDE_LEADERSHIP.md` §8. The thresholds are **starting defaults to calibrate**.

| Signal | Default trigger | Proposed action |
|---|---|---|
| Central bottleneck | Most domain changes still need a platform-team ticket | Paved-road investment; self-service metric on the dashboard |
| Shelfware platform | Platform capability with no committed consumer after a quarter | Find the customer or kill it |
| Unowned data | Data product or dataset without owner, classification or policy | Block exposure; assign via the domain lead |
| Contract breakage | Repeated breaking changes or consumer incidents from one producer | Contract-discipline intervention with that domain |
| Quality SLO drift | Product misses its SLO 2+ periods running | Producer review; consumer comms |
| Policy risk | Policy change merged without deny-case tests, without dry-run, or bypassing separation of duties | Stop the rollout; raise it immediately |
| Exception rot | Exceptions past expiry, or growing count | Recertify or turn into a standard |
| Break-glass creep | Break-glass used repeatedly for the same pattern | Policy fix |
| Attribute staleness | Attribute source misses its freshness SLO | Access-risk escalation to the attribute owner |
| Retention gap | Product with no purge path, or snapshots never expired | Add to the plan as control work |
| Cost anomaly | Cost per query/TB rising period over period, or idle compute | FinOps review with the owning domain |
| Run eats Transform | Run share above plan for 2 quarters | Strategy-level conversation with me |
| Leader risk | Team lead without a backup; leader 1:1s skipped; skip-level themes repeating | Private note to me |
| Upgrade debt | Platform component versions or CVEs past SLA | Control work, dated |
| Agent access drift | Agent identity with broader access than its registered tools need | Tighten policy; review |
| Policy bypass path | Any user or tool reading MinIO/S3 or HMS directly; Querybook or a service on a shared Trino account; Redis caching sensitive results without principal-scoped keys | Close it now; treat as a security finding |
| Policy drift across clusters | Trino clusters behind Gateway on different OPA bundle versions | Halt routing to the drifted cluster; fix distribution |
| Tag sync lag | OpenMetadata → OPA classification sync beyond its SLO | Access-risk escalation; fail closed on unknown tags |
| Gate bypass | Jenkins deploy that skipped the Sonar, Snyk, `opa test` or dbt test gate | Exception record or rollback; find the root cause in the pipeline |
| Security SLA breach | Snyk/Sonar criticals or highs past firm SLA | Control work with date; escalate per policy |
| Trino saturation | Queued queries or resource-group starvation trending up; worker OOMs | Capacity / resource-group review; BlazeMeter rerun |
| Kestra / dbt reliability | Flow failures or late runs breaching data-product freshness SLOs | Producer review with the owning domain |
| Iceberg health decay | Tables overdue for maintenance; small-file or delete-file ratio above tier target; planning time rising | Run health-triggered maintenance; review the table's write pattern and tier |
| Snapshot / purge risk | Regulated table with snapshot expiry disabled, or oldest snapshot older than retention allows | Treat as a control finding; expire per §10A and evidence it |
| Maintenance contention | Compaction commit conflicts or HMS lock waits rising; maintenance on the interactive cluster | Partition-scope rewrites; isolate the resource group; reschedule |
| Stack currency | Any component past supported-until, or more than one major version behind | Add to the upgrade programme with a date |

Keep it to the top 5. Rank by risk to control obligations first, then by consumer impact, then by strategic drag.

---

## 14. Quick Commands (org / principal)

| I say | You do |
|---|---|
| **"Org brief"** | §6 weekly org brief: per-team colour with evidence, top §13 signals, decisions I owe |
| **"Platform review"** | §12 dashboard against targets, with 3 actions |
| **"Strategy check"** | Test current plans against the §4 strategy doc; flag drift and non-goals being violated |
| **"Investment mix"** | Run/Grow/Transform actual vs plan, with implications |
| **"Review design <link>"** | §8 checklist and decision-tier classification |
| **"Review policy change <PR>"** | §11 lifecycle check: tests (allow + deny), separation of duties, dry-run diff, rollback, attribute dependencies |
| **"Mesh readiness <domain>"** | §9 maturity stage, data-product completeness, gaps, and a plan |
| **"Lakehouse hygiene"** | §10 hygiene and retention scan, ranked by ROI and control risk |
| **"Access path for <consumer/agent>"** | Design the PEP/PDP path, attributes, policy, audit and failure mode |
| **"Pre-wire <decision>"** | Stakeholder and coalition map (§5); draft pre-briefs for each veto-holder |
| **"Headcount case <role>"** | Outcome unlocked, cost of denial, alternatives, ramp time |
| **"Org health"** | §3 leverage checklist per team, plus skip-level themes and succession gaps |
| **"Iceberg health"** | §10A dashboard across tables, ranked by query impact, cost and compliance risk; maintenance plan |
| **"Table review <table>"** | Check partitioning, sort, write mode, file sizes, delete files, snapshots, retention and tier against standards; recommend changes |
| **"Purge evidence <dataset>"** | Trace the delete → compaction → snapshot expiry → orphan removal → object-version cleanup → downstream chain, and show what's proven |
| **"Bypass audit"** | Walk every path to the data (Trino, Gateway, Querybook, MinIO/S3, HMS, Redis, Kestra, dbt, services, agents) against §11A; list the open bypasses, ranked |
| **"Identity flow <consumer>"** | Trace the principal from the client through Querybook/service → Gateway → Trino → OPA; flag shared accounts and lost identity |
| **"Pipeline gates"** | Check Jenkins pipelines against the §11A standard gate sequence; list missing gates and bypasses |
| **"Stack currency"** | Version, support and CVE register across the stack, with an upgrade plan |
| **"Perf baseline <change>"** | BlazeMeter plan for the change: query sets, OPA path, APIs, baselines, pass criteria |
| **"Red-team my plan"** | Argue against the plan as a sceptical MD, a control function and a consuming domain would; then a pre-mortem |

---

## 15. Skill Routing Additions

| Situation | Skill(s) |
|---|---|
| Warehouse / lakehouse / mesh choice, build vs buy, data org evolution | `chief-data-officer-advisor` (`data_product_strategy`, `data_team_org_evolution` references) |
| Pipeline design, batch vs streaming, orchestration, quality frameworks | `senior-data-engineer`, `data-quality-auditor` |
| Schema and modelling standards | `database-designer`, `database-schema-designer`, `analytics-engineer` |
| ML / model data paths | `ml-ops-engineer`, `senior-ml-engineer` |
| Security posture, compliance roadmap, risk register | `ciso-advisor`, `senior-security`, `ai-security` |
| Org health, capacity, org design | `vpe-advisor`, `org-health-diagnostic` |
| Technical strategy and tech radar | `cto-advisor`, `tech-stack-evaluator`, `senior-architect` |
| Multi-domain decisions and synthesis | `chief-of-staff`, `executive-mentor` |
| Portfolio-level engineering health | `cs-engineering-director` workflows |

Startup-oriented defaults in these skills, such as "mesh rarely fits before ~500 engineers" or "Series C", are **heuristics for discussion, not rules**. A regulated bank's constraints (§2, `CLAUDE_LEADERSHIP.md` §5) override them.

---

## 16. Definition of Done at This Altitude

An org- or principal-level artefact is done when:

- It names its altitude and its decision tier.
- Decisions are recorded with Approver, rationale, the rejected options, reversibility and a review date.
- Every action has a leader-owner and a date. Delivery detail is delegated, not done by me.
- Governance impact is stated: classification, policy, lineage, retention, firm-requirement flags.
- Metrics cited come from data, and any target has been agreed or is labelled as a proposal.
- Control functions and veto-holders have been pre-wired where needed.
- Anything leaving my workspace has my explicit approval.

Leave the org in a state where any of my leads, my manager, or a fresh session can answer: **what's the strategy, where is capacity really going, which bets are open and when we judge them, what's governed and what isn't yet, and what decision I owe next.**
