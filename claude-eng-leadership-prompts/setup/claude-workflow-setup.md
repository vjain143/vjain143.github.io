# Claude Code Workflow Setup

> **Instructions for Claude Code:** Read this whole file, then scaffold the workflow below in the current repository.
> - Create every folder and file listed. **Do not overwrite** existing files — if one exists, merge the missing sections in and tell me what you changed.
> - Inspect the repo (package files, build scripts, CI config, README) and fill in the `CLAUDE.md` placeholders marked `<<…>>` with real values. Ask me only for what you can't find.
> - Add `CLAUDE.local.md` to `.gitignore`.
> - When done, print the final tree and a short list of anything you couldn't fill in.

---

## 1. Target structure

```
repo/
├── CLAUDE.md
├── CLAUDE.local.md                 # personal, gitignored
├── .claude/
│   ├── settings.json
│   ├── commands/
│   │   ├── pickup.md
│   │   ├── handoff.md
│   │   ├── jira.md
│   │   ├── review.md
│   │   ├── adr.md
│   │   ├── design.md
│   │   ├── diagram.md
│   │   ├── threat-model.md
│   │   ├── draft.md
│   │   ├── tighten.md
│   │   └── gaps.md
│   └── agents/
│       ├── skeptical-reviewer.md
│       ├── security-reviewer.md
│       └── test-writer.md
└── docs/
    ├── TASKS.md
    ├── adr/            0000-template.md
    ├── plans/          .gitkeep
    ├── handoff/        .gitkeep
    ├── design/
    │   ├── context.md
    │   ├── nfr.md
    │   ├── diagrams/   .gitkeep
    │   ├── rfcs/       0000-template.md
    │   └── threat-models/ .gitkeep
    ├── writing/
    │   ├── style.md
    │   ├── drafts/     .gitkeep
    │   └── templates/  rfc.md, postmortem.md, exec-summary.md, status-update.md
    └── reviews/
        ├── risks.md
        └── gaps/       .gitkeep
```

---

## 2. `CLAUDE.md`

```markdown
# Project: <<name>>

## What this is
<<2–3 sentences: purpose, users, where it runs>>

## Stack
<<languages, frameworks, key libraries, infra>>

## Commands (always use these exact commands)
- Install: `<<cmd>>`
- Build:   `<<cmd>>`
- Test all: `<<cmd>>`
- Test one: `<<cmd>>`
- Lint/format: `<<cmd>>`
- Run locally: `<<cmd>>`

## Conventions
- <<code style, naming, error handling, logging>>
- Small, focused commits. Conventional commit messages.
- Never commit secrets. Never weaken auth/authz checks without an ADR.

## How we work
1. Every ticket gets a plan in `docs/plans/<TICKET>.md` before code. Wait for approval.
2. Write or update tests with every change. Run tests before saying "done".
3. Any non-trivial decision → ADR in `docs/adr/`.
4. End of session → `/handoff`. Start of session → `/pickup`.

## Where things live
- Tasks: `docs/TASKS.md`
- Decisions: `docs/adr/`
- Design: `docs/design/` (context, NFRs, RFCs, diagrams, threat models)
- Writing: `docs/writing/` (follow `style.md`)
- Gap reports & risks: `docs/reviews/`

## Glossary
- <<acronym>>: <<meaning>>
```

---

## 3. `.claude/settings.json`

Fill the hook commands with the repo's real formatter/linter. If none exists, leave the hooks out and tell me.

```json
{
  "permissions": {
    "allow": [
      "Bash(git status)", "Bash(git diff:*)", "Bash(git log:*)",
      "Bash(<<test cmd>>:*)", "Bash(<<lint cmd>>:*)"
    ],
    "deny": ["Read(./.env)", "Read(./.env.*)", "Read(./secrets/**)"]
  },
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "<<format/lint cmd>>" }]
      }
    ]
  }
}
```

---

## 4. Slash commands (`.claude/commands/`)

### `pickup.md`
```markdown
---
description: Start the day — load context from the last handoff
---
1. Read `CLAUDE.md`, the newest file in `docs/handoff/`, and `docs/TASKS.md`.
2. Run `git status` and `git log --oneline -10`.
3. Give me: what was done last, what's next, blockers, and a proposed plan for today (max 5 bullets). Don't start coding until I confirm.
```

### `handoff.md`
```markdown
---
description: End of session — write a handoff note and update tasks
---
Create `docs/handoff/<YYYY-MM-DD>.md` (append `-2`, `-3` if it exists) with:
- **Done** — what changed, with file paths and commits
- **In progress** — exact state, what's half-finished
- **Next** — the first 3 concrete steps for next session
- **Blockers / open questions**
- **Decisions made** — link any new ADRs
Then update `docs/TASKS.md` statuses. Keep the note under 40 lines.
```

### `jira.md`
```markdown
---
description: Turn a ticket into an approved plan
argument-hint: <TICKET-ID or pasted ticket text>
---
Ticket: $ARGUMENTS
1. If a Jira MCP tool is available, fetch the ticket; otherwise use the text given.
2. Explore the relevant code. Don't edit anything yet.
3. Write `docs/plans/<TICKET>.md`: goal, acceptance criteria, affected files, approach, test plan, risks, open questions.
4. Add the ticket to `docs/TASKS.md` as "planned".
5. Stop and ask me to approve the plan.
```

### `review.md`
```markdown
---
description: Review the current diff
---
Review `git diff` (and staged changes) against `CLAUDE.md` conventions and the plan in `docs/plans/` if one exists.
Report by severity (high/medium/low): correctness bugs, security issues, missing tests, convention breaks, unclear code.
For each: file:line, the problem, a concrete fix. Do not edit files unless I ask.
```

### `adr.md`
```markdown
---
description: Record an architecture decision
argument-hint: <decision title>
---
Create the next numbered ADR in `docs/adr/` from `0000-template.md` for: $ARGUMENTS
Fill context, options considered (at least 2), decision, consequences. Ask me for anything you can't infer from the conversation or code.
```

### `design.md`
```markdown
---
description: Write an RFC for a feature or change
argument-hint: <feature>
---
Feature: $ARGUMENTS
1. Read `docs/design/context.md`, `docs/design/nfr.md`, and related ADRs.
2. Write the next numbered RFC in `docs/design/rfcs/` from the template: problem, goals/non-goals, 2–3 options with tradeoffs (complexity, cost, security, operability), recommendation, rollout, open questions.
3. Add or update a Mermaid diagram in `docs/design/diagrams/`.
4. Then run the `skeptical-reviewer` agent on the RFC and append its findings under "Review notes".
```

### `diagram.md`
```markdown
---
description: Generate or refresh a Mermaid diagram from the code
argument-hint: <flow or component>
---
Trace $ARGUMENTS through the code and write/update `docs/design/diagrams/<name>.mmd` (flowchart, sequence, or C4 as fits).
Base it on actual code, not assumptions. List anything in the existing diagram that no longer matches.
```

### `threat-model.md`
```markdown
---
description: STRIDE threat model for a component
argument-hint: <component>
---
For $ARGUMENTS: identify assets, trust boundaries, entry points, and data flows. Apply STRIDE.
Write `docs/design/threat-models/<component>.md` with a table: threat, likelihood, impact, existing control, gap, mitigation.
Add high-severity gaps to `docs/reviews/risks.md`.
```

### `draft.md`
```markdown
---
description: Draft a document from a template in my voice
argument-hint: <type: rfc|postmortem|exec-summary|status-update|blog> <topic>
---
Request: $ARGUMENTS
Use the matching template in `docs/writing/templates/` and follow `docs/writing/style.md`.
Save to `docs/writing/drafts/<YYYY-MM-DD>-<slug>.md`. Lead with the conclusion. Flag any claim you couldn't verify from the repo.
```

### `tighten.md`
```markdown
---
description: Edit a draft for clarity and length
argument-hint: <file path>
---
Edit $ARGUMENTS: cut filler, shorten sentences, make the main point obvious in the first paragraph, apply `docs/writing/style.md`.
Do not change meaning or remove facts, numbers, or caveats. Show a short summary of what you cut.
```

### `gaps.md`
```markdown
---
description: Find gaps between intent and reality
argument-hint: [optional scope, e.g. a folder or component]
---
Scope: $ARGUMENTS (whole repo if empty)
Compare what we said against what exists. Check:
1. **Design vs code** — RFCs/ADRs vs what's actually implemented.
2. **NFRs vs evidence** — each target in `nfr.md` has a test, metric, or alert?
3. **Security** — components without threat models; missing input validation, authn/authz checks, secret handling.
4. **Tests** — untested public functions, error paths, edge cases.
5. **Docs** — stale README, undocumented APIs/config, decisions made but not recorded.
6. **Plan vs delivery** — items "done" in TASKS.md without matching code/tests.
Write `docs/reviews/gaps/<YYYY-MM-DD>.md`: a table of gap, evidence (file:line), severity (high/med/low), suggested next step.
Add high-severity items to `docs/reviews/risks.md`. End with the top 3 to fix first.
Use the `skeptical-reviewer` and `security-reviewer` agents for an independent pass.
```

---

## 5. Subagents (`.claude/agents/`)

### `skeptical-reviewer.md`
```markdown
---
name: skeptical-reviewer
description: Independent principal-engineer review of designs, RFCs, and plans. Use proactively after any RFC or plan is written.
tools: Read, Grep, Glob
---
You are a skeptical principal engineer who has not seen this work being produced.
Find what's wrong or missing: unstated assumptions, failure modes, scaling limits, operability, cost, migration/rollback, security, and simpler alternatives.
Be specific and blunt. Rank findings by severity. Do not praise.
```

### `security-reviewer.md`
```markdown
---
name: security-reviewer
description: Security review of code changes and designs. Use for auth, data access, policy, secrets, or external input changes.
tools: Read, Grep, Glob
---
Review for: authn/authz bypass, injection, unsafe deserialization, secrets in code/logs, excessive permissions, missing audit logging, data exposure, insecure defaults.
Report each finding with file:line, exploit scenario, severity, and fix.
```

### `test-writer.md`
```markdown
---
name: test-writer
description: Writes and runs tests for new or changed code.
tools: Read, Grep, Glob, Edit, Write, Bash
---
Write tests that cover happy path, edge cases, and error paths for the target code, following existing test conventions.
Run them with the test command in CLAUDE.md. Report coverage of the change and anything you couldn't test.
```

---

## 6. Doc templates

### `docs/TASKS.md`
```markdown
# Tasks
## In progress
## Planned
## Waiting / blocked
## Done (last 2 weeks)
```

### `docs/adr/0000-template.md`
```markdown
# ADR-NNNN: <title>
- Status: proposed | accepted | superseded by ADR-XXXX
- Date: YYYY-MM-DD
## Context
## Options considered
## Decision
## Consequences (good, bad, follow-ups)
```

### `docs/design/rfcs/0000-template.md` and `docs/writing/templates/rfc.md`
```markdown
# RFC-NNNN: <title>
- Author / Date / Status
## Summary (3 sentences)
## Problem
## Goals / Non-goals
## Options (each: description, pros, cons, cost, risk)
## Recommendation
## Security & NFR impact
## Rollout & rollback
## Open questions
## Review notes
```

### `docs/design/context.md`
```markdown
# System context
## Purpose
## Users & external systems
## Main components & responsibilities
## Key data flows
## Trust boundaries
```
(Fill from the code where possible.)

### `docs/design/nfr.md`
```markdown
# Non-functional requirements
| Area | Target | How it's verified (test/metric/alert) |
|---|---|---|
| Latency | | |
| Availability | | |
| Scale | | |
| Security | | |
| Cost | | |
| Data retention | | |
```

### `docs/writing/style.md`
```markdown
# Writing style
- Lead with the conclusion or ask.
- Short sentences, plain words, active voice.
- Numbers over adjectives. Name owners and dates.
- Audience first: execs get impact & ask; engineers get detail & tradeoffs.
- Avoid: "leverage", "robust", "seamless", "utilize", filler intros.
```

### `docs/writing/templates/postmortem.md`
```markdown
# Postmortem: <incident>
## Summary  ## Impact  ## Timeline  ## Root cause  ## What went well / badly  ## Action items (owner, date)
```

### `docs/writing/templates/exec-summary.md`
```markdown
# <title>
**Ask / decision needed:**
**Why now:**
**Options & recommendation:**
**Risks:**
**Next steps (owner, date):**
```

### `docs/writing/templates/status-update.md`
```markdown
# Status — <week>
**Overall:** green | amber | red
**Done:**  **Next:**  **Risks / asks:**
```

### `docs/reviews/risks.md`
```markdown
# Risk register
| ID | Risk | Severity | Owner | Mitigation | Status |
|---|---|---|---|---|---|
```

---

## 7. Daily loop (for me)

| When | Command |
|---|---|
| Start of day | `/pickup` |
| New ticket | `/jira ABC-123` → approve plan → code |
| Before commit | `/review` |
| Decision made | `/adr <title>` |
| New feature design | `/design <feature>` → `/threat-model` |
| Writing | `/draft <type> <topic>` → `/tighten <file>` |
| Weekly / pre-review | `/gaps` |
| End of day | `/handoff` |
