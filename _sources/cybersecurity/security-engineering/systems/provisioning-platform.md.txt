# Infrastructure Provisioning Platform

An infrastructure provisioning platform establishes new devices and makes their configuration
repeatable. It must support servers with or without disks, network devices and constrained IoT
systems without granting every bootstrap target broad management authority.

## Core responsibilities

| Responsibility | Required behavior |
|---|---|
| Discovery | Identify a device and bind it to an approved inventory record |
| Identity | Establish an identity that is unique, scoped and auditable |
| Configuration | Apply a declared and versioned baseline |
| Validation | Verify firmware, OS, network, security and ownership state |
| Activation | Move a tested device into an operational lifecycle |
| Recovery | Rebuild or isolate a partial or failed enrollment |

## Initial boot models

### Disk-backed server

The server stores the OS on local or SAN-attached disk. Provisioning must protect the disk
encryption key, firmware configuration and OS baseline. Rebuild should invalidate stale identity
and remove old machine certificates.

### Diskless or network boot

A device boots a signed network image or iPXE payload and requires its operating state to be
controlled by network location, identity and remote storage. Network boot infrastructure must
prevent unsigned or unexpected images and isolate boot traffic from general applications.

### Switches and network devices

Network device enrollment should establish management reachability, device identity,
configuration baselines and approval. It must not create a second undocumented path around
firewalls or enterprise authentication.

### IoT or constrained devices

Constrained devices need unique identities and bounded capabilities. Provisioning should
support a secure identity store, firmware updates, credential revocation and recovery even if
the device cannot run a full operating-system agent.

## Bootstrap controls

* define an allowlist of approved hardware and device classes;
* bind inventory, owner and network entitlement before production use;
* use signed configuration and controlled provisioning endpoints;
* generate unique machine identity instead of reuse of shared credentials;
* make interrupted provisioning safe to retry;
* expire outstanding enrollment credentials;
* keep provisioning actions and approvals in append-only evidence;
* test recovery after lost network, partial disk write or reboot.

## Provisioning lifecycle

```{graphviz}
:caption: Provisioning lifecycle and re-entry gates
:align: center

digraph provisioning {
  rankdir=LR
  fontname="Helvetica"
  node [shape=box style="rounded,filled" fontname="Helvetica"]
  edge [fontname="Helvetica"]

  discovered [label="Discovered\nidentity unknown", fillcolor="#CCE5FF"]
  bound [label="Inventory-bound\nowner and entitlement", fillcolor="#D7BDE2"]
  enrolled [label="Enrolled\nunique machine identity", fillcolor="#F9E79F"]
  verified [label="Verified\nfirmware, OS and policy", fillcolor="#D9F2D9"]
  active [label="Active\nnormal management", fillcolor="#FAD7A0"]
  quarantined [label="Quarantined\nor recovery-only", fillcolor="#FCE4EC"]

  discovered -> bound [label="approved"]
  bound -> enrolled [label="bootstrap"]
  enrolled -> verified [label="attest"]
  verified -> active [label="activation gate"]
  discovered -> quarantined [label="unknown or denied"]
  enrolled -> quarantined [label="verification failure"]
  verified -> quarantined [label="drift"]
  active -> quarantined [label="incident"]
  quarantine -> bound [label="rebuild"]
}
```

A device should not move from discovered to active in one uncontrolled step. Inventory binding,
identity establishment, attestation and activation are separate decisions that may involve different
approvals.

## Architecture choices

| Decision | Centralized broker | Direct per-device provisioning | Federated enrollment |
|---|---|---|---|
| Coordination | One durable control plane | Repositories or operator tools issue configuration | Regional or domain authorities enroll locally |
| Identity | Service-issued certificates or workload identity | Local enrollment credentials | Federation plus local policy |
| Scalability | Strong, with broker availability dependency | Works for small or disconnected fleets | Strong for independent regions |
| Audit | Central lifecycle and decision evidence | Evidence spread across tools | Requires normalized cross-authority evidence |
| Recovery | Broker rebuild and reissue | Rebuild per tool or device | Regional failover and trust-policy recovery |
| Suitability | Most managed enterprise infrastructure | Labs or isolated low-value fleets | Large multi-domain organizations |

Centralization reduces inconsistent policy but creates a critical dependency. A device should keep
safe recovery behavior and non-production isolation if the provisioning broker is unavailable.

## Identity and enrollment patterns

### Shared credential bootstrap

Shared bootstrap credentials are simple but make replay and revocation difficult. They may be
acceptable only for a short, isolated onboarding window with a strict target allowlist and immediate
rotation. They should never become an ongoing management credential.

### Unique pre-issued identity

Per-device certificates or serial-bound keys support attribution and revocation. Protecting the
private key and binding the public identity to an actual, approved inventory record are essential;
proof of serial ownership is not the same as proof of genuine device identity.

### Hardware-rooted attestation

A TPM or secure element can provide stronger evidence of boot state and private-key possession.
Attestation can help but is not a complete authorization decision. Compare measurements against an
approved trust chain, handle firmware and update transitions deliberately and define behavior for
unsupported or unavailable attestation.

## Threat-model decisions

* **Rogue device:** binding by cryptographic identity alone can enroll an attacker-controlled clone;
  require inventory approval and hardware evidence appropriate to the risk.
* **Malicious image or firmware:** verify signed artifacts and separate build, approval and publication
  authority.
* **Management endpoint exposure:** allow only dedicated provisioning and maintenance paths.
* **Credential replay:** require nonce, expiry or device-bound proof where applicable.
* **Incomplete state:** represent enrollment phases explicitly and do not infer production readiness.
* **Privilege expansion:** separate enrollment authority from later configuration and data-plane access.
* **Supply-chain compromise:** pin approved sources and retain enough provenance to revoke published
  artifacts.

## Failure modes and recovery

| Failure | Required behavior | Recovery |
|---|---|---|
| Inventory record absent | Refuse production entitlement and quarantine | Operator creates or approves the record |
| Partial disk write or reboot | Resume from a resumable state or rebuild | Verify final hash, identity and baseline |
| Lost network | Stop activation or fall back to documented recovery mode | Reconnect and reconcile, not immediately activate |
| Attestation mismatch | Block promotion and retain diagnostics | Review firmware or image, then rebuild or reissue |
| Broker outage | Continue existing devices and block high-risk changes | Restore broker and reconcile drift |
| Compromised bootstrap key | Revoke key, isolate enrollment and reissue identities | Re-enroll affected devices and review inventory |

Recovery procedures should be idempotent. Re-running provisioning must not duplicate certificates,
roles or firewall exceptions and must not change ownership without approval.

## Testing and evidence

Test at least:

* first-time enrollment and repeat enrollment;
* unknown, revoked and unapproved device classes;
* network loss at each provisioning phase;
* reboot and disk corruption;
* firmware or OS update followed by attestation;
* broker outage and partition;
* device credential revocation and reissue;
* promotion to active, deactivation and rebuild.

Evidence should include inventory approval, firmware and OS measurements, image identities,
configuration digest, certificate or key identifier, validation results, operator changes and the
activation decision. Distinguish the currently active baseline from a build-time or unverified
measurement.