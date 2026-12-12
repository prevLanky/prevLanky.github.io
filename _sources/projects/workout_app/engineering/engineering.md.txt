# Engineering approach

Workout App is developed through architecture-driven, dependency-aware implementation. The
process establishes product behaviour and system ownership before delegating bounded changes.

## Development lifecycle

```{graphviz}
:caption: Architecture-driven engineering lifecycle
:align: center

digraph engineering_lifecycle {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    intent [label="Product intent\nand requirements", fillcolor="#E8F4FD"]
    design [label="Architecture and\nsystem responsibility", fillcolor="#CCE5FF"]
    contracts [label="Provider/consumer\ncontracts", fillcolor="#D9F2D9"]
    plan [label="Dependency-aware\nimplementation plan", fillcolor="#FAD7A0"]
    implement [label="Bounded implementation\nand tests", fillcolor="#FCE4EC"]
    review [label="Independent verification\nand risk review", fillcolor="#F2F2F2"]
    qualify [label="Integrated and\nnative verification", fillcolor="#D9F2D9"]

    intent -> design -> contracts -> plan -> implement -> review -> qualify
    review -> implement [label="correction"]
    qualify -> plan [label="new eligible work"]
}
```

The phases are repeatable rather than a one-time document process. Implementation evidence can
discover missing requirements or invalid assumptions, which may return the work to design.

## Authority and execution state

Three kinds of information remain separate:

* approved target design;
* actual repository implementation;
* current execution and outstanding work.

An implementation gap does not silently weaken a requirement. A design document is not proof
of implementation. A completed task is not proof that a complete user journey or native release
has passed qualification.

## AI-assisted implementation

Coding agents support investigation, implementation and review inside bounded repository scope.
The human maintainer owns product direction, material decisions and release acceptance.

Representative responsibilities include:

| Role | Responsibility |
|---|---|
| Maintainer | Product authority, constraints and acceptance |
| Lead/coordinator | Dependency analysis, sequencing and remediation |
| Implementer | Authorized source and test changes |
| Verification reviewer | Whether evidence supports the requested behavior |
| Architecture/security reviewer | Material boundary, privacy and integrity concerns |
| Defect auditor | Independent findings that require triage and verification |

Independent agent review is a separate perspective, not independent human certification or
a guarantee that defects are absent.

```{graphviz}
:caption: Controlled implementation and review flow
:align: center

digraph ai_flow {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    authority [label="Human product authority", fillcolor="#E8F4FD"]
    lead [label="Lead/coordinator", fillcolor="#CCE5FF"]
    mapper [label="Specialist mapping\nwhere needed", fillcolor="#D9F2D9"]
    implement [label="Bounded implementation\nand tests", fillcolor="#FAD7A0"]
    verify [label="Verification and\narchitectural review", fillcolor="#FCE4EC"]
    accept [label="Acceptance decision\nand checkpoint", fillcolor="#F2F2F2"]

    authority -> lead
    lead -> mapper
    mapper -> lead
    lead -> implement -> verify -> accept
    accept -> implement [label="finding or failed evidence"]
}
```

## Context and change control

Agents receive the approved behavior, relevant system ownership, source and tests needed for
the admitted task. Full-repository context is avoided unless an actual dependency makes it useful.
Shared contracts and persistent state receive coordinated source ownership because conflicting
agent edits can otherwise create incompatible implementations.

## Engineering quality

The implementation preference is reuse-first:

1. reuse an appropriate existing mechanism;
2. extend it only when it is the real owner;
3. consolidate genuine shared semantics;
4. create a new abstraction only when the responsibility cannot be expressed safely otherwise.

The priority is correctness and maintainability before token efficiency and implementation speed.

## Change impact and delivery

Implementation analysis should follow actual dependencies and consumer meaning. A change to
history interpretation can affect statistics, recommendation evidence, export and recovery.
The immediate caller may compile while a downstream consumer interprets the changed state
incorrectly.

Delivery should progress coherent user journeys where possible. A sequence of individually
working operations is not necessarily a usable feature. Integration evidence should be added
as soon as participating components are executable.

## Independent review questions

A verification review should ask whether:

* the changed source implements the approved observable behavior;
* invalid and interrupted cases are covered;
* the rule is implemented at the correct owner;
* tests reach the actual integration boundary;
* evidence corresponds to the current source;
* repeated operations and recovery protect user data;
* related consumers remain consistent;
* the change avoids unnecessary abstractions.

The reviewer should challenge the implementer's conclusion and request specific correction
where evidence is insufficient.

## Defect correction and efficiency

Defects are engineering problems with concrete consequences, not administrative records.
Accepted findings should be checked against current source and authorized behaviour, corrected
at the appropriate owner and covered by regression evidence.

Efficiency is judged by useful outcomes: fewer avoidable changes, less duplicate logic, fewer
repeated investigations and clearer integration. It must not remove a necessary test or review.

## Change classification

Before implementation, classify each change because it determines review depth:

| Change | Required review |
|---|---|
| Presentation only | Interaction and accessibility, with stable contract assumptions |
| Domain rule | Independent examples and downstream consumer analysis |
| Persistence shape | Migration, recovery, retry and compatibility evidence |
| Native integration | Platform behavior on the stated target |
| Security or privacy | Trust boundary, secret, data and authorization review |
| Shared reference content | Identity, compatibility and old-record interpretation |
| Release or delivery | Exact artifact, environment and acceptance scope |

The class can change during implementation. A simple UI edit can reveal a persistence or
domain defect that requires a larger rollback or review.

## Stop conditions

Implementation should stop for human decision or escalation when:

* accepted behavior conflicts with an existing domain invariant;
* a change would discard or reinterpret historical user data;
* test evidence requires an unapproved model or network assumption;
* native behavior differs across target platforms;
* a dependency or provider has unclear support or licensing;
* security or privacy scope has not been defined;
* the exact source or candidate cannot be identified.

Stopping is preferable to converting uncertainty into a confident status claim.
