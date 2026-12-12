# Deployment and Go implementation

The initial target is one Linux host, installed as bare metal or a single virtual machine.
Application-level services are containerized where appropriate, while bootstrap-critical
services remain outside the workload orchestrator when they are required to recover it.

## Deployment profiles

| Profile | Intended use | Characteristics |
|---|---|---|
| Minimal | Initial development | Essential networking, basic trust and lightweight workload hosting |
| Standard | Integrated laboratory | IAM, monitoring, delivery, service provisioning and selected security services |
| Extended | Broader capability development | Additional analytics, CI/CD and workload capacity |
| Distributed | Enterprise deployment | Dedicated isolation, replicated state and stronger recovery boundaries |

Actual memory, CPU and storage requirements must be measured for the selected providers,
workloads and retention settings. Illustrative planning ranges must not replace host preflight
or resource measurement.

## Single-host layout

```text
Single physical host or virtual machine
  +-- Linux operating system and secure administration
  +-- Time, DNS, network and persistent storage
  +-- Standalone bootstrap-critical services
  +-- Lightweight workload orchestrator
  +-- Central provider namespaces
  +-- Area and product namespaces
  +-- Independently retained recovery data
```

Multiple containers or logical cells on one host do not create independent hardware failure
domains. Resource efficiency must not remove host security reserves or bypass provider
requirements.

## Declarative configuration

Platform configuration should describe deployment profile, topology, network domain and enabled
capabilities rather than requiring the implementation details of every provider at the top level.

```yaml
apiVersion: infrastructure.platform/v1alpha1
kind: EnterprisePlatform
metadata:
  name: enterprise-lab
spec:
  deployment:
    profile: minimal
    topology: single-host
  network:
    domain: infra.home.arpa
  cells:
    core: {enabled: true}
    infrastructure-provisioning: {enabled: true}
    trust: {enabled: true}
    identity: {enabled: true}
    service-provisioning: {enabled: true}
    network-security: {enabled: true}
    observability: {enabled: true}
    recovery: {enabled: true}
```

The proposed management command is:

```bash
platformctl bootstrap --config platform.yaml
```

The command is an implementation interface, not a bypass for host trust, cryptographic
initialization or network safety. Bootstrap operations may pause for authorized inputs.

```{graphviz}
:caption: Dependency-driven bootstrap flow
:align: center

digraph bootstrap {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    validate [label="Validate configuration\nand provider support", fillcolor="#E8F4FD"]
    preflight [label="Host, network,\nstorage and resource preflight", fillcolor="#FAD7A0"]
    plan [label="Plan changes,\nconflicts and dependencies", fillcolor="#CCE5FF"]
    foundation [label="Configure host,\nbaseline security and storage", fillcolor="#D9F2D9"]
    trust [label="Establish trusted identity,\nPKI and bootstrap access", fillcolor="#FCE4EC"]
    providers [label="Deploy provider cells\nand integrations", fillcolor="#CCE5FF"]
    verify [label="Verify readiness,\nnetwork, security and recovery", fillcolor="#D9F2D9"]

    validate -> preflight -> plan -> foundation -> trust -> providers -> verify
}
```

## Bootstrap behavior

A bootstrap implementation should:

1. load and validate the desired configuration;
2. resolve providers, capabilities and dependency order;
3. inspect host compatibility, resources and network constraints;
4. identify destructive or protected operations;
5. configure the operating system and foundational services;
6. establish initial trusted identity and credential material securely;
7. reconcile provider configuration once its APIs are available;
8. deploy consumer environments and service allocations;
9. verify readiness and report failures rather than claiming overall success.

Repeated execution must converge toward declared state without reinitializing secrets, trust roots,
persistent data or administrative access. Interrupted operations need durable state, safe retries
and explicit result reporting.

## Go responsibilities

Go is suitable for custom:

* CLI and optional management API;
* configuration validation;
* lifecycle coordination;
* provider SDK integration;
* inventory reconciliation and host enrollment;
* service-broker authorization and allocation;
* FWaaS policy compilation and distribution;
* workload and certificate onboarding;
* structured audit and health aggregation;
* backup and recovery coordination.

Do not write a custom cryptographic engine, directory server, packet filter, container runtime,
DHCP protocol implementation or SIEM engine unless a real requirement cannot be met by an
established implementation.

## Engineering patterns

The custom implementation should use:

* typed configuration and explicit resource identities;
* context cancellation and bounded concurrency;
* provider-specific interfaces behind capability contracts;
* TLS, scoped credentials and least-privilege execution;
* structured logs and operation identifiers;
* idempotent reconciliation and safe state transitions;
* testable provider interfaces;
* integration tests with real provider contracts;
* measured resource budgets and startup behavior.

Useful initial CLI operations include `validate`, `plan`, `bootstrap`, `apply`, `status`,
`doctor`, `upgrade`, `backup`, `restore` and explicit destructive decommission workflows.

## Idempotency and failure boundaries

A bootstrap or apply operation should have a stable resource identity and a clear result for
each unit of work. Re-running the operation after success must produce no duplicate credentials,
leases or policy objects. Re-running after partial failure must resume or report incomplete
work rather than assuming a clean initial state.

Representative failure boundaries include:

* configuration validation before host changes;
* provider planning before destructive reconciliation;
* credential initialization before dependent providers;
* provider readiness before allocation;
* backup and restore prerequisites before mutation;
* decommission confirmation before revocation or deletion.

The implementation should not use an all-or-nothing transaction for operations that providers
cannot roll back automatically. It should persist plan state and operation identifiers so an
operator can determine what happened.

## Go implementation tradeoffs

Go is suitable because typed configuration, explicit concurrency and provider SDK integration
fit this coordination role. It is not inherently safer or more declarative than a shell script
for a host bootstrap.

| Approach | Advantages | Risks |
|---|---|---|
| Shell + configuration management | Fast to use, broad ecosystem | Harder to type, test, retry and coordinate complex APIs |
| Go coordinator | Typed, concurrent, testable provider boundaries | Requires maintenance and disciplined provider abstractions |
| Infrastructure as Code | Declarative persistent infrastructure | Not a replacement for runtime lifecycle or live provider state |
| Full orchestration platform | Strong scheduling and reconciliation | High complexity and resource cost for initial single-host scope |

The custom implementation should remain thin. Provider products own their mature protocol
behavior, while Go coordinates contracts and lifecycle.

## Security and secret handling

The management process needs a privileged bootstrap identity, but it should not read secrets
that an already authorized workload can retrieve directly. Secret material should not be
included in logs, error strings, process arguments or public plan output.

On a shared host, the implementation should define:

* who can execute `platformctl`;
* how configuration files are protected;
* where private keys are stored;
* whether an operator or service owns generated credentials;
* how emergency access is isolated;
* how audit evidence is retained.
