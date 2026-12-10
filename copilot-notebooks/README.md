# Microsoft Copilot Notebooks playbook

Vivek Jain · December 2026

A ready-to-use set of Microsoft 365 Copilot Notebooks for four roles — Lead Engineer, Product Owner, Product Lead and Engineer — with the references to add, notebook instructions to paste in, and reusable prompts, Outlook and Teams automation including a Tuesday/Thursday 4pm status, plus a daily and weekly rhythm across Outlook, Teams, Excel, Word, Loop and PowerPoint.

## Contents

- [How to use this playbook](#how-to-use-this-playbook)
- [Lead Engineer notebooks](#lead-engineer-notebooks)
- [Product Owner notebooks](#product-owner-notebooks)
- [Product Lead notebooks](#product-lead-notebooks)
- [Engineer notebooks](#engineer-notebooks)
- [Daily and weekly rhythm across M365 apps](#daily-and-weekly-rhythm-across-m365-apps)
- [Outlook and Teams automation](#outlook-and-teams-automation)
- [Tuesday and Thursday 4pm status](#tuesday-and-thursday-4pm-status)
- [Tips, limits and governance](#tips-limits-and-governance)
- [Sources](#sources)

## How to use this playbook

Set up 12 standing notebooks: 3 per role, each with fixed references, notebook instructions and a reusable prompt set. A Copilot Notebook is a scoped workspace in the Microsoft 365 Copilot app (also in OneNote) where Copilot answers only from the references you add: Word, Excel, PowerPoint, PDFs, Loop and Copilot Pages, meeting notes and saved chats.

**Setup, once per notebook**

1. Open m365.cloud.microsoft/notebooks (or Copilot Notebooks in OneNote) and select New notebook.
2. Name it with the convention below.
3. Add the references listed for that notebook. Prefer live SharePoint/OneDrive files and Loop pages over exported copies, so answers stay current.
4. Paste the notebook instructions block into the notebook's instructions field, if your tenant shows one. If not, paste it as the first message of each session.
5. Save the prompts as a Copilot Page inside the notebook, so they sit one tap away.
6. Share with the team's Microsoft 365 Group where the notebook is a team asset.

**Naming convention:** `[Role] · [Purpose] · [Product/Team]` — e.g. `LE · Architecture & ADRs · Cyber Data Mesh`.

**Placeholders:** text in [brackets] in the prompts is yours to fill (sprint number, epic name, date range).

## Lead Engineer notebooks

Three notebooks cover the lead's core loops: technical direction, delivery health and people.

### LE-1 · Architecture & ADRs

**References:** architecture decision records (Word/Loop), solution design decks, threat models, platform standards, non-functional requirements, recent design-review meeting recaps from Teams.

**Notebook instructions:**

> You are my architecture co-pilot. Answer only from the references. Always cite the source file. Flag conflicts between documents, missing NFRs (security, resilience, cost, observability) and any decision without an owner or date. Use concise tables for comparisons.

**Prompts:**

- Summarise every decision made in the last [30] days: decision, rationale, owner, ADR link.
- Compare option A [x] vs option B [y] on cost, latency, security, operability and migration effort. Recommend one with trade-offs.
- Draft a new ADR for [decision] using our ADR template: context, options, decision, consequences.
- Which documents contradict each other on [topic, e.g. data retention or auth flow]?
- List open architectural risks with likelihood, impact and suggested mitigation.
- Turn this design into a 6-slide review deck for the architecture board.

### LE-2 · Delivery & Incident Review

**References:** sprint reports exported from Azure DevOps/Jira to Excel, release notes, incident postmortems, on-call handover notes, SLO/SLA dashboards exported to Excel, Teams channel recaps.

**Notebook instructions:**

> Act as my delivery analyst. Spot trends, repeat failures and dependency risks. Quantify where the data allows. Separate facts from assumptions.

**Prompts:**

- What slipped in the last [3] sprints and why? Group by root cause.
- Find recurring themes across postmortems and propose 3 systemic fixes.
- Build a release-readiness checklist for [release] from our standards and open defects.
- Draft the weekly engineering status for leadership: progress, risks, asks, in under 200 words.
- Which services breached SLOs this month, and what actions are still open?

### LE-3 · Team & 1:1s

**References:** 1:1 notes (OneNote/Loop), team goals and OKRs, skills matrix (Excel), career framework, onboarding guide. Keep this notebook private.

**Prompts:**

- Prepare my 1:1 with [name]: last actions, wins, blockers, growth goal, 3 questions to ask.
- Map the skills matrix against next quarter's roadmap and show gaps.
- Draft a 30-60-90 day onboarding plan for a new [role] from our onboarding guide.
- Summarise each person's achievements this half for review season, with evidence links.

## Product Owner notebooks

Three notebooks cover the backlog, stakeholders and sprint ceremonies.

### PO-1 · Backlog & Requirements

**References:** product vision doc, backlog export (Excel), user research notes, feature request log, regulatory/control requirements, definition of ready and done.

**Notebook instructions:**

> You are my product owner assistant. Write user stories as "As a / I want / so that" with Given-When-Then acceptance criteria. Flag stories that lack value, are too large to finish in one sprint, or have hidden dependencies.

**Prompts:**

- Turn these meeting notes into user stories with acceptance criteria and a story-point guess.
- Split epic [name] into thin vertical slices that each deliver user value.
- Rank the top 20 backlog items with WSJF (value, time criticality, risk reduction, job size). Show the scores.
- Which stories fail our definition of ready, and what is missing?
- Find duplicate or overlapping feature requests and merge them.

### PO-2 · Stakeholders & Communication

**References:** stakeholder map, steering committee decks, email threads saved to OneNote, Teams meeting recaps, decision log.

**Prompts:**

- Draft this week's stakeholder update: shipped, next, risks, decisions needed. Plain English, under 150 words.
- What has [stakeholder] asked for in the last [2] months, and what did we commit to?
- Prepare a one-page brief for the steering committee on [topic], with 3 options and a recommendation.
- Write a polite "not now" reply to the request for [feature], with the reason and when we'll revisit.

### PO-3 · Sprint Ceremonies

**References:** current sprint goal, sprint backlog, team capacity sheet (Excel), last retro notes, Teams recaps of planning, review and retro.

**Prompts:**

- Propose a sprint goal and scope for sprint [n] that fits capacity of [x] points.
- Prepare the sprint review agenda and a demo script for each completed story.
- Summarise the retro: top 3 themes, actions, owners. Check if last retro's actions were done.
- Draft release notes for end users from the completed stories.

## Product Lead notebooks

Three notebooks cover strategy, metrics and market context, a level above the PO's backlog.

### PL-1 · Strategy & Roadmap

**References:** product strategy, OKRs, roadmap (PowerPoint/Excel), business cases, budget and headcount plan, leadership offsite notes.

**Notebook instructions:**

> Act as my product strategy partner. Tie every recommendation to an OKR or business outcome. Challenge weak assumptions. Show dependencies and sequencing.

**Prompts:**

- Check the roadmap against our OKRs: which items support no objective, and which objectives have no items?
- Draft a business case for [initiative]: problem, outcome, cost, benefit, risks, success metrics.
- Build a Now / Next / Later view of the roadmap with one-line rationale per item.
- What trade-offs do we face if we cut budget by [15]%? Propose what to drop.
- Turn this strategy into a 10-slide leadership deck with speaker notes.

### PL-2 · Metrics & Outcomes

**References:** KPI exports (Excel/Power BI exports), adoption and usage reports, customer satisfaction surveys, quarterly business reviews.

**Prompts:**

- Summarise this quarter's KPIs vs target, with the 3 biggest movers and likely causes.
- Which features have low adoption 90 days after launch? Suggest keep, fix or retire.
- Draft the QBR narrative: outcomes delivered, misses, lessons, next-quarter focus.
- Pull the top 5 customer pain points from survey comments, with counts and sample quotes.

### PL-3 · Market & Competitive Intel

**References:** analyst reports (PDF), competitor feature comparisons, vendor briefings, internal win/loss notes, web links saved as references.

**Prompts:**

- Build a feature comparison table: us vs [competitor A, B, C].
- What market trends in these reports affect our roadmap in the next 12 months?
- Draft a build / buy / partner assessment for [capability].
- Create an Audio Overview of this notebook so I can catch up on my commute.

## Engineer notebooks

Three notebooks cover hands-on work: the current feature, operations and learning. Code itself stays in GitHub Copilot in your IDE; these notebooks hold the context around it.

### EN-1 · Feature Workspace (one per epic)

**References:** the epic and its stories, design doc, API specs (OpenAPI as Word/PDF), data model, related ADRs, design-review recap.

**Notebook instructions:**

> You are a senior engineer pairing with me. Be precise and technical. Point out edge cases, failure modes, security issues and test gaps. Say "not in references" instead of guessing.

**Prompts:**

- Explain how [component] works end to end, based on the design doc.
- List edge cases and failure scenarios for story [id], then draft test cases for each.
- Draft the technical design section for [change]: approach, interfaces, data changes, rollout, rollback.
- Write a PR description template for this epic: what, why, how tested, risks.
- What questions should I raise in refinement before I estimate this?

### EN-2 · Runbooks & On-call

**References:** runbooks, service catalogue, alert definitions, recent incident postmortems, escalation contacts, deployment guide.

**Prompts:**

- Alert [name] fired. What does the runbook say to check first, and who do I escalate to?
- Draft a postmortem from these incident notes: timeline, impact, root cause, actions.
- Which runbooks are missing steps or reference retired systems?
- Write my on-call handover: open issues, watch items, recent changes.

### EN-3 · Learning & Certifications

**References:** course notes, certification study guides (PDF), internal tech talks, standards docs for a new stack.

**Prompts:**

- Make a 4-week study plan for [certification] from these guides.
- Quiz me with 10 questions on [topic], then explain the answers.
- Explain [concept] as if I know Java but not [new language].
- Create an Audio Overview of chapter [x] for revision.

## Daily and weekly rhythm across M365 apps

About 15 minutes a day keeps every notebook current: feed it from the app where the work happens, then ask it at fixed moments.

| When | App | Action | Notebook |
| --- | --- | --- | --- |
| Daily, 08:45 | Outlook + Copilot | "Summarise unread mail and today's meetings; list what needs my reply" | — |
| Daily, after key meetings | Teams | Save the Copilot meeting recap or Facilitator notes as a reference | LE-1, PO-2, PL-1 |
| Daily, standup | Teams / Loop | Paste the standup Loop component; ask for blockers | PO-3, LE-2 |
| Daily, end of day | Copilot chat | Add useful chats to the notebook so the context isn't lost | Any |
| Monday | Excel | Refresh backlog, capacity and KPI exports in place | PO-1, PO-3, PL-2 |
| Wednesday | Word / Loop | Update ADRs and design docs; ask for conflicts | LE-1, EN-1 |
| Friday | Copilot Notebooks | Generate status updates and the week's decisions log | LE-2, PO-2 |
| Friday | PowerPoint | Create the leadership deck from the notebook | PL-1 |
| Monthly | Notebooks | Remove stale references; archive finished epic notebooks | All |

**Extra M365 helpers worth turning on**

- **Teams Facilitator / Intelligent recap:** gives clean meeting notes to feed notebooks.
- **Loop workspaces:** live team docs; add the Loop page as a reference instead of copies.
- **Planner / To Do:** paste the action list a notebook produces, so actions get owners and due dates.
- **Copilot in Excel:** analyse exports before adding them; the notebook then reasons over clean data.
- **Audio Overview:** turn any notebook into a short spoken summary for commutes.

## Outlook and Teams automation

Three layers cover most email and chat automation: scheduled Copilot prompts for recurring digests, Workflows/Power Automate for event-driven actions, and Copilot in Outlook and Teams for on-demand help.

### 1. Scheduled Copilot prompts (no code)

Run a prompt once in Copilot Chat (Outlook, Teams or m365.cloud.microsoft), hover over it and select **Schedule this prompt**. Manage them under Settings → Scheduled tasks (Task Hub).

| When | Prompt |
| --- | --- |
| Daily, 08:30 | Summarise unread email and Teams mentions from the last 24h. List what needs my reply, ranked by urgency. |
| Monday, 08:00 | List commitments I made in email or Teams last week that are still open. |
| Before 1:1s | Prep my 1:1 with [name]: our recent threads, open actions, blockers. |
| Friday, 16:00 | Summarise this week's decisions from email, chats and meeting recaps, with owners. |

### 2. Workflows / Power Automate (event-driven)

- Email from a key stakeholder or flagged urgent → post a Copilot summary to your Teams chat.
- Email containing "action required" → create a Planner task with a due date.
- Incident email from alerting → post to the on-call Teams channel.
- Weekly Teams channel digest → email to stakeholders.
- Use the Teams Workflows template library for weekly project summaries.

### 3. Copilot in Outlook and Teams (on demand)

- **Outlook:** summarise long threads, Draft with Copilot for replies, turn threads into actions.
- **Teams:** meeting recaps with action items, "what did I miss since Tuesday?" on busy channels, drafting replies.

## Tuesday and Thursday 4pm status

Two scheduled prompts at 15:00 on Tuesday and Thursday give a draft an hour before each 4pm deadline, leaving time to review and send.

**Setup, once**

1. Open Copilot Chat in Outlook, Teams or m365.cloud.microsoft.
2. Paste the Tuesday prompt and run it once.
3. Hover over the prompt → **Schedule this prompt** → weekly, Tuesday, 15:00.
4. Repeat with the Thursday prompt → Thursday, 15:00.
5. Manage both under Settings → Scheduled tasks (Task Hub).

**Tuesday prompt**

> Draft my status update covering Thursday 4pm to now. Use my email, Teams chats and channels, meeting recaps and files from [project/team names]. Format:
> 1. **Headline:** one line with overall RAG (Green/Amber/Red) and why.
> 2. **Done since last update:** 3–5 bullets.
> 3. **In progress / this week:** owner and expected date.
> 4. **Risks & blockers:** impact and help needed.
> 5. **Decisions or asks:** who must act, by when.
>
> Under 200 words, plain English. Flag anything uncertain with [CHECK].

**Thursday prompt:** the same, with the window set to "Tuesday 4pm to now", plus: "Add **Next week:** top 3 priorities, and note anything that slipped from Tuesday's plan."

**Make it sharper**

- Keep sprint and RAID notes in one Loop page or the LE-2 notebook, and add "Use [notebook/Loop page] as the main source" to both prompts.
- Keep last week's sent status as a reference so tone and structure stay consistent.
- Always draft → review → send; check every [CHECK] flag before it goes out.
- Optional: a Power Automate flow at 15:05 that creates an Outlook draft to your distribution list with the Copilot output.

**Guardrails:** scheduled prompts need a Microsoft 365 Copilot licence, and admins control whether they are available. Check your firm's Copilot policy before automating anything that sends email or posts to Teams.

## Tips, limits and governance

Narrow notebooks with fresh references give the best answers; one giant "everything" notebook gives vague ones.

- **Keep scope tight:** one purpose per notebook; start a new feature workspace (EN-1) per epic.
- **Ask for citations:** end prompts with "cite the source file" and spot-check claims before you forward them.
- **Reuse winning prompts:** when a prompt works well, add it to the notebook's prompt page.
- **Permissions carry over:** Copilot respects Microsoft 365 permissions, so shared notebooks only show people what they can already open.
- **Mind classification:** follow your firm's data-classification and Copilot usage policy; keep confidential HR or client data out of shared notebooks.
- **Licensing:** you need a Microsoft 365 Copilot or Copilot Chat licence plus OneDrive/SharePoint; some features (document and deck creation) roll out first to the Frontier program.
- **Verify numbers:** for metrics, check figures against the source Excel or dashboard before they reach leadership.

## Sources

- [How Microsoft Copilot Notebooks works](https://support.microsoft.com/microsoft-365-copilot/how-microsoft-365-copilot-notebooks-works)
- [Get started with Microsoft Copilot Notebooks](https://support.microsoft.com/topic/0775e693-11c6-4d80-8aba-fcc81a737a06)
- [Copilot Notebooks: enhancements to support creation, collaboration and learning](https://techcommunity.microsoft.com/t5/microsoft-365-copilot-blog/copilot-notebooks-enhancements-to-support-creation-collaboration/ba-p/4505360)
- [Schedule your most used Copilot prompts](https://support.microsoft.com/microsoft-365-copilot/schedule-your-most-used-copilot-prompts)
- [Get started with Workflows in Microsoft Copilot](https://support.microsoft.com/en-us/topic/8c6aba25-db31-443d-8319-bc79747b280a)
- [Meet the updated Copilot Notebooks experience](https://techcommunity.microsoft.com/t5/microsoft-365-copilot-blog/meet-the-updated-copilot-notebooks-experience-your-home-for/ba-p/4501383)
