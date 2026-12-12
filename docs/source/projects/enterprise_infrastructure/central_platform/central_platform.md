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

## Capability lifecycle

A provider should pass a lifecycle gate before it is treated as available:

```text
Need and owner
  -> contract and threat model
  -> provider selection
  -> installation profile
  -> functional and negative tests
  -> monitoring and recovery
  -> upgrade and patch evidence
  -> production qualification or residual risk
```

The gate prevents a provider from becoming a permanent dependency merely because a successful
installation was observed. Licensing, resource footprint and operational support are part of
the capability even if they are not visible in a unit test.

## Provider alternatives

No provider list is a permanent recommendation. Candidate products should be measured against:

* identity and protocol requirements;
* supported versions and security fixes;
* licensing and source-availability terms;
* CPU, memory and storage footprint;
* offline and isolated operation;
* backup and restore model;
* upgrade and migration path;
* API and automation support;
* available expertise and support;
* actual failure and isolation behavior.

The first profile should optimize for demonstrated correctness and a small support burden,
not maximum feature count. A mature external provider is preferable to a custom protocol
implementation unless a real contract gap justifies custom code.

## Failure modes

The Central Platform should define behavior for:

* provider API unavailable;
* identity or Trust provider unavailable;
* stale or failed policy distribution;
* certificate or credential expiration;
* storage or disk exhaustion;
* interrupted reconciliation;
* duplicate allocation request;
* partial provider restoration;
* licensing or entitlement loss;
* resource quota exhaustion;
* supply-chain artifact revocation.

The provider contract should identify whether a consumer can continue with cached state,
must fail closed or is not permitted to start.

## Verification priorities

Central provider evidence should include:

* real positive and denied requests;
* cross-Area isolation;
* credential issuance and revocation;
* policy fail-open/fail-closed behavior;
* interruption and idempotency;
* provider backup and restore;
* resource usage and headroom;
* upgrade and downgrade behavior;
* decommission and retained-data handling;
* monitoring and audit coverage.
