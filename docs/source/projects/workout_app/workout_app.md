# Workout App

Workout App is an active mobile engineering project for strength, running and cycling training.
It combines flexible workout planning, local workout execution, training history, performance
analysis and explainable future recommendations.

- **Project status:** Active development
- **First public release:** Not yet qualified
- **Primary implementation:** React Native, Expo and TypeScript
- **Persistence direction:** Local-first SQLite and device storage
- **Engineering focus:** Domain correctness, recoverability, maintainability and controlled AI-assisted implementation

The public project pages describe the intended experience and the engineering decisions that
support it. They do not claim that every workflow or platform has passed release qualification.

## Scope and evidence model

The project separates four kinds of statement:

| Statement | Meaning |
|---|---|
| Product intent | A user outcome or behavior the project aims to provide |
| Design direction | An architectural or product rationale that is not yet complete evidence |
| Repository implementation | Source and tests that exist at the inspected revision |
| Release qualification | An exact native candidate was exercised for the claimed scope |

A repository implementation is useful evidence of code presence but does not establish an
installed app on Android or iOS, recovery behavior with real storage or a completed release.
Any public progress update should identify the revision and verification boundary.

## Development alternatives

The local-first direction is not the only valid mobile architecture:

* local SQLite only: strongest offline behavior and lower initial infrastructure complexity,
  but export, multi-device synchronization and account recovery require separate design;
* local database with remote backup: improves off-device recovery, but introduces identity,
  synchronization and privacy responsibilities;
* account-backed synchronization: improves continuity across devices, but requires conflict
  resolution and an authoritative record model;
* native-platform storage without an application database: can be suitable for preferences,
  but training history and transactions need a durable domain representation.

The current direction favors SQLite because it provides bounded, inspectable local state and
transactions without making account infrastructure a prerequisite.

## Critical failure modes

The most consequential failures are not presentation defects. They include duplicate
finalization, lost interrupted writes, misleading history after correction, restoring
incompatible data, stale derived statistics and export data that cannot be safely interpreted.

High-risk operations should be designed for interruption and retry. The UI must distinguish
`not saved`, `save uncertain`, `saved`, `finalized` and `finalization failed` when the underlying
platform cannot prove otherwise.

## Verification priorities

The next release evidence should cover:

* real SQLite migration and restart behavior;
* interrupted and repeated finalization;
* backup validation and failed restore preservation;
* correction of historical and derived records;
* strength, running and cycling journeys on supported devices;
* export portability and privacy handling;
* native installation, updates and low-resource behavior;
* accessibility and destructive-action confirmation.

These cases should fail loudly rather than presenting an uncertain operation as successful.

## Project decision framework

Every future capability should be evaluated with a written decision:

* Which user problem does it solve?
* Is local-only behavior sufficient or does it introduce synchronization?
* Which domain fact becomes authoritative?
* Can existing history remain interpretable when the feature changes?
* What happens when storage or device service is unavailable?
* What data leaves the device, and with what consent or purpose?
* Is the result medically or physiologically evidence-based enough to explain its limits?
* Which test proves the behavior on an exact supported device?

This framework avoids a common trap: implementing a user interface before the domain and
storage invariants are stable. A polished workflow can still lose data, alter history or show
incorrect progression if its underlying meaning is incomplete.

## Feature prioritization

Prefer the next feature when it:

* reduces data loss or ambiguous persistence;
* establishes a stable domain fact;
* improves restart or recovery behavior;
* makes evidence and limitation language explicit;
* reduces a duplicated implementation;
* can be tested independently of unrelated native features.

Defer or label as future work when it:

* requires synchronization before local behavior is stable;
* depends on physiological efficacy evidence that is not established;
* introduces a permanent account or remote authority;
* cannot explain historical corrections or data ownership;
* would create a large native integration without an acceptance environment.

```{toctree}
:maxdepth: 10
:caption: Table of Contents

index/index
architecture/architecture
engineering/engineering
product/product
engineering/training-intelligence
engineering/quality-and-limitations
engineering/lessons-and-direction
verification/verification
```
