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
