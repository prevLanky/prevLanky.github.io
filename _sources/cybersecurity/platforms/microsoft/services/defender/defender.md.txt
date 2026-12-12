Defender
==================

Microsoft Defender services protect specific domains and contribute signals to the unified
Defender XDR experience. Endpoint, identity, cloud, email and application security should be
designed as correlated control areas rather than separate standalone consoles.

**Microsoft Defender for Endpoint** is covered under endpoint protection. It provides
endpoint detection and response, attack-surface reduction and vulnerability management.

Defender telemetry should be reviewed against asset ownership, policy and response capacity.
An agent with a healthy status on a subset of devices is not the same as complete endpoint
coverage. Licensing, operating-system support and deployment scope remain operational gates.

## Domain map

| Defender area | Primary artifact | Operational question |
|---|---|---|
| Endpoint | Device sensor, detections and response actions | Is the endpoint onboarded and healthy? |
| Identity | Identity and sign-in detections | Are tenant identities correlated to incidents? |
| Cloud | Resource posture and workload alerts | Which resource owner will remediate or accept risk? |
| Cloud Apps | SaaS session and app behavior | Is the service governed and discoverable? |
| Office 365 | Email and collaboration protections | Are policy modes and mailbox coverage correct? |

The unified Microsoft Defender XDR experience is a correlation and response interface; it does not
make a separately disabled or unsupported control effective. Validate each domain independently
before relying on cross-domain incident context.

References:

* [Microsoft Defender XDR documentation](https://learn.microsoft.com/en-us/defender-xdr/)
* [Microsoft Defender for Endpoint overview](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint)
```{toctree}
:maxdepth: 10
:caption: Table of Contents

endpoint/endpoint

```
