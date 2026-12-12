# Seed and management server

A seed or management server is a tightly controlled bootstrap point used to establish the first
services in an infrastructure. It may provide provisioning configuration, boot media, keys,
repository access, initial certificates or deployment credentials.

It is high-value temporary infrastructure because it may have both reachability and privileged
credentials that do not exist anywhere else.

## Required characteristics

* a minimal, reproducible base image;
* controlled network ingress and no general-user access;
* short-lived or tightly scoped bootstrap credentials;
* explicit connection to the system of record for configuration and inventory;
* immutable or append-only audit records;
* a documented shutdown or credential-revocation process;
* tested transfer of authority to normal management services.

The seed server should not remain the permanent source of truth merely because it bootstrapped
the platform. Enrollment, inventory and policy authority must move to owned durable components
with recoverable state.

## Bootstrap sequence

1. Establish an isolated management network and approved image.
2. Install only provisioning dependencies and monitoring.
3. Provide bootstrap identity or one-time credentials through a protected channel.
4. Register and inventory the target.
5. Provision the durable platform and management plane.
6. Verify secure management, logs and recovery.
7. Rotate bootstrap credentials and revoke temporary access.
8. Remove or isolate the seed server according to policy.

The most important acceptance test is whether a planned reboot or removal of the seed server
leaves normal operations and recovery paths functional.

## Architecture and trust boundaries

```{graphviz}
:caption: Seed-server authority and handoff
:align: center

digraph seed_server {
  rankdir=LR
  fontname="Helvetica"

  node [shape=box style="rounded,filled" fontname="Helvetica"]
  edge [fontname="Helvetica"]

  operators [label="Authorized operators", fillcolor="#CCE5FF"]
  seed [label="Seed server\nMinimal image\nTemporary authority", fillcolor="#FAD7A0"]
  records [label="System of record\nInventory and approved policy", fillcolor="#D7BDE2"]
  target [label="Target devices\nInitial identity and baseline", fillcolor="#D9F2D9"]
  platform [label="Durable management\nIdentity and configuration", fillcolor="#FCE4EC"]

  operators -> seed [label="MFA and approval"]
  records -> seed [label="Read approved state"]
  seed -> target [label="One-time bootstrap"]
  seed -> platform [label="Enroll or delegate"]
  target -> platform [label="Normal management"]
  platform -> records [label="Inventory and evidence"]
}
```

The seed server is an authority bridge, not a permanent administrator. It should receive only the
configuration and credentials needed for a bounded enrollment operation. After handoff, it must lose
network reachability or credentials unless a separately approved lifecycle requires it.

## Alternatives

| Approach | Advantages | Disadvantages | Best use |
|---|---|---|---|
| Dedicated seed appliance | Strong isolation and controlled image | Scheduling, lifecycle and spare capacity cost | Sensitive or disconnected environments |
| Temporary infrastructure VM | Fast to create, auditable and recoverable | Hypervisor or tenant compromise may affect bootstrap | Standard internal data centers |
| Hardware-assisted provisioning | Root of trust and direct attestation | Device integration and certificate lifecycle complexity | High-assurance bare metal |
| Existing management plane | Fewer components and no authority transfer | Unclear blast radius and persistent privileged path | Low-risk, already isolated networks |
| Operator-managed network boot | Useful for diskless and recovery scenarios | DHCP, PXE and firmware dependencies expand attack surface | Lab or controlled infrastructure |

Choose a dedicated or hardware-rooted bootstrap where the initial trust decision protects a larger
fleet. Choose an existing management plane only when it is demonstrably isolated and cannot provide
an attacker with a broad lateral-movement path.

## Threat-model decisions

* **Unauthorized bootstrapping:** require unique, expiring credentials and bind them to an approved
  inventory record.
* **Rogue target:** authenticate the target before assigning identity or production configuration.
* **Seed compromise:** limit credentials, network access and the duration of the server; publish
  revocation and rebuild procedures.
* **Configuration tampering:** sign or hash configuration, verify base images and compare against the
  system of record.
* **Credential leakage:** never place reusable credentials in logs, shell history, images or service
  URLs.
* **Persistent dependency:** no target should require the seed server after successful enrollment.
* **Unsafe rerun:** token replay and partial provisioning must not reauthorize stale devices or grant
  privileges twice.

## Bootstrap identity and credentials

Prefer short-lived, mutually authenticated bootstrap channels. One-time enrollment tokens are useful
only when the server binds them to a target, purpose and expiry and invalidates them after use or
attempt limit. Device identity should not be reusable solely because it is visible on a local network.

If offline operation is required, record the authorization for the offline interval and rotate or
revalidate credentials when connectivity returns. “Air gap” does not replace provenance, integrity
or credential lifecycle controls.

## Failure modes and recovery

| Failure | Safe behavior | Recovery evidence |
|---|---|---|
| Target is unavailable halfway through enrollment | Leave target non-operating or recovery-only; do not mark it active | Partial-state record and retry or rebuild run |
| Enrollment credential expires | Reject replay and require approved reissue | Audit event, new credential identifier and successful re-enrollment |
| Network partition | Queue only bounded, resumable work; do not widen network access | Retry log and target state reconciliation |
| Seed server is compromised | Revoke bootstrap credentials, isolate the server and reissue target credentials | Incident timeline, inventory diff and revocation confirmation |
| Configuration source conflicts | Stop promotion and preserve the last-known approved state | Source, digest and approval conflict record |
| Seed server is unavailable | Durable platform continues normal operations | Demonstrated operation with seed shutdown |

The recovery runbook should name who can revoke authority, how inventory is reconciled and how
affected targets are re-enrolled. Rebuilding the seed is not enough if target enrollment has partially
advanced or old certificates remain valid.

## Testing and evidence

Minimum tests include:

* approved and unapproved device enrollment;
* replay of an expired or already-used token;
* interrupted provisioning followed by safe retry;
* loss of seed connectivity during transfer;
* shutdown and removal of the seed after target enrollment;
* identity and privilege verification on the first normal-management login;
* credential revocation and fleet-wide certificate or key rollover;
* comparison of deployed state with the signed inventory baseline.

Evidence should include the approved device record, target identity, configuration digest, operator
approval, bootstrap credential identifier, audit stream and handoff verification. Preserve
implementation evidence only in environments that require a useful historical record; do not publish
secret values or private keys.

## Common pitfalls

* Leaving SSH, web administration or console access broadly reachable.
* Creating a reusable “master” bootstrap credential for convenience.
* Basing trust on MAC address, IP address or default hardware serial.
* Marking a target production-ready before management-plane validation.
* Keeping temporary seed credentials in scripts or backups.
* No procedure for a partially enrolled target.
* Treating successful target boot as successful security enrollment.
