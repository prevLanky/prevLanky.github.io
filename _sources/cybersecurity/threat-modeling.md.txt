# Threat modelling

Threat modelling is a structured way to identify how a system could be abused and how that
abuse could affect a protected goal. It is not a vulnerability-scanning exercise, a compliance
checklist or a promise that every risk is known.

The useful unit of threat modelling is a reasoned attack path:

**attacker position -> entry point -> prerequisite -> trust-boundary crossing -> effect**

This makes an output actionable. A finding that "authentication is important" is not a threat
model. A finding that "a compromised CI identity can promote an unsigned artifact without human
review because deployment tokens are repository-scoped" identifies an entry point, prerequisite,
boundary and possible effect.

## Start with the asset

Before modelling threats, identify:

* the protected asset;
* the actor or organization that owns it;
* the user or user group that depends on it;
* unacceptable outcomes;
* required availability, integrity and confidentiality;
* legal, privacy or regulatory constraints;
* the blast radius if the asset is lost or misused.

An attacker may not attack the most valuable asset directly. They may compromise an upstream
identity, build system, administrator workstation or monitoring service that has trusted access
to it.

## Model scope and depth

| Scope | Typical questions | Appropriate depth |
|---|---|---|
| Business context | Which objectives and protected assets are in scope? | Actors, outcomes and risk appetite |
| System | Which services process or store the asset? | Data flows, trust boundaries and dependencies |
| Subsystem | How can a component be abused or fail? | Interfaces, authorization, state and recovery |
| Component | Which code and configuration paths are dangerous? | Inputs, permission checks and concrete weaknesses |
| Change or feature | What new attack surface is introduced? | Delta from an approved baseline |

A complete system model should not contain every network object or library call. Include details
that change trust, authority or failure. Exclude implementation details that cannot affect a
realized threat unless they are required by an acceptance test.

## Build a data-flow model

The model should show, for an important workflow:

* external entities and identities;
* processes or services;
* data stores and queues;
* network and management zones;
* trust-boundary crossings;
* authentication and authorization points;
* secrets, certificates and signing paths;
* dependencies and fallback behavior;
* logging and evidence sources.

```{graphviz}
:caption: Threat model for a protected workload
:align: center

digraph threat_model {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    client [label="User or external service\nUntrusted identity", fillcolor="#FCE4EC"]
    ingress [label="Ingress and WAF\nNetwork trust boundary", fillcolor="#FAD7A0"]
    identity [label="Identity provider\nAuthentication and claims", fillcolor="#D7BDE2"]
    app [label="Application\nLocal authorization and validation", fillcolor="#CCE5FF"]
    data [label="Protected data\nClassification and retention", fillcolor="#D9F2D9"]
    admin [label="Administrative plane\nPrivileged change", fillcolor="#F9E79F"]
    log [label="Security and audit evidence", fillcolor="#F2F2F2"]

    client -> ingress [label="request"]
    ingress -> identity [label="authenticate"]
    identity -> app [label="token or claims"]
    app -> data [label="authorized operation"]
    admin -> app [label="configuration change"]
    app -> log
    data -> log
    identity -> log
    admin -> log
}
```

## STRIDE as a prompting method

STRIDE is useful for ensuring that a model does not concentrate only on application exploits:

| Category | Question | Typical example |
|---|---|---|
| Spoofing | Can an attacker impersonate an identity or component? | Stolen workload token or unverified service |
| Tampering | Can data or configuration be changed without authorization? | Unsigned artifact or mutable deployment state |
| Repudiation | Can an action lack attributable evidence? | Missing audit log or shared privileged account |
| Information disclosure | Can sensitive data escape the intended boundary? | Leaked diagnostic log or public object |
| Denial of service | Can availability be exhausted or dependencies disrupted? | Expensive request, quota abuse or overloaded queue |
| Elevation of privilege | Can an identity gain authority it was not granted? | Role confusion or missing server-side authorization |

STRIDE categories are prompts, not risk scores. A spoofing condition that requires a privileged
host compromise may be less relevant than a low-complexity authorization flaw reachable from the
internet.

## Other useful perspectives

* **Attacker goals:** theft, disruption, persistence, impersonation or stealth.
* **Entry classes:** internet, supply chain, employee, administrator, partner and insider.
* **Attack surfaces:** network listeners, APIs, file parsers, CI/CD, secrets and management tools.
* **Abuse cases:** valid operations used in malicious sequence or at abusive volume.
* **Failure cases:** dependency outage, partial write, stale policy or corrupted evidence.
* **Assumption breaks:** "the network is private," "tokens are short-lived," or "the operator is trusted."

## Prioritize the results

Risk should combine likelihood and consequence while preserving uncertainty:

```text
expected impact
x exposure and exploitability
x confidence in the assessment
- control effectiveness
- recovery and detection capability
= residual uncertainty and risk
```

A score is useful only if the team can explain the assumptions behind it. Where evidence is weak,
the result should be documented as uncertain rather than pretending precision.

## Convert threats into requirements

Every material threat should lead to at least one of:

* prevention;
* detection;
* recovery;
* explicit risk acceptance;
* additional evidence to reduce uncertainty.

Good control statements are testable:

* "Production deployment requires an approved identity and signed artifact."
* "A client cannot choose or increase its own administrative role."
* "A restore test must return the last accepted configuration and data within the approved window."
* "Failed authentication attempts are retained for 30 days and rate limits are alarmed."

Vague statements such as "use MFA" or "encrypt everything" do not identify scope, exceptions or
acceptance evidence.

## Common pitfalls

* Starting with a product list instead of a protected objective.
* Drawing every component but omitting identities and management paths.
* Treating a firewall as authorization and an internal address as trust.
* Giving all participants a complete model while hiding the assumptions that matter.
* Recording only preventable findings and ignoring recovery and detection.
* Treating remediation as complete when a ticket was created.
* Never returning to the model after architecture or incident review.

## Threat-model cadence

Create or update a threat model:

* during architecture review;
* before a new trust relationship or internet-exposed function;
* after a major identity or network redesign;
* after a significant incident or near miss;
* when a control is permanently removed or weakened;
* during an approved change that alters data access or retention.

The final artifact should include owners and revalidation dates. Threat models lose value if they
remain explanatory documents that are not connected to implementation and acceptance.
