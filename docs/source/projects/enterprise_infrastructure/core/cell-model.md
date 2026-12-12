# Cell model and service contracts

A Platform Cell is a logical functional and lifecycle boundary. It is not necessarily a
microservice, container, virtual machine, namespace or Kubernetes cluster. A cell can contain
several components and use several execution environments.

The term describes ownership and responsibility; it does not by itself prove physical isolation
or independent failure behavior.

## A managed cell

Every cell should have:

* a stable identity and responsible owner;
* a purpose and capability catalogue;
* required and optional dependencies;
* service interfaces, authentication and authorization;
* network and data boundaries;
* placement and resource budgets;
* configuration and persistent-data ownership;
* deployment, upgrade, backup, restore and decommission procedures;
* health, audit and acceptance criteria.

## Cell categories

| Category | Purpose | Examples |
|---|---|---|
| Management | Deploy and maintain the platform | Platform Provisioner and management APIs |
| Central provider | Supply durable enterprise capabilities | IAM, Trust, SOC, FWaaS |
| Area provider | Compose central capabilities for an Area | Area engineering platform |
| Product consumer | Consume capabilities and run product workloads | IDP instance, DEV, TEST, PROD |
| Temporary consumer | Support bounded work | Preview or disposable Lab cell |

```{graphviz}
:caption: Logical cell ownership and service contracts
:align: center

digraph cell_model {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    management [label="Management Cell\nValidate, plan, deploy and verify", fillcolor="#E8F4FD"]
    central [label="Central Provider Cells\nIAM, Trust, DDI, network,\nobservability and delivery", fillcolor="#CCE5FF"]
    area [label="Area Platform Cell\nScoped policy, quota and entitlements", fillcolor="#D9F2D9"]
    product [label="Product Cell\nConfiguration, workloads, data\nand product operations", fillcolor="#FAD7A0"]
    temporary [label="Temporary Cell\nExplicit expiry or completion", fillcolor="#FCE4EC"]

    management -> central [label="install and reconcile"]
    management -> area [label="apply approved profile"]
    central -> area [label="provide service contracts"]
    area -> product [label="onboard and authorize"]
    area -> temporary [label="bounded access"]
    product -> central [dir=back label="request scoped services"]
}
```

## Cell definition

A cell definition describes an approved reusable design. A cell instance is a deployed or
allocated logical unit. Underlying infrastructure and provider resources are separate operational
objects. Recreating a deployment must not silently replace the logical identity or discard data.

An illustrative declaration:

```yaml
kind: CellDefinition
metadata:
  name: trust
spec:
  role: provider
  owner: central-platform
  provides: [credential-issuance, certificate-issuance]
  consumes: [persistent-storage, time, network-resolution]
  isolation: shared-host-lab
  operational:
    recovery: required
    audit: required
    availabilityObjective: defined-by-profile
```

The declaration should remain focused on meaningful ownership and lifecycle. Provider-specific
settings belong in the implementation rather than in a universal schema.

## Service contracts

A provider should publish a contract proportional to the importance of the capability:

* capability purpose and stable identifier;
* provider and consumer responsibilities;
* supported interface and version;
* request and allocation schema;
* eligibility and scope;
* authentication and authorization;
* isolation and resource limits;
* data classification and retention;
* required dependencies;
* availability and error behavior;
* support and deprecation process.

The contract should define unavailable, partial and degraded behavior. It should not imply
universal availability or authorize consumers to act outside their Area and environment scope.

## Resource ownership

The platform should avoid duplicate ledgers for intended state, live provider state and inventory.
Each resource has one authoritative owner and explicit fields that it may manage.

Examples:

* infrastructure as code owns persistent API-managed foundation resources;
* DHCP owns active leases;
* the DNS provider owns resolution records;
* IAM owns identities and sessions;
* the Trust provider owns issued credentials;
* the inventory owns approved asset identity and intended topology;
* the Service Provisioner owns allocation ownership and readiness.

Terraform or another infrastructure tool must not compete with a live provider for the same
lease, session or credential state.

## Isolation profiles

| Profile | Isolation characteristics |
|---|---|
| Shared | Logical processes or containers on one host |
| Standard | Dedicated nodes or clusters for selected cells |
| Restricted | Separated networks, compute and privileged management |
| Sovereign | Dedicated infrastructure and independently qualified identity/trust |

A Kubernetes namespace is useful for access, quota and organizational separation but is not a
boundary against a hostile tenant. All shared-host cells ultimately share the host kernel.

## Dependency rules

Declare dependencies on capabilities rather than hardcoded product names. Separate:

* deployment prerequisites;
* runtime requirements;
* recovery prerequisites;
* optional integrations.

Avoid circular bootstrap dependencies. DNS and time can support identity; Trust can depend on
storage and bootstrap credentials; monitoring and SOC can observe management without making
management unavailable by circular design.

## Cell composition

A logical deployment can be represented as:

```text
Enterprise
  Central Platform
    IAM
    Trust
    SOC
    FWaaS
  Area: Engineering
    Area Platform
      Product: Inventory
        Product IDP
        Production environment
        Preview environment
      Area Lab
```

This is an ownership view, not an instruction to recursively create one deployment for every
organizational level. A product may call an enterprise provider directly through an authorized
scope while Area quotas and policy remain enforced.

## Retirement

Retiring a cell should:

1. stop new allocations and configuration changes;
2. assess active consumers and dependencies;
3. revoke scoped credentials and access bindings;
4. remove routing and policy references;
5. apply approved data retention or deletion;
6. release owned resources;
7. verify that sibling cells and shared providers remain unaffected.

Destroying workloads is not automatically equivalent to destroying persistent data. The
decommission procedure should distinguish those outcomes and protect recovery evidence where
required.
