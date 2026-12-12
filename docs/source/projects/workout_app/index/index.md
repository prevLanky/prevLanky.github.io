# Project overview

Workout App is intended to combine the convenience of a workout log with more structured
planning, training execution and long-term analysis. It supports users who follow a programme
and users who train independently, while preserving the distinction between intended training,
actual performance and future recommendations.

## Supported activities

| Activity | Public scope |
|---|---|
| Gym and strength | Exercise discovery, reusable workouts, plans, active workout logging and history |
| Running | Programme and workout authoring/generation plus retrospective session recording |
| Cycling | Programme and workout authoring/generation plus retrospective session recording |

Running and cycling execution is intended to be recorded retrospectively in the initial offline
release. Live GPS collection, sensor streaming and replacement of a dedicated endurance device
are outside the current public scope.

## Intended experience

The application is designed to be simple by default and configurable when needed:

* begin and record a workout without mandatory account setup;
* create and reuse workouts;
* generate and edit structured sessions;
* follow or change training plans;
* record substitutions, skipped work and extra sets;
* preserve completed training as historical evidence;
* export or restore local data;
* review descriptive and activity-specific progress;
* opt into bounded adaptation where supported.

Recommendations assist decisions; they do not replace user authority or retroactively change
historical training.

## Local-first data

The initial product direction is offline and account-independent. Local SQLite persistence,
controlled transactions, validation, restart recovery and user-managed backup/restore are
therefore foundational responsibilities rather than optional features.

```{graphviz}
:caption: Workout App conceptual domain flow
:align: center

digraph workout_flow {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    intent [label="User goals,\npreferences and intent", fillcolor="#E8F4FD"]
    plan [label="Reusable workout\nor training programme", fillcolor="#CCE5FF"]
    targets [label="Planned targets\nand scheduling", fillcolor="#D9F2D9"]
    execute [label="Gym execution or\nretrospective recording", fillcolor="#FAD7A0"]
    history [label="Completed training\nand historical evidence", fillcolor="#FCE4EC"]
    analysis [label="Statistics and\nperformance evaluation", fillcolor="#F2F2F2"]
    progression [label="Explainable progression\nand optional adaptation", fillcolor="#D9F2D9"]

    intent -> plan -> targets -> execute -> history -> analysis
    history -> progression
    progression -> targets
}
```

A reusable definition and a completed session are separate concepts. Editing a workout or plan
must not silently rewrite what was performed previously.

## Current status

The repository contains substantial implementation and test infrastructure, but the complete
product is still active development. It should not be described as a completed commercial
product, as a fully independent security implementation or as an accepted first public release.

## Evidence and status conventions

| Status phrase | Allowed interpretation |
|---|---|
| Planned | The outcome is defined for future work and is not implemented |
| Implemented | Source exists and a relevant test or integration path has been exercised |
| Locally verified | A local run demonstrated behavior for the stated source and environment |
| Native-verified | An installable candidate demonstrated behavior on the stated device |
| Release-qualified | The exact candidate passed the complete scope declared for that release |

No page should infer native or release qualification from a passing unit test. Conversely,
a feature in source should not be treated as nonexistent merely because the public release
has not qualified it.

## Workflow alternatives and tradeoffs

The same overall experience could be implemented with remote services, local data, or a
hybrid. The public direction prioritizes offline availability:

* **Account-free local first:** low barrier to entry and no mandatory network dependency;
  requires explicit portable backup and recovery guidance;
* **Optional cloud account:** enables backup or future synchronization; introduces identity,
  consent, conflict and retention obligations;
* **Live endurance telemetry:** may provide richer GPS and sensor data; is outside the initial
  offline scope and should not be represented as implemented;
* **AI-generated plans only:** is fast to author but weak as a source of stable domain
  invariants; the public design prefers structured rules and bounded assistance.

## Failure behavior

The visible app should preserve an understandable state when:

* storage is unavailable or full;
* a write is interrupted;
* a user exits during active recording;
* a restore is malformed or incompatible;
* a reference exercise or plan is missing;
* an old record uses an obsolete unit or catalogue identity;
* derived values cannot be recalculated.

The normal UI should not conceal uncertain persistence. A retry should be idempotent and a
restoration should remain reversible until validation and activation succeed.

## Verification plan

Evidence for the public overview should include:

* domain tests for planning, execution and history boundaries;
* real SQLite persistence and migration tests;
* mounted UI tests for the main journeys;
* native-device tests for suspension, restart and storage behavior;
* backup, restore and export round-trips;
* data and privacy review for local and portable data.
