# Verification and release status

Different verification layers establish different properties. No successful isolated test proves
the complete mobile product or release readiness.

## Verification layers

| Layer | Intended evidence |
|---|---|
| Static/type checks | Source consistency and selected structural constraints |
| Domain and invariant tests | Training rules, transformations and state transitions |
| Architecture checks | Ownership, dependency direction and forbidden coupling |
| Integration tests | Composition of real responsibilities including persistence where applicable |
| Mounted UI tests | Rendering, navigation and interaction behavior |
| Recovery and negative tests | Invalid input, interruption, retries and failed operations |
| Security/dependency checks | Applicable secret detection and dependency risk |
| Native build/device checks | Installed behavior, storage, restart and offline journeys |
| Release qualification | Complete claimed scope against an exact candidate |

## Evidence discipline

An expected test result should be independent of the production function that the test executes.
Mocked storage can test logic, but it cannot prove real SQLite durability on a phone.
An Expo export is packaging evidence, but it is not an installed and accepted native application.
A historical passing test does not prove the current source revision.

```{graphviz}
:caption: Verification evidence and product claims
:align: center

digraph verification_levels {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    source [label="Source and type\nvalidation", fillcolor="#E8F4FD"]
    domain [label="Domain, architecture\nand persistence tests", fillcolor="#CCE5FF"]
    ui [label="Rendered UI and\ncross-system integration", fillcolor="#D9F2D9"]
    device [label="Native build,\nrestart and device journey", fillcolor="#FAD7A0"]
    release [label="Candidate release\nqualification", fillcolor="#FCE4EC"]

    source -> domain -> ui -> device -> release
}
```

## Recovery scenarios

The public verification target includes:

* interrupted finalization or save;
* repeated operations after uncertain completion;
* failed restore;
* invalid backup or data migration;
* process restart during persistent operations;
* app suspension and low-resource conditions;
* loss or corruption of a local dataset;
* correction of historical and derived data.

These cases establish different properties and may require real platform storage rather than
mocked unit behavior.

## Release acceptance

The initial public release target covers approved offline functionality across the supported
activities and platforms. Qualification should establish:

* stable local data and recovery;
* meaningful strength, running and cycling journeys;
* backup and restore behavior;
* navigation and presentation quality;
* native build and actual device behavior;
* applicable privacy and security boundaries;
* documentation that matches the candidate.

## Current status

The repository contains substantial implementation and testing infrastructure, but the public
release is still under development. The project should not currently be described as:

* a completed commercial product;
* a fully accepted offline release;
* production-ready across supported native platforms;
* independently security-certified;
* backed by a measured AI productivity claim.

Public updates should distinguish source evidence, test evidence and native release evidence,
and should be revised when the repository snapshot changes.
