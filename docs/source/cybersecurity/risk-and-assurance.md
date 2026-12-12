# Risk and assurance

Risk describes uncertainty about an undesirable outcome. Assurance is evidence that a system
or control behaves as intended. They are related but not interchangeable:

* risk asks how bad and how likely a failure or attack may be;
* assurance asks what evidence supports the expected behavior;
* a passing test may reduce uncertainty but does not remove business impact;
* a high-severity rating does not prove exploitation or actual exposure.

## A useful risk record

| Field | Required content |
|---|---|
| Asset | Protected service, data, identity or capability |
| Threat | Actor, objective and attack or failure path |
| Exposure | Network, identity, dependency or human prerequisite |
| Impact | Confidentiality, integrity, availability and operational consequence |
| Likelihood | Evidence-based assessment with uncertainty |
| Existing controls | Implemented prevention, detection and recovery |
| Residual risk | Risk remaining after existing controls |
| Acceptance | Owner, expiry and explicit conditions |
| Treatment | Mitigate, transfer, avoid or monitor |
| Evidence | Tests, logs, diagrams, reviews and operational measurements |

A control owner and asset owner may be different. A system owner cannot personally assume away
a business risk that belongs to a regulator, customer or executive accountable for the protected
asset.

## Likelihood and consequence

Likelihood should be justified from evidence, not subjective labels alone. Useful factors include:

* internet or privileged exposure;
* authentication strength and identity reuse;
* patch and configuration age;
* dependency complexity;
* attack history and exploitation availability;
* whether an exploit requires an operator or end-user action;
* control test coverage and monitoring quality;
* the ability to detect and isolate affected components quickly.

Consequence should be measured in operational terms:

* how many users or regions are affected;
* whether confidentiality, integrity or availability changes;
* whether data can be restored or only repurchased;
* whether recovery creates additional exposure;
* whether safety, regulation or contractual obligations apply;
* whether an attacker can retain authority after the immediate issue is repaired.

## Control types

| Type | Purpose | Example |
|---|---|---|
| Preventive | Stop an unwanted event | Authorization, WAF, signing, least privilege |
| Detective | Identify or investigate an event | SIEM rule, audit alert, anomaly detection |
| Deterrent | Increase the cost or visibility of misuse | Activity logging, notification or signing |
| Corrective | Restore expected behavior | Revoke a session or redeploy a known-good version |
| Compensating | Reduce risk while a required control is unavailable | Restricted network or additional review |
| Administrative | Define accountability and behavior | Access review, standard, exception or policy |

No category alone makes a system secure. A preventive control can fail open, a detective control
can generate no actionable alert, and a recovery procedure can destroy usable evidence.

## Defense in depth

Defense in depth is only useful when controls are independent enough to stop different stages
of an attack. Layers that repeat the same misconfiguration do not add depth.

For example, a public application protected by MFA, endpoint restrictions and a valid TLS
certificate still needs server-side authorization. The controls address identity, device and
transport separately. An application that trusts a client-supplied administrator claim must be
fixed regardless of the number of network proxies.

## Assurance evidence

Strong evidence is specific to the control and observable at the point of operation:

* configuration export or policy state;
* source and deployment commit;
* test for approved and denied operations;
* test for failure and interruption;
* audit log showing the approved actor and action;
* alert test with a known synthetic event;
* recovery exercise with measured outcome;
* patch or exception record with expiry;
* independent review of critical assumptions.

Weak evidence includes:

* a vendor feature page;
* a control marked enabled in a portal;
* a passing unit test unrelated to the security invariant;
* absence of findings from a limited scanner;
* approval of a diagram after implementation has diverged;
* renewal of an exception without retesting.

## Common assurance failure patterns

* **Coverage ambiguity:** a service is enabled but only some subscriptions or endpoints are
  onboarded.
* **Version drift:** configuration is evaluated in an old environment or stale policy export.
* **Synthetic success:** a test succeeds even though the real identity or network path differs.
* **Metric substitution:** alert count replaces the existence of a useful detection.
* **Scan reliance:** a clean SAST or DAST report is treated as proof of overall security.
* **Process failure:** a control exists but the owner, escalation or response is not operational.
* **Evidence loss:** logs do not survive an incident or cannot establish sequence and actor.
* **Recovery gap:** backups exist but restore, validation and credential access are not tested.

## Risk acceptance

Accepting risk requires more than a checkbox. It should define:

* the exact exposure and impact;
* why treatment is not feasible or not yet complete;
* compensating controls;
* monitoring and trigger conditions;
* owner and approval authority;
* expiry and periodic reapproval;
* what can escalate it to the incident or governance process.

Temporary acceptance should automatically expire. An accepted risk record is evidence of a
decision, not a mechanism to discard the risk.

## Assurance by lifecycle stage

| Stage | Example evidence |
|---|---|
| Design | Threat model, trust boundaries and security requirements |
| Build | Source review, dependency scan, SBOM and signed artifact |
| Deploy | Policy validation, approved change and configuration export |
| Operate | Health, audit, patch, alert and access-review evidence |
| Incident | Timeline, scope, containment and lessons |
| Recovery | Restore test, credential rotation and independent validation |
| Retire | Revoke access, delete or retain data and update inventory |

The goal is traceability: an approved requirement should connect to a control, an implemented
configuration, a test or operational record and an accountable owner.
