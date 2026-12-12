Microsoft services
==================

Microsoft services can be studied by responsibility:

* **Azure** provides infrastructure and platform services for compute, data, networking,
  identity and security.
* **Microsoft Defender** provides endpoint and workload protection, attack-surface reduction,
  vulnerability management and integrated incident context.

Before deploying a service, record the tenant, subscription, management scope, resource owner,
network exposure, data classification, identity model and operational owner. Cloud resources
often involve both a Microsoft control plane and a customer-managed workload configuration.

## Service evaluation criteria

| Question | Why it matters |
|---|---|
| What plane does the service secure? | Identity, network, compute, data and operations have different trust boundaries. |
| What is Microsoft-managed? | Managed infrastructure can reduce patching but leaves application and configuration responsibilities. |
| What is customer-configured? | Most detection, hardening and identity outcomes depend on enablement and policy. |
| What telemetry is produced? | Alert and log quality determines detection and incident reconstruction. |
| What failure behavior is visible? | Authentication, agent and connector outages can leave a false sense of coverage. |
| Who owns remediation? | Findings without an owner remain risk, even when a recommendation is closed. |

Prefer a small set of documented integration patterns over independent product enablement. For
example, Entra identities, Azure RBAC, private networking and Key Vault should be reviewed as one
access path; Defender and Sentinel telemetry should be joined by asset and identity ownership
rather than assumed to be equivalent.
```{toctree}
:maxdepth: 10
:caption: Table of Contents

azure/azure
defender/defender
```