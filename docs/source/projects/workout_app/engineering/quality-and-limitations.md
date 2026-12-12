# Quality, limitations and release caveats

Verification is layered because different kinds of evidence establish different properties.
No single test category proves the complete mobile product.

## Verification boundaries

| Boundary | Appropriate evidence |
|---|---|
| Pure domain logic | Unit, property and invariant tests |
| Public contracts | Defined success and failure behavior |
| Architecture | Dependency direction and prohibited coupling |
| Persistence | Real transaction, restart and recovery behavior |
| UI interaction | Mounted component and user-flow tests |
| Native platform | Installable build, device storage and offline journeys |
| Security and privacy | Scoped review, applicable secret and dependency checks |
| Release candidate | Complete claimed scope against the exact artifact |

## Independent expected behavior

Tests should derive important expected behavior independently from the production function under
test. A test that reuses the implementation to calculate an expected value may validate the
current assumption while hiding the original defect.

Generated tests should add meaningful variation, boundary cases and independent contract-derived
examples rather than creating large numbers of nearly identical cases.

## Recovery and negative cases

High-consequence operations need interruption and failure evidence:

* invalid or partially persisted input;
* interrupted finalization;
* repeated requests after uncertain completion;
* stale context;
* unavailable storage;
* process restart;
* failed restore;
* correction of derived state.

```{graphviz}
:caption: Verification scope and release evidence
:align: center

digraph quality_boundaries {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    unit [label="Domain and\ncontract tests", fillcolor="#E8F4FD"]
    integration [label="Architecture and\npersistence integration", fillcolor="#CCE5FF"]
    ui [label="Rendered UI and\ncross-system journey", fillcolor="#D9F2D9"]
    native [label="Native build,\ndevice and recovery", fillcolor="#FAD7A0"]
    release [label="Exact-candidate\nrelease qualification", fillcolor="#FCE4EC"]

    unit -> integration -> ui -> native -> release
}
```

A passing unit test does not establish native persistence. An Expo export does not establish an
installed release. A previous passing result does not establish correctness for a changed source
revision.

## CI and hosted validation

Local validation tooling and a CI design are useful but do not prove that a hosted workflow is
currently enabled and passing. Public status statements should distinguish:

* local script execution;
* source validation;
* Jest or component test execution;
* native build exports;
* active hosted CI;
* native-device acceptance.

## Privacy and security limitations

Local-first operation can improve availability and reduce mandatory data transfer, but it does
not automatically provide confidentiality or tamper resistance.

The public project should not claim:

* encryption without implemented and qualified controls;
* independent security certification;
* complete threat mitigation;
* protection of data once it has been exported by the user;
* compliance or medical-device status.

Portable readable backup data requires user-controlled storage and handling.

## AI engineering limitations

AI-assisted implementation can increase investigation and implementation capacity, but agents
can share incorrect assumptions or miss edge cases. A separate reviewer is a procedural safeguard,
not infallible assurance.

The public engineering approach emphasizes:

* maintained product authority;
* bounded implementation scope;
* current-source inspection;
* independent finding review;
* correction and re-verification;
* explicit remaining risks.

## Current qualification boundaries

The project currently has substantial implementation and verification infrastructure, but not
all first-release obligations have been established. Public descriptions should remain explicit
about:

* active development status;
* repository snapshot;
* missing native-device evidence;
* incomplete local recovery and backup verification;
* outstanding integration obligations;
* the distinction between simulation and physiological evidence.

## User experience and maintainability

The public product direction combines simple default workflows with advanced controls only
when they are relevant. A common model should support ordinary and experienced users without
forcing disconnected implementations.

Shared presentation responsibilities include:

* navigation and action states;
* numeric information and formatting;
* errors and unavailable results;
* destructive-action confirmation;
* accessibility;
* low-distraction mobile interaction.

Maintainability is also a product requirement because training records may outlive individual
application versions. Reference content, domain rules, storage representations and presentation
can evolve, but existing meanings and relevant recovery obligations must be preserved.

Avoid cleanup that abandons meaningful user data or correctness guarantees in order to remove
an old internal path. Once supported releases exist, compatibility decisions should be based on
actual released behavior rather than retaining speculative compatibility without qualification.
