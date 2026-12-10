Cyberstorm Programme – Meeting Summary

1. Purpose of the meeting

The meeting focused on establishing the programme’s operating model, status reporting expectations, escalation process, resource allocation, team integration, delivery milestones and success metrics.

This was an expectation-setting meeting rather than a formal delivery status meeting.

2. Status reporting expectations

The Programme Lead requested that each workstream lead provide an update within two minutes, covering five key points:

#	Status update
1	What did you accomplish?
2	What are you currently working on?
3	What did your team accomplish?
4	What is your team doing next?
5	What external dependencies, blockers or issues require escalation?

Escalation of blockers is the highest priority.

External dependencies must be raised promptly rather than waiting several weeks for resolution. The primary purpose of the status meeting is to ensure smooth execution and provide leadership support where necessary.

Detailed technical, architectural and design discussions should be taken offline or discussed in dedicated execution calls.

3. Resource allocation

Committed resources

76

Recorded resources

32

Not yet recorded

44

42.1% of committed resources recorded in the spreadsheet.

Several teams have not yet populated their resource allocation details. All workstream leads must update the central resource tracker, confirm availability and identify discrepancies against committed headcount.

The difference represents a documentation gap, not necessarily a resource shortage.

4. Team integration and onboarding

Cyberstorm engineers must be treated as fully integrated members of existing engineering teams.

The principle is one team, one book of work, rather than creating separate teams for existing and incoming engineers.

Expected update for Thursday

Team integration checklist

0/9 completed

Identify all assigned engineers.

Establish initial contact with every engineer.

Invite engineers to existing team ceremonies.

Share onboarding and technical documentation.

Provide necessary system access.

Establish mentoring and buddy arrangements.

Identify and assign meaningful work.

Highlight outstanding onboarding blockers.

Update the central resource allocation tracker.

Thursday’s meeting will focus on team integration progress rather than formal delivery status.

5. Programme success metrics

The programme should identify meaningful success metrics that demonstrate its direct contribution to Cyber Operations.

High-level aggregate metrics can be influenced by external factors such as incoming workload, vulnerability volumes and operational staffing.

More granular metrics should therefore be considered.

High-level metric	Underlying success metric
Mean Time to Detect	Data availability and detection latency
Mean Time to Respond	Execution time per response action
Vulnerability remediation	Processing time per vulnerability
Vulnerability backlog	Processing time for critical vulnerabilities
Operational efficiency	Manual effort eliminated
Data accessibility	Search and retrieval latency
Automation	Manual versus automated execution time

Both quantitative metrics and qualitative outcomes should be captured.

For example, introducing a capability that reduces a security response action from several hours to seconds represents significant value, even if that action occurs infrequently.

Dedicated ownership of programme success metrics was discussed but not finalised.

6. Roadmap and delivery milestones

Delivery milestones must be realistic, evidence-based engineering forecasts rather than arbitrary management commitments.

Milestones should consider scope, work breakdown, engineering complexity, team capacity, technical readiness and external dependencies.

Potential milestones discussed:

Workstream	Potential milestone
Mobius	AWS migration and platform availability
CyberFlow 3	ClickHouse integration
Foundation	Improved operational query capabilities
Search	Alpha and beta capability releases
First Light	Incremental telemetry onboarding
Event Horizon	Incremental capability delivery
Unified Ops Workflow	Prioritised workflow implementation
AI Agents	Incremental delivery of auditable automation capabilities

Some workstreams are continuously evolving platforms and should have incremental milestones rather than a single programme completion date.

No specific delivery dates were formally committed.

7. Streaming feed onboarding and data architecture

Approximately 60 tickets have been identified to support the migration of existing CyberSplunk streaming feeds into CTC Foundation.

The discussion identified three architectural layers.

Semantic and Conceptual Layer

Security events, entities, processes and relationships

Normalised Data Layer

OCSF, authentication models and network models

Raw Queryable Data Layer

Structured telemetry, CyberFlow and Apache Iceberg

Source Telemetry

Security logs, endpoint events, network events and streaming feeds

The strategic direction is to enable users to query meaningful security concepts and events rather than individual raw log records.

Raw telemetry should remain accessible, while normalised and semantic layers simplify operational queries and investigations.

Further architectural discussion is required to establish the target data model.

8. Action items

Action	Owner	Timeline
Update resource allocation spreadsheet	Workstream Leads	Immediate
Engage and onboard assigned engineers	Team Leads	Before Thursday
Confirm resource availability	Programme Coordinator	Ongoing
Add status reporting format to meeting invitations	Programme Coordinator	Before recurring calls
Centralise programme status reporting	Programme Coordinators	Ongoing
Establish planned time-off tracker	Programme Coordinator	Immediate
Identify granular success metrics	Workstream Leads	Ongoing
Define engineering-backed milestones	Workstream Leads	Following technical assessment
Escalate external blockers	All Workstream Leads	Immediate
Define telemetry onboarding and target data model	Architecture Leads	Further discussion

Recurring two-minute status report template

Workstream: Mobius / Foundation

1. Individual accomplishments

2. Current individual activities

3. Team accomplishments

4. Team’s next steps

5. Blockers, external dependencies and escalations

* Blocker:
* Dependency:
* Business impact:
* Outstanding since:
* Leadership assistance required:

Team integration – initial onboarding period

* Engineers assigned:
* Engineers onboarded:
* Work allocated:
* Outstanding onboarding issues:

Key priorities

* Execution: Maintain consistent delivery progress.
* Escalation: Raise external blockers immediately.
* Integration: Operate as one unified engineering team.
* Milestones: Establish realistic, engineering-backed forecasts.
* Measurement: Demonstrate tangible improvements to Cyber Operations.
* Communication: Report outcomes, not just engineering activities.

This is the anonymised version. All personal names have been excluded and replaced with functional roles. Unconfirmed milestones and proposed metrics have been distinguished from agreed commitments.