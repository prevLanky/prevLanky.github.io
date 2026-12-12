# Logging, detection and incident response

Security telemetry is useful only when it answers an investigation question and reaches an
owner who can act. Logging every event without scope or review creates cost and may expose
additional sensitive data.

## Define telemetry objectives

For each log source, define:

* protected objective;
* expected security or operational event;
* collection source and owner;
* data fields required for action;
* sensitive fields that must be minimized;
* retention period;
* integrity and access control;
* destination and failure alert;
* detection or runbook using it;
* deletion or archive process.

A source that is not connected to an alert or evidence need may still be useful for forensic
collection. It should have an explicit retention and cost decision.

## Log quality

Useful security logs include:

* timestamp from a synchronized source;
* actor or security principal;
* action or event type;
* target resource;
* outcome;
* source network or device context;
* correlation or trace identifier;
* policy or rule identifier where relevant;
* before and after state for configuration changes;
* record of the logging or event collection failure.

Avoid logging raw secrets, full sensitive payloads or unnecessary personal identifiers. Error
messages may expose paths, internal data or credentials. Test logs with the same abuse cases as
the application.

## Detection design

Start from a scenario:

**attacker or failure -> observable action -> available telemetry -> decision -> response**

A rule should have:

* a documented hypothesis;
* data source and field assumptions;
* expected false-positive conditions;
* severity and confidence;
* affected asset and identity context;
* owner;
* triage steps;
* containment options;
* test event;
* measurement period.

Detection coverage is not measured only by the number of rules. Useful metrics include:

* source coverage;
* time to detect;
* time to triage;
* false-positive rate;
* events closed with no evidence;
* missed-test or synthetic-event result;
* source ingestion delay;
* percentage of incidents with complete actor and target context.

## Alert engineering

An alert should provide enough context to begin triage. At minimum include:

* what behavior triggered;
* which account, workload or asset is involved;
* when and where it occurred;
* severity and confidence;
* related identity or network activity;
* suggested investigation action;
* a link to evidence or query;
* response owner.

Suppressing a noisy rule is not the same as tuning it. A temporary suppression should record why,
who approved it and an expiry.

## Centralization and separation

Security data should have restricted write and read paths. A workload administrator should not
necessarily be able to alter or delete incident evidence. Depending on the threat model, retention
may require an independent account, region or tamper-resistant destination.

Centralization improves correlation, but it creates:

* a valuable target;
* high-volume ingestion cost;
* tenant and region dependencies;
* data residency constraints;
* central role assignment risk;
* dependence on the source system being able to forward evidence.

## Incident lifecycle

1. **Detect:** create a case and preserve initial evidence.
2. **Scope:** identify accounts, assets, records and time range.
3. **Contain:** stop the abuse while preserving evidence and availability.
4. **Eradicate:** remove unauthorized access, malicious material or unsafe configuration.
5. **Recover:** restore verified state and credentials.
6. **Review:** compare timeline, controls and detection outcome.
7. **Improve:** add tests, detections, ownership or system changes.

Containment should be reversible and owned. For example, isolating a device may stop lateral
movement but prevent memory collection or disrupt a critical service. The decision should record
the tradeoff.

## Common incident mistakes

* collecting logs but losing them because of a local disk or credential issue;
* restoring a system before the attacker, secret or vulnerable path is removed;
* rotating only passwords while API keys or sessions remain active;
* running eradication with an identity that is itself compromised;
* deleting evidence to restore normal operations;
* focusing on the first infected host instead of the entry and lateral movement path;
* closing an incident without defining the unresolved risk or owner;
* treating a SIEM alert as proof of compromise or a successful containment;
* using emergency access for routine remediation.

## Response authority

An incident should name:

* incident commander;
* technical owner;
* business or asset owner;
* legal and privacy owner if required;
* communications authority;
* evidence custodian;
* recovery authority;
* closure approver.

Authority should distinguish investigation, containment, communication and recovery. One person
with too many roles can act quickly but increase the risk of untracked access or premature
disclosure.

## Exercise detections

Validation should include:

* synthetic event with known outcome;
* source ingestion delay and outage;
* malformed or missing fields;
* false-positive and benign test;
* access to evidence by the correct analyst role;
* playbook or automation approval;
* containment and recovery test;
* evidence preservation during outage;
* post-incident review and rule update.

Synthetic testing should produce a clearly labeled event and not trigger production response
automation without approval.
