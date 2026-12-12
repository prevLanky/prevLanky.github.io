# Provider-cell capabilities

A provider cell supplies a reusable enterprise capability rather than merely hosting a named
product. It has an accountable owner, a service contract, explicit consumers, declared
dependencies, resource boundaries and lifecycle procedures.

## Core infrastructure

Core infrastructure provides accurate time, name resolution, network reachability and persistent
storage access. DNS and DHCP may be owned by infrastructure provisioning, while identity-specific
DNS zones remain governed by the relevant IAM or Trust provider.

Required evidence includes:

* stable time synchronization and certificate validation;
* authoritative DNS zones and absence of competing bindings;
* independent bootstrap-critical reachability;
* persistent storage health and recovery behavior.

## Trust and PKI

Trust services protect secrets and provide short-lived credentials, certificate issuance,
revocation and key lifecycle. A protected root can sign an online intermediate for routine
issuance, while private root material remains outside normal deployment workloads.

The Trust provider should be integrated with workload identity and emergency recovery. The
platform should test scoped access, credential expiration and renewal, certificate revocation,
audit, backup and restore.

## Infrastructure provisioning

Infrastructure provisioning provides inventory, IPAM, DNS, DHCP, machine enrollment and host
lifecycle:

* inventory records approved intended state;
* IPAM owns prefixes and allocations;
* DHCP owns active network leases;
* DNS owns name resolution records;
* host automation reconciles approved configuration;
* enrollment verifies machine or workload identity before privileges are granted.

A MAC address, hostname or lease is not identity. DHCP must not distribute secrets or grant
trust merely because a device appears on a network.

## Service provisioning

The Service Provisioner authenticates requests, evaluates entitlement and quota, coordinates
allocation, records ownership and reports readiness. Requests can cover databases, storage,
workload identity, certificates, secrets access, DNS or monitoring enrollment.

Network access requests remain subject to FWaaS policy. Secret values should not be persisted
in general allocation records or returned by a custom broker proxy.

## End-to-end lifecycle example

```{graphviz}
:caption: Platform, infrastructure and service provisioning lifecycle
:align: center

digraph provision_lifecycle {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    platform [label="Platform Provisioner\nEstablish Central Platform", fillcolor="#CCE5FF"]
    host [label="Infrastructure Provisioner\nRegister and enroll host", fillcolor="#D9F2D9"]
    scheduler [label="Workload runtime\nStart an application", fillcolor="#FAD7A0"]
    broker [label="Service Provisioner\nAuthorize allocation request", fillcolor="#E8F4FD"]
    trust [label="Trust provider\nIssue scoped short-lived identity\nand credentials", fillcolor="#FCE4EC"]
    services [label="Allocated services\nDatabase, storage, DNS and monitoring", fillcolor="#F2F2F2"]
    observe [label="Observability and SOC\nMonitor and investigate", fillcolor="#D9F2D9"]

    platform -> host -> scheduler -> broker
    broker -> trust [label="establish scoped access"]
    broker -> services [label="coordinate allocation"]
    trust -> scheduler [label="runtime credential retrieval"]
    services -> observe [label="health and telemetry"]
    scheduler -> observe [label="application telemetry"]
}
```

The Platform Provisioner creates the platform. The Infrastructure Provisioner enrolls an approved
host and prepares it for workloads. The Service Provisioner validates the workload's identity,
scope and request, while the Trust provider supplies narrowly scoped credentials. The application
uses allocated services and is observed and investigated through operational provider cells.

## Network security and FWaaS

FWaaS separates central policy management from distributed enforcement:

```text
Approved policy
  -> central policy validation and compilation
  -> authenticated policy distribution
  -> local gateway or workload enforcement
  -> status, drift and security telemetry
  -> SOC investigation and approved response
```

Central management can provide consistent policy without every packet crossing a central
gateway. Enforcement points should be designed for safe failure, policy versioning and rollback.
Network reachability never replaces application authorization.

## SOC and security operations

The SOC correlates host, identity, trust, network, workload, delivery and provisioning telemetry.
Its purpose is to support detection, investigation and controlled response.

| Source | Example evidence |
|---|---|
| Host / endpoint | Privilege, integrity and suspicious execution |
| Identity | Sign-ins, role changes and access failures |
| Trust | Issuance, revocation and administrative access |
| Network | Policy violations and intrusion alerts |
| Workload | Scheduling and administrative API activity |
| Delivery | Artifact and deployment changes |
| Provisioning | Enrollment, allocation and configuration operations |

Automated response requires explicit scope, authorization, verification and rollback.
The initial public pattern is alerting and operator-approved containment.

## Observability

Observability answers whether infrastructure is healthy, where capacity is constrained and why
a service degraded. It is distinct from security detection even where telemetry is shared.

Useful indicators include host capacity, service health, certificate expiration, backup freshness,
container restart, DNS response, provisioning failure and workload resource limits.

## Data, storage and recovery

Database, file and object capabilities must separate logical consumers, roles, quotas and
storage paths according to risk. Shared storage reduces footprint but creates shared failure
and privilege boundaries.

Archive and recovery serve different purposes:

* archive retains evidence or governed data for retrieval and lifecycle policy;
* recovery restores operational state after loss or corruption.
* recovery copies must exist outside the primary failure domain;
* restore exercises must verify data consistency and protected trust material.

## Software delivery

Software delivery provides source control, build and test automation, artifact storage,
scanning, signing and declarative deployment. Production credentials should not be available
to untrusted build workloads. Promotion should preserve the tested artifact and prove that no
different artifact is rebuilt silently.

## Internal developer platform

An IDP is a durable platform capability when it provides shared self-service to Areas or products.
A product-specific IDP instance or workspace is a product-scoped consumer cell.

The IDP should provide templates, scoped service requests, build integration, deployment
automation and self-service environment creation without duplicating central identity,
monitoring or delivery infrastructure.

## Enterprise software supply chain

The supply chain is a cross-cutting Central Platform capability used by the platform itself and
by every Area.

```{graphviz}
:caption: Controlled software supply chain
:align: center

digraph supply_chain {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    sources [label="External sources,\ninternal code and base artifacts", fillcolor="#E8F4FD"]
    intake [label="Acquisition, mirroring\nand artifact inventory", fillcolor="#CCE5FF"]
    verify [label="Verify origin,\nscan and produce evidence", fillcolor="#FAD7A0"]
    decision [label="Approve or record\nan explicit exception", fillcolor="#FCE4EC"]
    store [label="Approved immutable\nartifact store", fillcolor="#D9F2D9"]
    promote [label="DEV -> TEST -> PROD\nverified promotion", fillcolor="#F2F2F2"]

    sources -> intake -> verify -> decision -> store -> promote
}
```

The initial public implementation can use a controlled repository, pinned versions and digests,
build checks and documented promotion. More complete SBOM, provenance, signing and disconnected
distribution capabilities should be introduced when requirements justify them.

## Vulnerability and patch management

Vulnerability management is continuous and crosses infrastructure, identity, runtime, application
and supply-chain ownership:

1. maintain an affected asset and version inventory;
2. collect relevant findings;
3. assess exposure, exploitability and business impact;
4. assign ownership;
5. prioritize and apply controlled treatment;
6. verify remediation;
7. monitor and record residual risk.

Patch ownership is divided by the resource owner. Central teams patch shared hosts and services;
Areas patch product dependencies and local infrastructure using the same governed supply-chain
path. Emergency and scheduled changes require backup or rollback readiness and post-change
verification.
