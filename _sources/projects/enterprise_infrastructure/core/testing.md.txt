# Testing and operational qualification

A running container is not sufficient evidence that a Platform Cell capability works.
Qualification should exercise the service contract, security boundary, failure behavior,
resource footprint and recovery process from an accountable starting state.

## Qualification principles

* Test declared behavior rather than only successful installation.
* Attempt denied and cross-boundary operations, not only normal flows.
* Use isolated environments for unsafe or destructive scenarios.
* Separate operational availability from security and compliance claims.
* Record actual commands, observations and versions with test evidence.
* Measure idle and peak consumption rather than relying on installation estimates.
* Preserve secrets and private keys outside test output and public documentation.

## Required evidence

| Area | Evidence |
|---|---|
| Installation | A clean supported host reproduces the selected profile from controlled inputs |
| Idempotency | Repeated operations preserve valid state and do not reset secrets or trust |
| Enrollment | Unauthorized devices and workloads cannot obtain identities or entitlements |
| Network security | Allowed flows succeed; denied flows fail; policy remains safe after outages |
| Secrets and PKI | Scoped access, expiration, rotation, revocation and restore are demonstrated |
| IAM | Authentication, group mapping, privilege and offboarding behave correctly |
| Isolation | Network paths, quotas and shared-host limitations are documented and tested |
| Service allocation | Requests are authorized, bounded, attributable and safe to retry |
| Observability | Representative outages and resource exhaustion create actionable alerts |
| SOC | Synthetic security events produce expected detection and controlled response |
| Archiving | Evidence is retrievable, integrity-verifiable and covered by retention policy |
| Recovery | Backups restore consistent service data and protected trust material |
| Supply chain | Versions are pinned and disallowed artifacts cannot enter controlled environments |
| Resource footprint | Actual peak and idle use fit the selected profile with operational headroom |
| Upgrade | Supported transitions preserve contracts and provide documented recovery |

```{graphviz}
:caption: Platform capability qualification loop
:align: center

digraph qualification {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    scope [label="Define scope,\nowner and acceptance criteria", fillcolor="#E8F4FD"]
    deploy [label="Deploy declared\nprofile and configuration", fillcolor="#CCE5FF"]
    positive [label="Test approved\nfunctional behavior", fillcolor="#D9F2D9"]
    negative [label="Test denial,\nbypass and failure behavior", fillcolor="#FCE4EC"]
    measure [label="Measure resource use,\nlatency and recovery", fillcolor="#FAD7A0"]
    evidence [label="Record result,\nresidual risk and owner", fillcolor="#F2F2F2"]

    scope -> deploy -> positive -> negative -> measure -> evidence
    evidence -> scope [label="correct or improve"]
}
```

## Failure and interruption exercises

The test plan should include management-service outages and degraded dependencies:

* unavailable identity and trust providers;
* expired or revoked credentials;
* failed policy updates;
* disk exhaustion and storage latency;
* interrupted provisioning and partially applied operations;
* host reboot;
* restore after simulated host loss;
* failed build or artifact promotion;
* exhausted resource quotas;
* security telemetry or alert transport interruption.

For each scenario record what continues, what degrades and what must fail closed. Existing
workloads may continue while credentials remain valid, but the platform must not falsely report
that credential issuance or new authorization remains available during an outage.

## Resource qualification

Resource checks should cover:

* host idle RAM, CPU and disk use;
* startup and peak memory by provider;
* disk growth and retention behavior;
* service startup time;
* build concurrency;
* alert and metric collection overhead;
* backup and restore storage requirements;
* available headroom for maintenance and temporary failures.

The selected hardware profile should fail preflight or be marked unqualified when the measured
footprint leaves an unsafe reserve. Resource efficiency is a permanent design requirement rather
than a temporary laboratory compromise.

## Upgrade and patch qualification

Every supported provider transition should record:

* source and target versions;
* backup and rollback prerequisites;
* compatibility checks;
* restart or failover behavior;
* data migration needs;
* post-change functional tests;
* post-change security and monitoring checks;
* residual technical debt or unsupported state.

Overdue patches should trigger escalation or an explicit, time-bounded risk decision. A missing
scanner finding is not proof that the platform is free of vulnerabilities or that all assets are
covered.

## Federated Area acceptance exercise

A public reference exercise can demonstrate the complete operating model with two example Areas:

1. Define business objectives, data classification, ownership and the threat model.
2. Bootstrap the Central Platform from a declared profile.
3. Establish trusted initial access and baseline controls.
4. Create durable Area Platform cells with scoped entitlements and quotas.
5. Verify cross-Area access denial.
6. Provision a product cell and obtain scoped credentials from the Trust provider.
7. Deploy an approved artifact and confirm monitoring and audit coverage.
8. Create a temporary preview or Lab cell with expiry and restricted network access.
9. Verify that a disallowed artifact cannot pass the controlled delivery path.
10. Rotate credentials and change an authoritative common policy.
11. Patch or safely degrade a component and demonstrate recovery.
12. Retire the temporary cell and an authorized test product cell.
13. Verify allocation release, credential revocation and required data retention.
14. Record resource use, incidents, evidence and unresolved risks.

```{graphviz}
:caption: Federated Area acceptance exercise
:align: center

digraph acceptance {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    scope [label="1. Define Area,\nproduct and risk scope", fillcolor="#E8F4FD"]
    central [label="2. Bootstrap\nCentral Platform", fillcolor="#CCE5FF"]
    areas [label="3. Create scoped\nArea Platforms", fillcolor="#D9F2D9"]
    product [label="4. Provision product\nand environment cells", fillcolor="#FAD7A0"]
    operation [label="5. Deploy, monitor,\nrotate and patch", fillcolor="#FCE4EC"]
    lab [label="6. Exercise bounded\nLab or preview", fillcolor="#E8F4FD"]
    retire [label="7. Retire, revoke,\nretain and verify", fillcolor="#F2F2F2"]

    scope -> central -> areas -> product -> operation -> lab -> retire
    areas -> lab [label="scoped experiment"]
}
```

## Production-readiness boundary

Before claiming enterprise production readiness, define:

* service objectives and recovery targets;
* data-loss and downtime acceptance;
* privacy and telemetry retention;
* ownership and on-call authority;
* provider support and licensing;
* independent failure domains;
* patch and emergency change processes;
* restoration and continuity evidence.

A successful single-host laboratory deployment demonstrates the operating model and selected
mechanisms. It does not establish high availability or regulatory compliance.
