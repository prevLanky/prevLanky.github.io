Systems
==================

These system studies apply security engineering principles to concrete architectures. Each
study should make the following explicit:

* protected assets and threat actors;
* identity and authorization boundaries;
* network zones and allowed flows;
* data classification and lifecycle;
* control failure behavior;
* logging, monitoring and audit evidence;
* recovery and restore boundaries;
* assumptions that still require implementation or operational validation.

The examples include platform engineering, identity management, application delivery and
local-first mobile design. They are reference patterns, not a claim that every control is
implemented or that a configuration passes an external assessment.

## How to use these studies

Read an architecture page alongside its implementation evidence. The headings usually separate:

* **Design decisions** that are stable properties of the proposed system;
* **Alternatives** that may be appropriate in a different risk or operating environment;
* **Threat assumptions** that must be verified rather than copied into policy;
* **Failure behavior** that should survive dependency loss, retries and operator error;
* **Recovery** that should include identity, data and operational authority;
* **Testing and evidence** that distinguishes a local build from a deployable, auditable system.

## Pattern selection guide

| If the primary problem is… | Start with… | Key decision to record |
|---|---|---|
| Secure application delivery | [Building a secure system](building-secure-system) | Which invariants apply at application, subsystem and component boundaries |
| Untrusted uploads or bulk processing | [File processing](file-processing) | Whether the result is reject, quarantine, sanitize or accept-and-verify |
| Machine and workload identity | [IAM](iam_system/iam_system) | Which system owns identities and which service owns authorization |
| Internal build and deployment | [Internal developer platform](internal_dev_platform/internal_dev_platform) | Which controls are platform defaults and which teams own locally |
| Mobile or local-first data | [Workout application](workout_app/workout_app) | Whether data is local-only, synchronized or intentionally shared |
| First-machine bootstrapping | [Provisioning](provisioning-platform), [seed server](seed-server) and [OS image builder](os-image-builder) | How temporary authority transfers to durable, recoverable management |

## Minimum review checklist

Before promoting a design, verify that the review has answers to all of the following:

* Who is the owner and what asset is protected?
* Which identity is permitted, and how is its authorization evaluated?
* Where are the trust boundaries and what is authenticated at each one?
* What data is collected, classified, logged and retained?
* Which dependencies can fail or become malicious?
* What is denied, quarantined or deactivated on control failure?
* How are approval, deployment and recovery evidence retained?
* Which tests prove the property, and how often are they executed?
* Which risks remain accepted, for how long and with which compensating review?
```{toctree}
:maxdepth: 10
:caption: Table of Contents

internal_dev_platform/internal_dev_platform
iam_system/iam_system
workout_app/workout_app

provisioning-platform
seed-server
os-image-builder
building-secure-system
file-processing
```