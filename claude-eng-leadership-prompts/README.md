# Claude Engineering & Leadership Operating Prompts

A layered set of `CLAUDE.md` operating instructions for Claude Code. They turn Claude into:

1. a **senior software engineer** who makes safe, reviewable, Jira-traced changes;
2. a **proactive chief of staff** for an Engineering Manager / Tech Lead / Team Lead;
3. a **staff-level partner for an engineering leader** running a multi-team data platform (data mesh, Iceberg lakehouse, Trino, OPA policy-as-code, Kubernetes).

Each layer builds on the one below it, and the unconditional rules of each layer carry upward.

```text
┌──────────────────────────────────────────────────────────────┐
│ CLAUDE_ENG_LEADER.md   Org / Principal altitude              │
│   strategy · org design · architecture & policy governance   │
│   data mesh · Iceberg table management · Trino/OPA stack     │
├──────────────────────────────────────────────────────────────┤
│ CLAUDE_LEADERSHIP.md   Team altitude                         │
│   honest status · RAID · decisions · dependencies            │
│   operating rhythm · releases · incidents · 1:1s · hiring    │
├──────────────────────────────────────────────────────────────┤
│ CLAUDE_ULTIMATE.md     Engineering                           │
│   plan → approve → phased, review-gated implementation       │
│   Jira traceability · observability · git safety · handoffs  │
└──────────────────────────────────────────────────────────────┘
```

---

## Contents

| File | Purpose |
|---|---|
| [`prompts/CLAUDE_ULTIMATE.md`](prompts/CLAUDE_ULTIMATE.md) | Global software-engineering operating instructions: proportionality tiers, never hiding failures, security, firm requirements, Jira as the system of record, planning vs implementation authority, reviewable phases, observability, handoffs, testing, git safety, orchestration |
| [`prompts/CLAUDE_LEADERSHIP.md`](prompts/CLAUDE_LEADERSHIP.md) | EM / Tech Lead / Team Lead operating system: proactive signals, weekly/sprint/quarterly rhythm, DACI and decision records, pre-mortems, six-section status, RAID with tripwires, dependency and stakeholder maps, Go/No-Go, SLOs and error budgets, blameless PIRs, team health, tech debt, AI agents in the team, 1:1s and hiring |
| [`prompts/CLAUDE_ENG_LEADER.md`](prompts/CLAUDE_ENG_LEADER.md) | Engineering-leader layer: altitude switch (Team / Org / Principal), leading through leaders, strategy and investment mix, org design, FinOps, architecture & policy governance, data mesh operating model, lakehouse architecture, **Iceberg table management**, OPA/ABAC policy lifecycle, component guardrails for the platform stack, leader dashboard |
| [`setup/claude-workflow-setup.md`](setup/claude-workflow-setup.md) | Hand this to Claude Code to scaffold a repo's daily workflow: `CLAUDE.md`, slash commands (`/pickup`, `/handoff`, `/jira`, `/review`, `/adr`, `/design`, `/diagram`, `/threat-model`, `/draft`, `/tighten`, `/gaps`), reviewer subagents, and `docs/` folders for handoffs, ADRs, plans, design, writing and gap reviews |
| [`examples/home-CLAUDE.md`](examples/home-CLAUDE.md) | Example `~/.claude/CLAUDE.md` that loads the engineering and team layers |
| [`examples/leadership-workspace-CLAUDE.md`](examples/leadership-workspace-CLAUDE.md) | Example `CLAUDE.md` for a private leadership/strategy workspace that also loads the leader layer |

---

## Install

```bash
git clone <this-repo-url> ~/claude-prompts
mkdir -p ~/.claude
cp ~/claude-prompts/prompts/*.md ~/.claude/
cp ~/claude-prompts/examples/home-CLAUDE.md ~/.claude/CLAUDE.md   # or merge into your existing one
```

For the leadership workspace (keep it **private** and out of any shared repo):

```bash
mkdir -p ~/leadership && cp ~/claude-prompts/examples/leadership-workspace-CLAUDE.md ~/leadership/CLAUDE.md
```

Then open Claude Code in `~/leadership` and say **"bootstrap my leadership workspace"**.

**Why the layers load separately:** Claude reads everything in `CLAUDE.md` at the start of every session. Keeping the leader layer out of coding sessions saves context and keeps Claude focused on the job in front of it.

---

## Quick commands

| Layer | Say | Claude does |
|---|---|---|
| Team | `Monday brief` / `Friday wrap` | Weekly priorities, decisions owed, ranked signals / what shipped and slipped, plus a draft status |
| Team | `Status for <audience>` | Six-section R/A/G status at the right altitude |
| Team | `Prep 1:1 with <name>` | Private 1:1 prep note |
| Team | `Pre-mortem <initiative>` | Tiger / Paper Tiger / Elephant risk analysis |
| Team | `Decision: <topic>` | Options, reversibility, recommendation, decision record |
| Team | `Go/No-Go <release>` · `PIR <incident>` | Release readiness checklist · blameless post-incident review |
| Team | `What am I missing?` | Full signal scan plus an adversarial read of the plan |
| Org | `Org brief` · `Platform review` · `Investment mix` | Per-team colour with evidence · dashboard vs targets · run/grow/transform split |
| Principal | `Review design <link>` · `Review policy change <PR>` | Architecture checklist · OPA lifecycle check (allow + deny tests, dry-run diff, separation of duties) |
| Data | `Mesh readiness <domain>` | Mesh maturity stage and data-product gaps |
| Data | `Iceberg health` · `Table review <table>` | Table-maintenance dashboard · per-table standards check |
| Data | `Purge evidence <dataset>` | Proves deletion: delete → compaction → snapshot expiry → orphans → object versions → downstream |
| Data | `Bypass audit` · `Identity flow <consumer>` | Every path around Trino/OPA · principal propagation trace |
| Platform | `Pipeline gates` · `Stack currency` · `Perf baseline <change>` | Jenkins gate check · version/CVE register · BlazeMeter plan |

---

## Platform stack covered by the leader layer

Trino · Trino Gateway · Querybook · Apache Iceberg · Hive Metastore · MinIO · S3 · OpenMetadata · Kestra · dbt · OPA/Rego · Redis · Spring Boot · Jenkins · Snyk · SonarQube · BlazeMeter · Kubernetes

---

## Customise

- **Fill in §1 of `CLAUDE_ENG_LEADER.md`** (mission, teams, domains, consumers, governance forums) once. The rest of the file references it.
- **Calibrate the thresholds.** Every signal threshold is a labelled *starting default*. Replace them with your team's baselines.
- **Firm-specific sections.** `CLAUDE_ULTIMATE.md` §8 and `CLAUDE_LEADERSHIP.md` §5 contain organisation-specific requirements. Replace them with your own organisation's policies if you reuse these files elsewhere.
- **Project facts belong in project files.** Build commands, paths and conventions go in each repository's own `CLAUDE.md`. Where the global files and a project file disagree on local facts, the project file wins.

---

## Safety defaults built in

- Claude **drafts**; you **send**. No message, post, invite or escalation goes out without explicit approval.
- People notes never leave the private workspace. Retros and PIRs are blameless.
- Status colours must be backed by evidence. No green outside and red inside ("watermelon" status), and no averaging red into amber.
- Policy and entitlement changes are security changes, always review-gated, with access denied by default.
- No commit to shared branches, force-push, merge, release or deploy without explicit authorisation. Every PR is opened as a draft.

---

## Credits

Frameworks were adapted from these open-source skill libraries:

- [vjain143/claude-skills-alirezarezvani](https://github.com/vjain143/claude-skills-alirezarezvani)
- [vjain143/Claude-Skills](https://github.com/vjain143/Claude-Skills)

Relevant skills include: senior-pm, program-manager, delivery-manager, scrum-master, quarterly-planning, dependency-map, stakeholder-map, status-update-generator, daci-framework, pre-mortem, decision-logger, pm-1on1s, sprint-retrospective, agents-in-the-team, incident-commander, vpe-advisor, cto-advisor, chief-data-officer-advisor, senior-data-engineer, executive-mentor and chief-of-staff. Check those repositories' licences before redistributing derived material.

The OPA/ABAC, Iceberg table-management and stack-guardrail sections are original to this repo.

---

## Disclaimer

These are working instructions for an AI assistant, not organisational policy. AI output remains subject to human review before it is relied on. Verify tool-specific procedures (for example Trino `ALTER TABLE … EXECUTE` options) against the versions you actually run.
