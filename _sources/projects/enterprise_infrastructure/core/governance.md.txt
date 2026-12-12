# Governance, risk and operational qualification

Governance is a cross-cutting responsibility rather than a separate runtime authority that
controlls every technical operation. The Enterprise sets objectives and risk appetite. Governance
and risk roles define control objectives, exceptions and assurance. Central Platform owners
operate common controls. Area and product owners implement and operate their scoped
responsibilities.

In a one-person laboratory these responsibilities may be exercised by the same person, but they
should remain explicitly distinguishable in the evidence.

## Decision rights

| Decision or activity | Accountable role | Evidence |
|---|---|---|
| Business priorities and risk appetite | Enterprise leadership | Objectives and classification decisions |
| Common control objectives | Delegated governance authority | Control catalogue and exception review |
| Shared service operation | Central Platform owner | Service contract, tests and recovery evidence |
| Area capability and product portfolio | Area owner | Requirements and local design decisions |
| Product delivery and operation | Product owner | Threat model, deployment and monitoring evidence |
| Incident coordination | Designated incident authority | Triage, containment and lessons learned |
| Independent assurance | Appropriate reviewer | Test results and residual findings |

## Requirements, risk and controls

The project should maintain a traceable relationship:

```text
Asset or objective
  -> requirement
  -> threat or risk scenario
  -> control objective
  -> implemented control
  -> verification
  -> accountable owner
  -> residual risk
  -> review or improvement
```

Each important requirement needs scope, ownership and measurable acceptance criteria. Each risk
should state the asset, scenario, consequence, uncertainty, existing controls, proposed treatment,
responsible decision owner and residual risk. Risk acceptance requires explicit authority and a
review date; it cannot be inferred from a lack of time or a failed test.

```{graphviz}
:caption: Governance trace from business intent to evidence
:align: center

digraph evidence {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    objective [label="Business objective\nand protected asset", fillcolor="#E8F4FD"]
    requirement [label="Requirement\nand acceptance criteria", fillcolor="#CCE5FF"]
    risk [label="Risk scenario\nand residual uncertainty", fillcolor="#FCE4EC"]
    control [label="Control objective\nand implementation", fillcolor="#D9F2D9"]
    test [label="Functional and\nnegative verification", fillcolor="#FAD7A0"]
    evidence [label="Operational evidence,\nownership and review", fillcolor="#F2F2F2"]

    objective -> requirement -> risk -> control -> test -> evidence
}
```

## Continuous threat thinking

For every major change identify:

* assets and actors;
* entry points and data flows;
* trust boundaries and privileged components;
* credible attack and failure scenarios;
* preventive controls;
* detection signals;
* authorized response actions;
* recovery and restoration behavior.

Representative exercises include unauthorized host enrollment, cross-Area credential requests,
compromised service accounts, malformed firewall policy, untrusted artifact promotion,
expired certificates, destructive automation and loss of central identity.

These exercises should run in authorized isolated environments and record expected behavior,
actual observations, false positives, residual risk and corrective action.

## Lifecycle management

Every capability and product cell should follow a managed lifecycle:

| Stage | Required evidence |
|---|---|
| Requirements and design | Purpose, owner, dependencies, risk and service objectives |
| Build and deploy | Reviewed configuration, approved artifacts and readiness |
| Operate and monitor | Health, capacity, access, logs and support ownership |
| Maintain and patch | Inventory, vulnerability state and controlled change |
| Audit and improve | Control effectiveness, incidents and corrective action |
| Replace and decommission | Migration, continuity, revocation and data retention |

## Documentation levels

The same environment should be explainable at several levels:

* **Business:** what is protected and why;
* **Architecture:** systems, areas, dependencies and trust boundaries;
* **Engineering:** implementation, contracts and test evidence;
* **Security / GRC:** risk, controls, exceptions and assurance;
* **Operations:** monitoring, maintenance, incident handling and recovery.

Architecture decisions should record alternatives, rationale, consequences and revisit triggers.
Update the public architecture when implementation proves or disproves a decision rather than
letting architecture and implementation diverge.

## Risk record

A useful risk record is concise but sufficient for a decision:

| Field | Purpose |
|---|---|
| Asset | What is being protected |
| Scenario | How the asset could be lost or abused |
| Actor and capability | Who or what could create the event |
| Consequence | Technical, operational and organizational impact |
| Existing controls | Implemented and observed safeguards |
| Likelihood and impact | Evidence-based assessment, not a decorative score |
| Treatment | Avoid, reduce, transfer or accept |
| Owner | Named decision and implementation responsibility |
| Residual risk | What remains after treatment |
| Review trigger | Time, change or evidence that requires reassessment |

A high impact with low confidence should not be hidden behind a single color or number.
The basis for the assessment should remain reviewable.

## Exceptions

An exception is a time-bounded authorization to operate outside a declared control objective,
not a permanent waiver to avoid implementation. It should include:

* scope and affected systems;
* reason and alternatives considered;
* compensating controls;
* expected end date or review event;
* owner and approving authority;
* residual risk;
* monitoring and reporting;
* decommission or remediation plan.

Exceptions should expire, and expired exceptions should be reported rather than silently renewed.

## Evidence quality

Governance evidence has to prove implementation and operation:

* source configuration and exact provider versions;
* test result with environment and date;
* positive and negative behavior;
* owner and retention record;
* change history;
* incident or corrective action;
* residual unresolved findings.

A policy document, framework mapping or successful container is evidence of only the scope it
actually demonstrates. It should not be reused to qualify another control or deployment.
