Projects
========

Project pages document the intent, architecture and engineering evidence for selected active
work. They are not claims that every described capability is implemented or qualified.

Use the status and evidence language on each project as the authority for readiness:

* **Intended design** — a proposed behavior or architecture, not proof of implementation.
* **Implemented** — source and an integration path exist, but the capability may still lack
  native or release qualification.
* **Verified** — specific evidence was produced for a declared scope and source revision.
* **Qualified** — the exact candidate passed the acceptance boundary claimed by the project.

## Portfolio review standard

A project page should make the following information visible:

* the asset or user outcome being protected;
* the current implementation boundary;
* assumptions that remain unverified;
* known limitations and unacceptable claims;
* alternatives considered;
* critical failure modes;
* verification required before promotion;
* owner and next evidence milestone.

This prevents a polished architecture or large test suite from being interpreted as release
qualification. It also prevents an incomplete release from hiding mature components that are
already meaningful.

## Comparing project types

| Project characteristic | Suitable evidence | Insufficient evidence |
|---|---|---|
| Mobile workflow | Mounted UI, native journey, storage and restart test | Unit test only |
| Platform provider | Reproducible profile, negative test and recovery evidence | Container startup or successful command |
| Security control | Approved operation, denied operation and audit record | Enabled feature in a portal |
| Training or AI behavior | Declared policy, test cases and user-facing explanation | Plausible generated output |
| Backup or restore | Independent restore and validation | Backup file creation only |
| Supply-chain change | Signed or digested artifact, promoted source and deployed digest | Passing source build |

## Common portfolio mistakes

* mixing future architecture with current implementation;
* presenting test infrastructure as a completed operating system;
* claiming security or privacy without an asset and threat model;
* hiding implementation gaps behind product-friendly language;
* describing a proposed platform as production-ready;
* using screenshots or a demo as release evidence;
* changing the implementation without updating the public authority page;
* losing the exact source revision, configuration or environment behind a test claim.

## Project catalogue

* [Enterprise infrastructure](enterprise_infrastructure/enterprise_infrastructure.md) — a
  proposed Platform Cell model for centralized enterprise capabilities and federated Areas.
* [Workout App](workout_app/workout_app.md) — an active local-first mobile training project
  for strength, running and cycling.

```{toctree}
:hidden:
:maxdepth: 10
:caption: Projects

enterprise_infrastructure/enterprise_infrastructure
workout_app/workout_app
```