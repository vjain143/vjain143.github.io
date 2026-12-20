IDAC Invoker Chain – Technical Design
Draft for architecture review; 20 December 2026
Objective: Trace and authorize every delegated access request.
1. Context and requirements
The IDAC demonstration identified a gap in end-to-end authorization visibility. Existing OPA decision events are transported through CyberFlow into a Mobius Iceberg table, but the full chain of callers is not currently captured. The recorded identity may represent the last hop rather than the original requester.
A request can traverse Galaxy, an AI agent and Trino or Portico. IDAC must distinguish the originating identity from the component acting on its behalf, evaluate the relevant intent, and support reconstruction of the request journey.
Meeting outcome
Status
Record the original requester and the full invoker journey; make it possible to reconstruct what happened.
Requested enhancement
Evaluate agent access only when explicitly permitted by the relevant policy, even if other invokers match.
Confirmed design requirement
Support ordinary invoker OR semantics and validate AND semantics, including contractor plus Galaxy.
AND coverage to verify
Consider OpenTelemetry for correlation; the audit-lineage enhancement should not block release.
Suggested approach; non-blocking
Scope
This document covers invoker-chain construction, authorization, security controls, audit telemetry and acceptance tests. It excludes the separate ICA and Kubernetes review. Proposed schemas, mechanisms and rollout steps require architecture agreement.
Source: IDAC review transcript, 18 December 2026; participants anonymised.

2. Request model and trust boundaries
Separate the original subject (the identity initiating the workflow), current actor (the authenticated caller of the target), ordered invoker chain (verified delegated actors), and target (resource service). Human classifications such as employee or contractor should come from authoritative identity attributes, not arbitrary hop names.
Stage
Example
Responsibility
Origin
Employee E123
Authenticate requester; establish immutable subject.
Application
Galaxy
Validate incoming context; delegate to agent.
Agent
Agent A456
Authenticate workload; request constrained access.
Target
Trino or Portico
Verify delegation; send normalized input to OPA.
Decision
OPA
Evaluate policy; emit decision and chain reference.
Proposed propagation mechanism
• At every trusted boundary, validate issuer, signature, audience, expiry and the authenticated caller; reject unauthorized delegation or inconsistent identity.
• Use a platform-issued delegation credential or trusted gateway-mediated context. Each authorized intermediary records its own hop; preserve the original subject and bind the chain to the request.
• Derive agent classification from trusted workload identity metadata. Reject missing, malformed, incomplete or untrusted chains when needed for authorization; do not treat them as human-only access.
• Limit chain depth and event payload size; detect loops or invalid transitions and prevent unauthorized replay according to credential semantics.
RFC 8693 defines an actor claim for delegation in token exchange; assess whether existing identity infrastructure supports it. Historical nested actors are not automatically authorization claims under that standard. See RFC 8693, sections 2 and 4.1.

3. Authorization semantics
For each candidate policy, evaluate role, resource, action, invoker conditions and the agent guard together. Use a valid policy match; an ordinary allow must never bypass the agent guard. Preserve existing deny precedence and verify the actual policy-combination model.
Condition
Expected result
Any-of [employee, galaxy]
At least one trusted condition matches.
All-of [contractor, galaxy]
Both conditions match; ordering is not implied.
Chain contains agent; policy omits agent
Policy does not grant access.
Chain contains agent; policy explicitly permits agent
Continue evaluating every other requirement.
Multiple policies match
An allow is valid only through a policy satisfying the agent guard and all remaining conditions.
Chain cannot be verified
Do not authorize on the basis of missing or untrusted context.
Illustrative policy contract
Intent: threat hunting; role: analyst; invokers: all-of [employee, galaxy, agent]; action: read. This is conceptual notation, not the approved YAML schema.
The Orchestrator should generate a per-policy guard that requires either no agent in the verified chain or explicit agent authorization in that policy. An editable common base intent alone is insufficient. A negated, wildcard or otherwise indirect match must not count as explicit agent authorization.
Design questions to resolve
• Does “agent” authorize all verified agents or only named identities? Are nested agents separately restricted?
• Does the invoker language require ordered chains or only membership conditions? How are mixed any/all expressions validated?
• How are direct service calls, scheduled workflows, cross-tenant delegation and legacy clients classified?

4. Audit event and observability
Extend the existing OPA decision pipeline with structured authorization lineage, or retain it in a linked audit store. The following proposed fields are illustrative and should be aligned with the actual event contract.
Field
Example / meaning
decision_id, timestamp
Unique decision identifier and UTC event time.
trace_id, span_id, request_id
Correlate distributed execution and authorization.
original_subject
Stable identifier or approved pseudonym; subject type and tenant.
current_actor, invoker_chain
Verified caller; ordered list of hop IDs, types, tenant and sequence.
target, resource, action
Trino; catalog.schema.table; SELECT.
policy_id, policy_version
Intent identifier and bundle revision; matched rule(s) where available.
decision, reason
DENY; AGENT_NOT_EXPLICITLY_AUTHORIZED.
chain_verification
Verified / invalid / incomplete; schema version.
Proposed flow
Verified request context → target adapter → OPA → CyberFlow → Mobius Iceberg → investigation using Trino. OpenTelemetry trace correlation can supplement this pipeline, but should not replace verified identity context or durable authorization records.
Treat external trace headers as untrusted; minimize sensitive attributes, restrict telemetry access and avoid exporting credentials or raw tokens. See OpenTelemetry context propagation security guidance and sensitive-data handling.
Do not depend on sampled traces for completeness of authorization audit events. Define audit retention, access control, delivery guarantees, duplication handling and failure alerts with the governance and platform teams.

5. Acceptance tests and rollout
Scenario
Expected outcome
Employee → Galaxy; policy allows direct access
Allow if remaining conditions match.
Employee → Galaxy → agent; agent not listed
Deny, even when employee matches any-of.
Agent explicitly authorized but role/action fails
Deny.
Contractor → Galaxy; all-of requires both
Match; missing either condition fails.
Agent appears in an intermediate hop
Agent guard applied regardless of final actor type.
Forged, truncated or missing chain
Reject or fail securely; record verification outcome.
Two policies overlap; only one allows an agent
Authorize only if that policy fully matches and no applicable deny overrides it.
Multi-hop allow and deny decisions
Reconstruct origin, hops, target, policy revision, decision and reason.
Trace sampled out; duplicate audit events
Decision audit remains reconstructable; duplicates identifiable.
Implementation sequence
• Agree schema, trust model and agent semantics; document behavior and supported intent syntax.
• Add Orchestrator guard and adapter verification; extend functional and negative tests.
• Extend OPA decision telemetry; instrument correlation and verify reconstruction in Iceberg.
• Pilot in test and audit mode, measure event integrity and latency, then review rollout gates.
Release distinction: the meeting explicitly described audit lineage as non-blocking. Treat secure agent authorization as a recommended production acceptance criterion; its implementation and release status still need confirmation. No delivery dates or owners were agreed for this enhancement.