Platforms
==================

Platform pages describe technologies as controlled service components. A useful platform
review considers:

* the platform's responsibility and trust boundary;
* default behavior and tenant or subscription isolation;
* identity and authorization models;
* network exposure and private connectivity;
* data collection, retention and residency;
* logging and security telemetry;
* backup, key recovery and failover;
* licensing and operational cost;
* evidence required before a service is considered production-ready.

## Selecting a platform

A platform choice should be based on the requirement it satisfies, not on feature count.
Record:

* the protected asset and unacceptable outcome;
* whether the workload needs infrastructure, platform or software responsibility;
* required tenant, region and failure isolation;
* identity and network integration;
* data residency, retention and export obligations;
* operational skill and on-call responsibility;
* support and licensing constraints;
* evidence needed to retire or replace the platform.

### Common selection mistakes

* choosing a product because it offers a feature while ignoring operating cost;
* assuming managed infrastructure removes workload or identity responsibility;
* comparing security claims before comparing default exposure and configuration;
* selecting a platform that cannot meet data residency or legal recovery requirements;
* adopting a service without an account-owner or lifecycle process;
* counting available integrations as proof of integration or detection coverage;
* designing for a successful deployment without testing region, identity or dependency loss.

## Platform review matrix

| Area | Questions | Evidence |
|---|---|---|
| Responsibility | Who configures, patches, monitors and recovers? | Shared responsibility map and runbooks |
| Identity | Which identities exist and what roles can they exercise? | Role inventory and negative authorization tests |
| Network | What public, private and management paths exist? | Reachability test and flow inventory |
| Data | What is collected, encrypted, replicated and deleted? | Data flow and retention record |
| Operations | Who receives and owns alerts and outages? | Contact path, escalation and synthetic test |
| Cost | What usage, licensing and retention changes produce cost? | Quota, usage and budget alert |
| Portability | What prevents migration or independent recovery? | Exit, export and rebuild test |
| Assurance | What proves it is operating as expected? | Test, audit, configuration and incident evidence |

Platform pages in this wiki should distinguish a vendor capability, a customer configuration
and the evidence that the configuration achieves a declared objective.

```{toctree}
:maxdepth: 10
:caption: Table of Contents

microsoft/microsoft
```