Security
==================

Azure security services cover cloud posture, security operations, secrets and cryptography.
They are usually most effective when used together:

* **Microsoft Defender for Cloud** evaluates cloud configuration and protects workloads.
* **Microsoft Sentinel** collects and correlates telemetry for investigation and response.
* **Azure Key Vault** protects keys, secrets and certificates and records key operations.

The primary design questions are who owns the resource, where the evidence is retained,
which identities can change or access it, and how quickly an unsafe state can be detected or
reversed. Service enablement should be paired with data source coverage, alert routing,
remediation ownership and regular review.

## Service selection

| Primary need | Microsoft service | Security value | Remaining dependency |
|---|---|---|---|
| Cloud configuration risk | Microsoft Defender for Cloud | Posture, recommendations and workload detections | Resource coverage and remediation ownership |
| Investigation and automation | Microsoft Sentinel | SIEM collection, analytics and SOAR | Source quality, retention and analyst process |
| Keys, secrets and certificates | Azure Key Vault / Managed HSM | Managed crypto and secret lifecycle | Identity, network, application and recovery design |

## Evidence model

For each finding or security objective, maintain:

* the tenant, subscription, resource and environment;
* the control or detection that should apply;
* the log or configuration evidence proving it applies;
* the identity and owner responsible for exceptions;
* the tested failure mode and rollback plan;
* a reassessment date.

Do not merge availability into the same evidence as security coverage. A service portal that is
reachable does not prove that a sensor, log source or recommendation engine is current.

References:

* [Microsoft Defender for Cloud documentation](https://learn.microsoft.com/en-us/azure/defender-for-cloud/)
* [Microsoft Sentinel documentation](https://learn.microsoft.com/en-us/azure/sentinel/)
* [Azure Key Vault documentation](https://learn.microsoft.com/en-us/azure/key-vault/)
```{toctree}
:maxdepth: 10
:caption: Table of Contents

defender/defender
sentinel/sentinel
key_vault/key_vault
```