# Architecture views and trust boundaries

The Platform Cell architecture should be explained through several complementary views.
Each view answers a different question and uses the same underlying owners, components and
interfaces. It should not create competing sources of truth.

| View | Question answered |
|---|---|
| Business context | Which actors, objectives, assets and outcomes matter? |
| Logical capabilities | Which responsibilities and service contracts exist? |
| Ownership and dependencies | Who owns a capability and what does it require? |
| Network and trust boundaries | Which zones and enforcement points control reachability? |
| Identity and authorization | Who or what is authenticated and permitted to act? |
| Data movement and classification | What data moves, where and under which classification? |
| Deployment and failure domains | Where software runs and what failure can affect it? |
| Lifecycle and recovery | How a capability is built, changed, restored and retired? |
| Operational evidence | How health, incidents, risk and control effectiveness are observed? |

## Trust-boundary planes

```{graphviz}
:caption: Platform administration, provider, consumer and recovery planes
:align: center

digraph trust_boundaries {
    rankdir=TB
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    admin [label="Administration plane\nCLI, management API and approval", fillcolor="#FCE4EC"]
    central [label="Central provider plane\nIAM, Trust, FWaaS, SOC,\nobservability and delivery", fillcolor="#CCE5FF"]
    area [label="Area Platform plane\nScoped policy, quotas and entitlements", fillcolor="#D9F2D9"]
    consumer [label="Product and environment cells\nDEV, TEST, PROD and Lab", fillcolor="#FAD7A0"]
    recovery [label="Recovery and evidence plane\nBackup, archive, audit and restore", fillcolor="#E8F4FD"]
    external [label="External or untrusted networks\nNo implicit authorization", fillcolor="#F2F2F2"]

    admin -> central [label="authenticated privileged action"]
    central -> area [label="service contract and scoped entitlement"]
    area -> consumer [label="product onboarding"]
    central -> recovery [label="protected evidence and backup"]
    area -> recovery [label="product retention and restore"]
    external -> consumer [label="only approved ingress"]
    consumer -> central [label="authenticated service request"]
}
```

The central administration plane should not become an implicit runtime path for every workload.
A functioning workload should not stop simply because a management CLI or optional API is
temporarily unavailable.

## Logical and physical views

The logical view describes ownership, responsibility and service relationships. It remains
conceptually consistent as the platform grows.

The physical or deployment view describes hosts, networks, storage, interfaces, execution
runtimes and failure domains. It is only valid for a concrete deployment profile and must not
be inferred from the logical diagram.

In a distributed deployment, trust boundaries can map to separate networks and hosts. In the
initial shared-host profile, the kernel and hardware remain shared. Logical namespace separation
must not be described as independent physical isolation.

## Identity and authorization view

Network reachability is not authorization. The architecture should identify:

* human identities and roles;
* machine identities;
* workload identities;
* service-to-service identities;
* privileged administrative identities;
* emergency access;
* cross-Area authorization;
* credential issuance and revocation.

An Area identifier, source IP or DHCP lease must not itself prove trust. Authorization decisions
require authenticated and appropriately scoped identity data.

## Data-flow view

For each important data flow document:

* source and destination;
* data classification;
* authentication and encryption;
* authorization;
* retention and deletion;
* audit evidence;
* recovery copies;
* failure and offline behavior.

Do not allow a central Go service or broker to collect unrestricted secret values merely because
it coordinates service allocation. Runtime secrets should follow the provider's direct or
agent-mediated interface.

## Deployment and failure-domain view

The deployment view should distinguish:

* bootstrap-critical services;
* central provider services;
* Area platform services;
* product workloads;
* shared host resources;
* persistent storage;
* recovery and evidence storage;
* external dependencies.

For a single host, identify at least which components share process, kernel, storage and power
failure domains. For a distributed deployment, identify independent nodes, replicas, control
planes and data paths.

## Lifecycle and operational view

Each view should connect to the lifecycle stages:

```text
Requirements -> Design -> Build -> Deploy -> Operate
  -> Monitor -> Maintain -> Patch -> Audit -> Improve
  -> Replace -> Decommission
```

The lifecycle view should also show accountable ownership and evidence for every stage.
A successful deployment is only one state in that lifecycle.

## View consistency rules

The logical, network, identity, data and deployment views must agree on names and boundaries.
A component named in one diagram should have an owner and relationship in at least the relevant
other views.

Before a design is accepted, verify:

* every service has an owner and deployment profile;
* every data flow has authentication and authorization;
* every trust boundary has an enforcement mechanism;
* every privileged operation has an accountable identity;
* every recovery dependency is reachable during restoration;
* every external dependency has an availability assumption;
* every label used for isolation matches the actual implementation.

An inconsistency is a design defect even if every individual diagram is visually convincing.

## Alternative views

Not every deployment needs a full collection of every possible diagram. Choose the smallest set
that resolves material uncertainty:

* a sequence diagram for enrollment or credential issuance;
* a network diagram for reachability and firewall policy;
* a data-flow diagram for sensitive data;
* a state or lifecycle diagram for allocation and decommission;
* a deployment diagram for failure domains;
* a trace matrix for requirements and evidence.

Avoid separate diagrams that compete to define the same interface or identity. When they differ,
identify the authoritative source and correct the outdated view.
