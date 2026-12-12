# Central Platform

The Central Platform provides standardized, secure, and managed technology capabilities
that are common across the enterprise. It owns shared service interfaces and operational
responsibility while Areas receive scoped access and retain product ownership.

## Provider-cell catalogue

| Provider capability | Primary responsibility |
|---|---|
| Core infrastructure | Time, DNS, network reachability, storage access and host support |
| IAM | Human, machine and workload identity, authentication and authorization |
| Trust | Secrets, PKI, short-lived credentials and certificate lifecycle |
| Infrastructure provisioning | Inventory, IPAM, DNS/DHCP, enrollment and host lifecycle |
| Service provisioning | Capability catalogue, entitlement, allocation and deprovisioning |
| FWaaS | Central network policy and distributed enforcement |
| SOC / XDR | Security telemetry, detection, investigation and approved response |
| Observability | Health, performance, capacity and operational alerting |
| Data and storage | Managed database, file, block or object storage capabilities |
| Archive and recovery | Evidence retention, backup, restoration and recovery verification |
| Software delivery | Source control, build, test, artifact management and deployment |
| Software supply chain | Acquisition, verification, approval, promotion and revocation |

Cells should be implemented only when an actual capability gap, ownership boundary,
isolation requirement or service contract justifies a separate deployment unit.

## Three provisioning roles

1. **Platform Provisioner** builds and maintains the enterprise platform.
2. **Infrastructure Provisioner** registers, configures and manages infrastructure.
3. **Service Provisioner** gives authorized workloads and cells scoped access to services.

These roles may share code and libraries but must retain separate authorization boundaries
and resource ownership.

## Provider selection principles

Product choices should be qualified against actual requirements rather than used to justify
unnecessary services. The initial candidate direction is:

| Capability | Candidate direction |
|---|---|
| Linux foundation | AlmaLinux |
| Infrastructure as Code | Terraform or OpenTofu |
| Configuration management | Ansible |
| Containers / orchestration | Podman or equivalent; lightweight Kubernetes such as K3s |
| Inventory / DDI | NetBox, dnsmasq and Ansible integrations |
| IAM | FreeIPA for Linux identity, Samba AD where required, Keycloak for federation |
| Secrets / PKI | Vault or OpenBao |
| Network security | nftables, Snort or an equivalent IDS/IPS and workload policy |
| Security operations | Wazuh or an equivalent security analytics capability |
| Observability | Zabbix or cloud-native metrics and dashboards |
| Delivery and recovery | Git, CI/CD, GitOps, artifact and backup tools selected for the profile |

Licensing, supported versions, resource footprint and provider interfaces must be qualified
before deployment. A strict open-source profile may require alternatives to source-available
products.

## Qualification boundaries

The Central Platform is not production-ready merely because its provider services run.
Qualification requires an accountable owner, service contract, recovery objective, patch
process, upgrade path, monitoring, evidence retention and negative authorization testing.
Unresolved recovery, support or isolation constraints must be explicit rather than hidden
behind a successful installation.

```{graphviz}
:caption: Provisioning roles, provider cells and consumer lifecycles
:align: center

digraph provisioning {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    platform [label="Platform Provisioner\nInstall and maintain the platform", fillcolor="#CCE5FF"]
    inventory [label="Infrastructure Provisioner\nInventory, IPAM, DNS, DHCP,\nenrollment and host lifecycle", fillcolor="#D9F2D9"]
    broker [label="Service Provisioner\nCatalogue, entitlement,\nallocation and readiness", fillcolor="#FAD7A0"]

    providers [label="Central Provider Cells\nIAM, Trust, DDI, FWaaS,\nSOC, observability, delivery,\nstorage, archive and recovery", fillcolor="#E8F4FD"]
    areas [label="Area Platforms\nScoped policy and entitlements", fillcolor="#F2F2F2"]
    products [label="Product and Environment Cells\nDEV, TEST, PROD and Lab", fillcolor="#FCE4EC"]

    platform -> providers [label="deploy and integrate"]
    inventory -> providers [label="enroll infrastructure"]
    broker -> providers [label="coordinate allocations"]
    providers -> areas [label="provide authorized services"]
    areas -> products [label="onboard and manage scopes"]
    products -> broker [label="request capabilities"]
}
```

The broker should establish identity and scoped entitlement, while consumers obtain runtime
secrets and credentials directly from the Trust capability instead of routing every secret read
through a custom provisioning proxy.

## Central Platform documentation

```{toctree}
:maxdepth: 10
:caption: Table of Contents

iam_platform/iam_platform
provider_capabilities
```
