# Azure Virtual Machines

Azure Virtual Machines provide infrastructure-level compute with control over the guest OS,
runtime and application stack. They are appropriate when operating-system requirements or
legacy compatibility are more important than the reduced management of a platform service.

## Core components

A VM deployment commonly includes:

* a virtual network and network interface;
* a network security group;
* an OS disk and optional data disks;
* a virtual machine identity;
* extensions and configuration tools;
* recovery, backup and update processes;
* logging and monitoring agents or integrations.

The VM owner is still responsible for guest patching, endpoint protection, local configuration,
application dependencies and data handling.

## Architecture and trust boundaries

The Azure host and control plane sit below the guest OS, while the workload sits above it. This
is a useful but incomplete model: disks, snapshots, backups and VM extensions have separate
identity and recovery paths. Trusted Launch can help verify VM boot integrity where supported,
but it does not patch the guest or authorize application traffic.

Administrative access should be designed as a separate path from application traffic. Bastion,
private endpoints or a controlled jump host reduce public exposure, while Entra authorization,
local administrator rotation and OS audit logs constrain and record the action. Direct SSH or
RDP exposure should be a documented exception rather than the default.

## Security baseline

| Area | Recommended baseline |
|---|---|
| Identity | Use Entra, SSH keys or managed credentials; separate administrative identities |
| Network | Remove public management ports; use JIT, bastion or private connectivity |
| OS | Enable Trusted Launch, secure boot and vTPM where supported |
| Patching | Define update rings and patch-compliance evidence |
| Secrets | Use Key Vault and managed identity; prohibit reusable local passwords |
| Storage | Encrypt disks, restrict snapshot access and protect backup recovery points |
| Runtime | Deploy endpoint protection and vulnerability scanning |
| Operations | Centralize logs, alert on deviations and test rebuild or restore |

## Secure access pattern

Administrative access should reach a private management endpoint through a controlled path.
Direct internet exposure of SSH or RDP should be treated as exceptional and temporary. If
just-in-time access is used, evaluate who can request elevation, for how long, from where and
with which audit trail.

## Common mistakes

* Assigning a subscription-wide role for one application or VM.
* Exposing management ports through public IPs or broad NSG rules.
* Reusing a local administrator password, SSH key or extension credential.
* Storing secrets in VM metadata, scripts or image customizations.
* Encrypting disks but omitting access control and recovery protection for snapshots and backups.
* Assuming Defender or a vulnerability scan proves patch compliance.
* Replacing a VM without checking whether ephemeral identity, volume or application state is lost.

## Failure modes and verification

VM security can fail without obvious Azure resource failure. Common checks include loss of an
update agent, stale DNS or route changes, an identity token outage, an NSG rule that permits only
one direction, and a backup that cannot be restored. Verify the guest OS reports to the endpoint
and patch systems, test Just-In-Time or bastion access from the approved network, and perform a
documented restore into an isolated environment.

After a configuration change, confirm evidence for boot integrity, disk encryption, OS patch state,
endpoint health, administrative sign-in, disk and snapshot access, network reachability and backup
recoverability. Use a test VM or maintenance window to verify that reboot, deallocation and restore
paths do not expose credentials or disable monitoring.

```{graphviz}
:caption: Azure VM trust boundaries
:align: center

digraph azure_vm {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    admin [label="Administrator\nApproved identity", fillcolor="#CCE5FF"]
    bastion [label="Private access or bastion\nShort-lived management path", fillcolor="#D7BDE2"]
    vm [label="Virtual machine\nGuest OS and application", fillcolor="#D9F2D9"]
    data [label="Disk, snapshot and backup\nProtected data plane", fillcolor="#FAD7A0"]
    entra [label="Entra identity\nAuthentication and role", fillcolor="#F9E79F"]
    defender [label="Defender for Cloud / Endpoint\nPosture, alerts and vulnerabilities", fillcolor="#FCE4EC"]
    logs [label="Logs and audit evidence", fillcolor="#F2F2F2"]

    admin -> entra
    entra -> bastion
    bastion -> vm [label="administrative session"]
    vm -> data
    vm -> defender [label="security telemetry"]
    defender -> logs
    vm -> logs
}
```

References:

* [Azure Virtual Machines overview](https://learn.microsoft.com/en-us/azure/virtual-machines/overview)
* [Trusted Launch for Azure VMs](https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch)
