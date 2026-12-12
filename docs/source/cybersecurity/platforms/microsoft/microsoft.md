Microsoft
==================

Microsoft security spans identity, endpoint, cloud posture, data protection, workload security,
security operations and application integration. Many products complement rather than replace
one another.

## Platform map

| Capability | Example Microsoft products | Primary security value |
|---|---|---|
| Identity and access | Microsoft Entra ID, Entra Permissions Management, Entra Private Access | Authentication, authorization, governance and managed identities |
| Cloud infrastructure protection | Microsoft Defender for Cloud | Cloud posture, workload protection, recommendations and alerts |
| Endpoint protection | Microsoft Defender for Endpoint | Prevention, endpoint detection and response, vulnerability management |
| Security operations | Microsoft Sentinel, Microsoft Defender XDR | Log collection, correlation, hunting, incident response and automation |
| Secrets and cryptography | Azure Key Vault, Managed HSM | Controlled storage and use of keys, secrets and certificates |
| Network protection | Azure Virtual Network, Firewall, Front Door, Private Link | Segmentation, filtering, private connectivity and traffic protection |
| Data and application protection | Microsoft Purview, Defender for Cloud Apps, Defender for Office 365 | Data governance, SaaS visibility and workload-specific controls |

## How the services work together

Microsoft Entra establishes identities and makes access decisions. Azure resources use network
security groups, firewalls, private endpoints and resource authorization to constrain exposure.
Defender for Cloud evaluates cloud configuration and workload risk, while Defender for Endpoint
protects and reports on managed endpoints. Microsoft Sentinel and Defender XDR collect and
correlate signals to support investigation and response.

The integration is strongest when products share a clear data and ownership model. Avoid
assuming that:

* enabling a service automatically protects every resource;
* a recommendation is an implemented control;
* endpoint protection proves cloud workload security;
* a SIEM ingestion license proves useful detection coverage;
* security alerts prove that an incident has been contained.

Licensing, tenant configuration, agent coverage, data connectors and retention all affect real
capability. Operational teams should record those dependencies for each critical workload.

## Selection by objective

Use a capability matrix before a product purchase or deployment:

| Objective | Microsoft capability | Important limitation |
|---|---|---|
| Human and workload identity | Microsoft Entra ID | Tenant, conditional policies and application authorization still require design |
| Azure resource posture | Defender for Cloud | Recommendations do not prove all resources or workloads are protected |
| Endpoint investigation | Defender for Endpoint | Coverage depends on supported operating systems, enrollment and licensing |
| Cross-source detection | Microsoft Sentinel | Log source, connector and retention coverage determine usefulness |
| Secret lifecycle | Azure Key Vault | Identity, network and recovery policy remain customer responsibilities |
| Private cloud networking | Azure VNets and Private Link | DNS, route and firewall behavior must be tested |
| Supply-chain and dev security | Defender for DevOps and repository integrations | Findings require an owner and promotion or remediation policy |

## Licensing and coverage traps

A feature name does not establish the plan, region or product scope. Before relying on a service,
record:

* plan and SKU;
* tenant and subscription;
* resource or endpoint onboarding;
* agent or connector health;
* retention and log destination;
* API and automation license;
* feature preview status;
* support and data-handling terms;
* whether the feature is included or priced separately.

If a dashboard represents only selected resources, it can hide a larger risk. A secure-score
summary should never be read as a complete asset, exposure or compliance inventory.

## Design for integration

Microsoft services are strongest when data and response ownership are explicit:

1. Entra defines or authenticates an identity.
2. Azure RBAC or application policy decides what the identity may do.
3. Networking and resource configuration limit the accessible path.
4. Defender and Azure logs collect configuration or runtime evidence.
5. Sentinel or Defender XDR correlates the evidence.
6. A named owner triages, remediates or accepts the result.
7. The change and resulting evidence feed the next architecture review.

This chain can fail at any stage. A service that emits an alert without an alert owner is
collecting information, not operating an incident capability.

## Practical review sequence

1. **Inventory and ownership:** identify the tenant, subscriptions, resource groups, workloads,
   network zones, identities and accountable operators.
2. **Architecture:** separate management, identity, network, data and workload planes. Document
   trust boundaries and the paths by which secrets or privileged actions cross them.
3. **Deployment evidence:** collect configuration exports, policy results, deployment logs,
   identity role assignments and agent or sensor health.
4. **Behavior:** test whether intended controls operate under normal use and during failure.
   Configuration that exists in a portal is not evidence of workload behavior.
5. **Operations:** confirm alert ownership, retention, patch and incident processes, and regular
   exception review.

The following caveat is common to all Microsoft cloud and endpoint controls: a product
recommendation or dashboard state describes one layer of evidence. Closure of a security finding
requires a workload-specific control, an identified owner and a verified outcome.

References:

* [Microsoft Cloud Security Documentation](https://learn.microsoft.com/en-us/azure/security/)
* [Microsoft Security documentation](https://learn.microsoft.com/en-us/security/)
```{toctree}
:maxdepth: 10
:caption: Table of Contents

services/services
cve_writeups/cve_writeups
```