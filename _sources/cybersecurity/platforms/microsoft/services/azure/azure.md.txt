Azure
==================

Azure is a broad cloud platform with infrastructure, platform, application, data and security
services. Security reviews should follow the service boundary rather than cataloguing features
independently.

## Shared responsibility model

Microsoft protects and maintains parts of the underlying cloud, while the customer remains
responsible for identities, configuration, access, data and many workload dependencies. The exact
allocation varies between virtual machines, managed databases, serverless services and SaaS.

| Azure service type | Examples | Customer typically owns |
|---|---|---|
| Infrastructure | Virtual machines, managed disks | OS, patches, applications, host firewall and workload data |
| Platform | AKS, App Service, Container Apps | Application code, identities, configuration, data and policies |
| Managed data | SQL, Storage, Cosmos DB | Access model, data classification, data protection and resource configuration |
| Microsoft-managed SaaS | Microsoft 365 | Tenant, identity, licenses, data governance and acceptable use |

## Review layers

* **Management plane:** subscriptions, resource groups, Azure Policy and Azure RBAC.
* **Identity plane:** Entra identities, workload identities and federation.
* **Network plane:** VNets, routing, filtering, DNS and private connectivity.
* **Data plane:** service APIs, storage, databases and application authorization.
* **Workload plane:** operating systems, containers, applications and third-party software.
* **Security operations:** Defender, Sentinel, audit logs and incident response.

An architecture is not complete until each layer identifies an owner and evidence source.

## Security architecture conventions

* **Scope identities and roles narrowly:** prefer resource- or namespace-specific assignments
  over broad subscription or management-group roles.
* **Separate administration from application identity:** administrator access, deployment
  identities and workload identities should not share credentials or standing privileges.
* **Use private paths where justified:** private endpoints, private DNS and private cluster
  endpoints reduce exposure but require routing and operational testing.
* **Centralize policy and audit:** Azure Policy and activity logs help detect drift, but policy
  coverage and log retention must be verified for each scope.
* **Design for recovery:** keys, certificates, backups, configuration and IaC must remain usable
  when a primary region or identity provider is unavailable.
* **Test assumptions:** public access, DNS, token issuance, network policy and service outages
  are common sources of architecture failures.

Microsoft Learn describes Azure roles and policies as separate authorization mechanisms.
Resource configuration should be expressed in repeatable infrastructure-as-code and then checked
against deployed resources, rather than relying on a successful deployment alone.

References:

* [Azure security documentation](https://learn.microsoft.com/en-us/azure/security/)
* [Azure security baseline architecture](https://learn.microsoft.com/en-us/security/benchmark/azure/overview)
```{toctree}
:maxdepth: 10
:caption: Table of Contents

compute/compute
networking/networking
identity/identity
security/security
```