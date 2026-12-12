Security Engineering
==================

Security engineering turns security goals into systems that remain reliable under misuse,
failure and change. It combines architecture, implementation, operations and assurance rather
than treating security controls as isolated checklist items.

## Core engineering model

| Concern | Engineering question | Typical evidence |
|---|---|---|
| Asset and objective | What is protected and why? | Asset inventory, impact classification, owner |
| Identity | Who or what can act? | Authentication records, role assignments, managed identities |
| Trust boundaries | Where can control or behavior change? | Architecture diagrams, network zones, service contracts |
| Data | What is collected, processed and retained? | Data-flow diagram, classification, retention policy |
| Threats | How could the system be attacked or abused? | Threat model, abuse cases, attack paths |
| Controls | Which mechanisms prevent or detect abuse? | Configuration, policy, tests, deployment evidence |
| Resilience | What continues or fails safely during an incident? | Recovery tests, dependency analysis, fallback behavior |
| Assurance | Does the implementation satisfy the requirement? | Test results, scans, logs, review and sign-off |

## Secure lifecycle

A secure implementation should have explicit stages that preserve accountability:

1. **Frame the problem:** define users, assets, trust boundaries and unacceptable outcomes.
2. **Model threats:** use STRIDE or another structured method to find abuse paths.
3. **Define requirements:** express controls as testable invariants and ownership assignments.
4. **Design:** minimize privileges and dependencies while keeping recovery and observability viable.
5. **Implement:** use secure defaults, reviewed dependencies, typed contracts and least privilege.
6. **Verify:** combine automated tests, negative tests, SAST, DAST, dependency and configuration checks.
7. **Operate:** monitor behavior, review access, patch, investigate alerts and exercise recovery.
8. **Learn:** feed incidents and audit findings back into architecture and engineering requirements.

## Design principles

* Prefer deny-by-default network and authorization boundaries.
* Separate identity, authentication, authorization and resource policy.
* Use short-lived credentials and managed identities instead of embedded secrets.
* Make trust explicit; source IP, network location or a container name alone is not authorization.
* Minimize data collection and isolate secrets, backups and audit evidence.
* Design for partial failure, retry safety and rapid recovery.
* Keep security controls independently testable and observable.
* Record exceptions with an owner, expiry and compensating controls.

## From goals to testable requirements

A security requirement should describe an invariant, not a preferred implementation:

| Weak statement | Testable engineering requirement |
|---|---|
| “The API is secure.” | All mutating API operations require an authenticated principal and authorization scoped to the target resource. |
| “Secrets are protected.” | Production credentials are not present in source, build logs or images and are rotated when an identity is revoked. |
| “Files are scanned.” | Every accepted object receives an isolated scan before the clean state is published, and scan failure is fail-closed. |
| “Logging is enabled.” | Security-sensitive actions include a correlation identifier, actor, action, target and outcome, and rejected events are reviewed. |

Where possible, express acceptance criteria as three parts: **precondition**, **action** and **observable
result**. A good test should survive a change in framework or implementation and prove the security
property rather than only confirming that a line of code ran.

## Threat-modeling decisions

The threat model should precede control selection. Record the following decisions for each trust
boundary:

* **Assets and actors:** what is valuable, and which users, services or external parties can interact
  with it?
* **Entry points:** APIs, files, identities, management paths, supply-chain inputs and update channels.
* **Trust transitions:** when data or identity crosses a network, tenancy or privilege boundary.
* **Abuse paths:** how an attacker could reach, alter or deny a protected capability.
* **Existing assumptions:** identity-provider availability, host integrity, network controls or
  administrative discipline.
* **Failure consequences:** whether the system fails open, fails closed, degrades, quarantines or
  requires manual recovery.
* **Residual risk:** which risk remains and who explicitly owns acceptance.

STRIDE is useful for systematically considering spoofing, tampering, repudiation, information
disclosure, denial of service and elevation of privilege. Attack trees, abuse cases and data-flow
diagrams can complement STRIDE where a diagram alone would hide sequencing or compensating controls.
The result is an engineering backlog, not a one-time workshop document.

## Control alternatives and tradeoffs

One threat can often be addressed in several places. Prefer the mechanism that reduces the broadest
class of misuse and is easiest to operate, but avoid assuming that one control is sufficient.

| Need | Common alternatives | Tradeoffs |
|---|---|---|
| Identity | Local account, enterprise directory, workload identity, hardware-backed key | Local accounts are simple but create lifecycle and recovery work; federated identities depend on another service |
| Authorization | RBAC, ABAC, ACL, policy engine | RBAC is operationally simple; attribute and policy engines are more expressive but harder to test and debug |
| Secret distribution | Environment variable, host secret, managed identity, short-lived broker token | Environment variables may leak into logs or process inspection; managed identities require platform and identity integration |
| Network isolation | Router ACL, private endpoint, service mesh, application allowlist | Strong isolation can complicate diagnostics and recovery; application allowlists remain useful inside a trusted network |
| Supply-chain trust | Hash, signed artifact, attested provenance, reproducible build | Signatures prove publisher or build identity; provenance and reproduction prove different properties and neither proves runtime behavior |
| File handling | Rename and store, format validation, sanitizer, sandbox scan | Validation rejects malformed inputs; sanitization changes content; scanning detects known bad material but cannot establish safety |
| Recovery | Rebuild, restore, failover, manual reconciliation | Rebuild is strong if inputs are trusted; restores may be stale; failover may replicate corruption |

Documenting alternatives makes it clear why a chosen control is preferable for the environment.
It also exposes replacement criteria, such as a vendor change or cryptographic deprecation, before
an incident forces an emergency migration.

## Evidence hierarchy

Distinguish design claims from evidence:

* **Design evidence:** architecture diagrams, requirements, threat models and policy specifications.
* **Implementation evidence:** reviewed code, configuration manifests, deployed identities and lock
  files.
* **Verification evidence:** automated test results, negative tests, scan reports, signed artifacts
  and review records.
* **Operational evidence:** audit logs, alerts, access reviews, patch records, restore tests and
  incident timelines.

No diagram proves that a control exists. No passing unit test proves that a production
configuration is correct. Evidence should identify the environment, commit or artifact, control
under test, expected result and exception owner.

```{graphviz}
:caption: Security engineering feedback loop
:align: center

digraph assurance {
  rankdir=LR
  node [shape=box style="rounded,filled" fontname="Helvetica"]
  edge [fontname="Helvetica"]

  asset [label="Assets and\nunacceptable outcomes", fillcolor="#CCE5FF"]
  model [label="Threat model\nand trust boundaries", fillcolor="#D7BDE2"]
  require [label="Testable\nrequirements", fillcolor="#F9E79F"]
  build [label="Architecture,\nimplementation and operations", fillcolor="#D9F2D9"]
  verify [label="Test and\ncontinuous evidence", fillcolor="#FAD7A0"]
  learn [label="Incidents, findings\nand policy change", fillcolor="#FCE4EC"]

  asset -> model -> require -> build -> verify
  verify -> learn
  learn -> asset [label="update"]
}
```

## Failure and recovery pattern

For every important control, define:

1. **Normal behavior:** the allowed path and expected evidence.
2. **Rejected behavior:** invalid identity, malformed input or unsafe state.
3. **Partial degradation:** which dependencies are unavailable and what becomes read-only or blocked.
4. **Fail-safe choice:** whether integrity is preserved by fail-open, fail-closed or manual approval.
5. **Detection:** the metric, audit event or reconciliation check that exposes the failure.
6. **Recovery:** rollback, rebuild, restore or identity reissue.
7. **Re-entry test:** what evidence is required before production traffic resumes.

Recovery should be rehearsed in the same way as ordinary deployment. A backup that is never
restored, a credential that cannot be reissued or a quorum that cannot operate with one zone
unavailable is an unverified design assumption.

## Authoritative reference points

Useful starting points include:

* [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
* [OWASP Software Assurance Maturity Model](https://owasp.org/www-project-samm/)
* [NIST Risk Management Framework](https://csrc.nist.gov/projects/risk-management)
* [NIST Zero Trust Architecture, SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)
* [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
* [CISA/industry Software Bill of Materials guidance](https://www.cisa.gov/sbom)

## Coverage in this section

The [systems pages](systems/systems) provide worked examples of secure application, platform,
identity and infrastructure design. Treat diagrams as communication tools, not proof that all
controls are implemented. Public descriptions should distinguish approved design, actual
configuration and operational evidence.
```{toctree}
:maxdepth: 10
:caption: Table of Contents

systems/systems
```