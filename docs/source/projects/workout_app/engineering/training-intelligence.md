# Training intelligence boundaries

Training intelligence is a collection of related responsibilities, not a single generic
“AI workout” feature. The public design keeps these concerns separate.

| Responsibility | Main question |
|---|---|
| Generation | What structured training can be proposed for stated goals and constraints? |
| Statistics | What do recorded training data show? |
| Performance evaluation | What relevant evidence is established by a performed session or trend? |
| Progression | What future target should an applicable policy recommend? |
| Optional adaptation | Is a bounded adjustment appropriate in the supported context? |

These responsibilities must not retroactively alter completed history or decide that missing
evidence means a physiological result.

## Explainable future recommendations

Base progression and optional adaptation are separate concerns. An applicable recommendation
should be:

* understandable;
* repeatable for the accepted inputs;
* based on relevant evidence;
* constrained by user goals and practical limits;
* overrideable by the user;
* distinct from what the user actually performed.

The user remains in control. A difficult day or missed session can inform future decisions but
is not automatically a permanent preference change or medical inference.

```{graphviz}
:caption: Separation of evidence, prescription and actual execution
:align: center

digraph training_intelligence {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    history [label="Completed history\nand provenance", fillcolor="#E8F4FD"]
    statistics [label="Descriptive\nstatistics", fillcolor="#CCE5FF"]
    evaluation [label="Performance\ninterpretation", fillcolor="#D9F2D9"]
    progression [label="Base progression\npolicy", fillcolor="#FAD7A0"]
    adaptation [label="Optional bounded\nadaptation", fillcolor="#FCE4EC"]
    future [label="Future editable\ntraining targets", fillcolor="#F2F2F2"]

    history -> statistics
    history -> evaluation
    statistics -> evaluation
    evaluation -> progression
    progression -> future
    adaptation -> future
    evaluation -> adaptation
}
```

## Practical feasibility

Theoretically correct training may be unusable if it requires unavailable equipment or unsupported
exercise structures. Equipment, loading and activity-specific measures are therefore engineering
inputs rather than presentation-only details.

A recommendation should represent:

* available equipment;
* supported exercise structures;
* user constraints and preferences;
* activity-specific measurements;
* the difference between a target and performed work.

## Deterministic domain behavior

Core training behavior is intended to use structured, testable logic where practical. Given the
same accepted evidence and configuration, the relevant result should be reproducible.

This improves debugging and makes it possible to examine the effect of a correction or policy
change. It does not require every workout to be identical or prevent meaningful user choice.

AI-assisted engineering is used to develop the application. It is not intended to be the
authoritative runtime source of historical facts, domain rules or user data.

## Longitudinal simulation

Simulation can exercise repeated training events with controlled inputs and selected failure
conditions. It is useful for investigating software consistency, legal state transitions and
unexpected trajectories over time.

A synthetic athlete is a test instrument, not a validated physiological model. A successful
simulation establishes bounded software behavior or reveals a problematic trajectory; it does not
establish real-world training efficacy or medical outcomes.
