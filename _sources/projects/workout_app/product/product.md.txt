# Product workflows

Workout App is organized around ordinary training journeys rather than independent feature
screens. Each journey crosses planning, execution, persistence, analysis and user-control
responsibilities.

## Starting without a programme

A user should be able to begin training without configuring a complete methodology or
creating an account. The core path is to select exercises, start a workout, record completed
work and finish.

The session becomes completed training history rather than a fictional result attached to a
programme. Retrospective or freestyle training is therefore a valid first-class use case.

```{graphviz}
:caption: From intended training to completed evidence
:align: center

digraph user_flow {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    start [label="User starts\nfrom a plan or independently", fillcolor="#E8F4FD"]
    configure [label="Select or edit\nworkout structure", fillcolor="#CCE5FF"]
    execute [label="Record actual sets,\nloads or endurance results", fillcolor="#D9F2D9"]
    finish [label="Finalize completed\ntraining", fillcolor="#FAD7A0"]
    history [label="Preserve historical\nfacts and provenance", fillcolor="#FCE4EC"]
    analysis [label="Statistics,\nevaluation and review", fillcolor="#F2F2F2"]

    start -> configure -> execute -> finish -> history -> analysis
}
```

## Reusable workout authoring

Users can construct reusable gym workouts with exercises and session structure. The definition
is separate from a completed session:

* editing a reusable workout does not rewrite past performance;
* reusing a workout does not duplicate its history;
* a user-created exercise is distinct from a maintained reference exercise;
* completed records can remain understandable if a reusable exercise is later retired.

Advanced structures such as supersets, circuits or dropsets can exist without making every
authoring flow equally complex.

## Workout and programme generation

Generated workouts and programmes should translate stated goals, preferences and available
equipment into editable structure. Generation is assistance, not automatic commitment.

The public design separates:

* structural validity;
* feasibility for available equipment;
* usefulness for the requested objective;
* subsequent progression and performance adaptation.

A generated result should remain ordinary user content that can be reviewed or modified.
Structured domain rules should determine valid training structure rather than relying on an
unrestricted generative model.

## Following a plan with flexibility

A plan may organize workouts into phases and sequences. Selecting a plan does not erase
alternative saved plans or completed training. A delayed session is not automatically completed
or skipped merely because the calendar changed.

The product should distinguish:

* authored plan content;
* selected current plan;
* planned occurrence;
* actual execution;
* completed history.

This allows a user to change a plan, perform another workout or stop following a programme
without losing the meaning of the work already performed.

## Deviating from a prescribed session

Real training conditions vary. Equipment may be unavailable, time may be limited or a target
load may be inappropriate on a particular day.

The public product direction records:

* skipped work;
* substituted exercises;
* extra sets;
* changes in exercise order;
* differences between intended and performed load or repetitions;
* whether a change applies to only the current session or to a reusable definition.

Substitution must not be recorded as though the originally prescribed exercise was performed.
That distinction protects later statistics and recommendations.

## Retrospective running and cycling

Running and cycling sessions can be recorded after completion rather than requiring live
sensor or GPS execution. Activity-specific measures should remain meaningful:

* running: duration, distance and pace;
* cycling: duration, distance and supported power measures;
* both: applicable effort and training context.

Shared infrastructure may support identity, storage and presentation, while activity-specific
training semantics remain separate from strength training.

## Correcting completed training

A factual correction should differ from editing a reusable workout or changing a future target.
Correction is a controlled lifecycle because it may affect:

* historical provenance;
* derived statistics;
* previous-performance context;
* future evaluation or recommendations;
* export and recovery behavior.

The application should identify when derived information must be recalculated and should avoid
presenting stale results after a correction.

## Data portability and restore

Backup and restore support local recovery and user-controlled movement of data. They are related
but not identical:

* backup retains application state for recovery;
* portable export enables access outside the application;
* restore replaces or imports a dataset according to validated rules.

Restore should validate the input before activation and preserve usable state if restore fails.
Portable export is intended to be readable and not application-encrypted; users must control
where such a file is stored.

## Workflow alternatives

The product can support a plan without requiring a rigid scheduling system:

| Approach | Strength | Tradeoff |
|---|---|---|
| Calendar-centred plan | Clear recommended sessions | A missed day can look like a failure unless it is modelled as deviation |
| Flexible programme | Preserves user control | Progression needs explicit policy and context |
| Single reusable workout | Simple and predictable | Cannot represent phases or rotating sessions |
| Structured programme | Supports phases and progression | Requires clear state and edit semantics |
| Free-form history only | Lowest authoring burden | Limited planning and comparison |

The public design combines reusable content with flexible execution, so a workout can be
planned, started, deviated from and completed without rewriting the original definition.

## Failure behavior

For ordinary journeys, the app should behave safely when:

* the current plan is missing or has been retired;
* the selected exercise catalogue is incomplete;
* a device loses power or returns to the app after suspension;
* local storage is unavailable;
* a save response is uncertain;
* a restore or import fails;
* a user corrects a completed session;
* an old export uses an unsupported or ambiguous version.

The UI should distinguish unavailable data, invalid input and an interrupted operation.
A generic "something went wrong" message is sufficient only as an outer boundary if it also
allows the user to protect or retry the data.

## Verification by user journey

Each core journey needs a domain, integration and presentation check:

* begin a workout independently and complete it once;
* repeat a reusable workout without duplicating history;
* complete a planned session and then change the plan;
* substitute an exercise and verify historical identity;
* correct a completed result and verify derived values;
* interrupt finalization and re-enter the app;
* export and restore data on a clean environment;
* reject malformed or incompatible restore data;
* record running and cycling data without implying live GPS.

Native qualification should confirm behavior on the supported devices rather than relying only
on mounted UI tests or a simulator.
