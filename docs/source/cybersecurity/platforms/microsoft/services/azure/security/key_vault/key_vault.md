# Azure Key Vault

Azure Key Vault is a managed service for storing secrets, cryptographic keys and certificates.
It reduces secret distribution risk but does not remove the need for access policy, network
control, lifecycle operations and application security.

## Vault object types

| Object | Typical use | Security boundary |
|---|---|---|
| Secret | API credentials, connection secrets and application tokens | Who can read or update the secret |
| Key | Cryptographic operations and customer-managed encryption | Key operations, wrapping, deletion and recovery |
| Certificate | TLS or signing certificate lifecycle | Issuance, private-key protection and renewal |
| Managed HSM | HSM-backed cryptographic key operations | HSM administrator and crypto roles |

## Access and network model

Key Vault authorization can use Azure RBAC for vault and data-plane operations. Legacy access
policies may still exist in environments and should be inventoried before migration or
standardization. Access should be scoped to the identity and operation that actually requires it.

Use a managed identity for Azure-hosted workloads whenever possible. Grant that identity read
access only to the required secret or key operation. If network isolation is required, combine
private endpoints or firewall rules with identity authorization and monitoring.

```{graphviz}
:caption: Key Vault workload access pattern
:align: center

digraph key_vault {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    app [label="Azure-hosted application\nManaged identity", fillcolor="#CCE5FF"]
    entra [label="Microsoft Entra\nAuthenticate workload", fillcolor="#D7BDE2"]
    network [label="VNet and private endpoint\nRestricted network path", fillcolor="#D9F2D9"]
    vault [label="Azure Key Vault\nSecret, key or certificate", fillcolor="#F9E79F"]
    monitor [label="Audit and diagnostic logs\nAccess and lifecycle events", fillcolor="#FAD7A0"]
    rotate [label="Rotation and recovery process\nOwners and test evidence", fillcolor="#FCE4EC"]

    app -> entra [label="token request"]
    entra -> vault [label="authorized data operation"]
    app -> network
    network -> vault
    vault -> app [label="only approved object"]
    vault -> monitor
    rotate -> vault [label="version or revoke"]
}
```

## Operational controls

* Enable soft delete and purge protection where supported and appropriate.
* Separate vault administration from secret-consumption permissions.
* Automate certificate and secret rotation with an owner and expiry alert.
* Use private endpoints or firewall restrictions for sensitive production vaults.
* Disable public network access only after testing application and deployment paths.
* Send diagnostic logs to a restricted, monitored destination.
* Alert on access by unexpected identities, regions or applications.
* Test backup and recovery for the workload that depends on the vault.

## Threat model

Key Vault reduces the consequences of plaintext credential storage, but it does not prevent a
compromised application identity from requesting secrets or keys that are authorized for that
identity. The main controls are identity separation, operation scope, network path, object access,
rotation and audit.

Managed HSM provides HSM-backed key protection and separate administrative roles. Standard Key
Vault is appropriate for many secret and certificate workflows; Managed HSM should be considered
where HSM governance or compliance requirements are explicit. Microsoft-backed availability does
not remove customer responsibility for backup and recovery testing.

## Common mistakes

* Granting a broad Key Vault Secrets Officer role to application workloads.
* Keeping public network access enabled after private connectivity is implemented.
* Using one vault and identity for development and production.
* Reading secrets only into environment variables while omitting file or memory handling controls.
* Letting rotation update a vault without updating consumers or compatibility windows.
* Treating soft delete as a substitute for backup, replication or recovery procedures.
* Retaining diagnostic logs only in the vault's default operational view.

## Verification

Test both positive and negative authorization paths: permitted identity and operation succeed;
the application cannot read or update an unrelated object; an unexpected identity or network
source is denied; and private DNS resolves as designed. For rotation, verify an old credential is
no longer usable after the agreed overlap period and restore a failed workload from a documented
process.

Reference:

* [What is Azure Key Vault?](https://learn.microsoft.com/en-us/azure/key-vault/general/basic-concepts)