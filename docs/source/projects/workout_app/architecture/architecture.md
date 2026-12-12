# Application architecture

Workout App uses React Native, Expo and TypeScript for cross-platform mobile implementation.
SQLite provides the local persistence direction. Supporting tools include Jest, React Native
Testing Library, Node.js, Python and native-device validation tooling.

## Technology roles

| Area | Technology direction |
|---|---|
| Mobile UI | React Native and React |
| Development framework | Expo |
| Implementation language | TypeScript |
| Target platforms | Android and iOS |
| Local persistence | SQLite through Expo SQLite with storage abstractions |
| Reference content | Structured exercise, workout and plan definitions |
| Testing | Node.js, Jest, Jest Expo and React Native Testing Library |
| Native verification | Android emulator and supported native-device tooling |

Dependency presence does not by itself prove a completed security, privacy or release claim.

## Modular ownership

The application separates responsibilities between:

* mobile presentation and navigation;
* application workflow coordination;
* training-domain systems;
* reference content;
* local persistence and recovery;
* platform and device integration;
* configuration, identity and logging concerns.

```{graphviz}
:caption: Workout App conceptual system ownership
:align: center

digraph application_architecture {
    rankdir=TB
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    presentation [label="Mobile presentation\nNavigation and interaction", fillcolor="#E8F4FD"]
    application [label="Application coordination\nMeaningful user workflows", fillcolor="#CCE5FF"]
    domain [label="Training-domain systems\nPlanning, execution, history,\nstatistics and progression", fillcolor="#D9F2D9"]
    content [label="Structured reference content\nExercises, workouts and plans", fillcolor="#FAD7A0"]
    persistence [label="Local persistence and recovery\nSQLite, export and restore", fillcolor="#FCE4EC"]
    platform [label="Device and platform integration\nFile, secure storage and services", fillcolor="#F2F2F2"]

    presentation -> application
    application -> domain
    content -> domain
    domain -> persistence
    persistence -> platform
    application -> platform
}
```

The diagram describes conceptual ownership, not exact imports or an internal microservice
architecture. The target is one modular mobile application, not distributed first-release services.

## Training domain boundaries

The architecture separates:

* reusable exercise and workout definitions;
* training programmes and phases;
* planned session targets;
* active workout execution;
* retrospective activity recording;
* completed historical results;
* derived statistics;
* performance evaluation;
* progression and optional adaptation.

This separation allows exercise substitution and user deviation without pretending that the
original plan changed. It also prevents a later correction or programme edit from silently
rewriting historical facts.

## Persistence and recovery

Local writes must preserve coherent data when execution is interrupted or retried. A finalization
operation should not produce duplicate completed workouts because the user retries after uncertainty.
A failed restore must not destroy the currently usable data set.

The public design distinguishes:

* application backup and restore;
* portable human-readable export;
* platform data protection;
* user-controlled storage security.

A portable backup may be readable and may require separate protection by the user. It should not
be described as application-encrypted unless the implementation and privacy behavior support that claim.

## Provider and consumer contracts

A provider owns a coherent capability or lifecycle meaning; a consumer uses a defined result or
operation. Contracts should specify:

* valid inputs;
* observable outcomes;
* lifecycle assumptions;
* failure and retry behavior;
* persistence meaning;
* data and authorization boundaries.

New functionality should reuse an existing authoritative responsibility before creating a
second implementation.

### Contract testing

Contract tests should verify observable behavior at an ownership boundary, not merely object
construction. A provider can be valid when called in isolation but unsafe in composition if:

* retry semantics are not idempotent;
* partial writes are visible;
* stale objects survive replacement;
* a consumer assumes that a nullable field is always present;
* timestamps are interpreted in the wrong local timezone;
* units are converted inconsistently.

The most valuable contract examples are adversarial: invalid input, empty history, interrupted
save, duplicate retry, unavailable platform storage and a correction of older data.

## State machines and temporal modelling

Training state is temporal. A workout definition may exist before execution, a plan may be
selected and changed, a session may be interrupted, and a completed result may be corrected.
The architecture records valid transitions rather than scattering loosely related flags through
screens and data models.

A state machine framework is not mandatory. The required outcome is explicit states, allowed
operations and conditions for state changes. Saving a reusable definition is not starting a
session; recording a set is not finalizing a session; finishing a session is not modifying the
original definition.

A state machine is not mandatory, but implicit booleans are often less safe than explicit states.
Flags such as `started`, `complete`, `saved` and `synced` can permit combinations that the
domain never intended. The implementation should define whether a state is local, persisted,
derived or provider-owned before adding transitions.

### Pros and pitfalls

* explicit states make valid operations easier to review;
* a transition table or guarded state function can centralize invariants;
* event identifiers can make retry behavior explicit;
* derived state must be recalculated or invalidated predictably;
* an overgeneral state framework can obscure domain meaning;
* persisting every intermediate UI state can increase migration burden.

## Units and domain language

TypeScript shapes and units should distinguish:

* distance and duration;
* pace and speed;
* resistance load and repetition count;
* power and heart-rate measures;
* local calendar dates and persisted timestamps.

TypeScript cannot prove every domain invariant. Persisted data, user input and platform data
still require runtime validation. Shared formatting rules belong in shared infrastructure, while
activity-specific meaning remains with the relevant domain owner.

Time zones are important to weekly or monthly statistics. A persisted instant may belong to
a different local day or week depending on the user's context.

## Reference content and user-owned data

Exercises, workouts and plans can include maintained reference content and user-created
content. The project distinguishes:

* reference catalogue identity;
* user-created or modified definitions;
* planned occurrences;
* completed actual records;
* derived statistics.

Reference content is an engineering input that requires identity, valid relationships and
compatible semantics. Validating a file format does not prove that all training references or
recommendations are appropriate.

When reference content changes, previous saved and completed training must remain
interpretable. The application should not silently reinterpret old training through a new
catalogue or measurement model.
