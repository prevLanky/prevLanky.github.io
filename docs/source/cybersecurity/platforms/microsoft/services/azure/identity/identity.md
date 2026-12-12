# Microsoft Entra ID

Microsoft Entra ID is Microsoft's cloud identity and access service. It provides authentication,
directory, application access, identity protection, Conditional Access and lifecycle capabilities
for users and workload identities. Its primary role is to establish an identity and relevant
security context before a resource authorizes an action.

## Identity types

| Identity | Typical owner | Example use |
|---|---|---|
| User | A person | Interactive sign-in and delegated application access |
| Workload identity | An application or service | Service-to-service authentication |
| Managed identity | An Azure-hosted resource | Passwordless access to supported Azure services |
| Service principal | An application registration | Scoped API and Azure Resource Manager access |
| Device | A registered or managed endpoint | Device-based access and Conditional Access |
| Guest/external | A user in another organization | Collaboration with constrained tenant access |

## Core controls

* **Authentication:** passwordless, MFA, federation, certificate and workload authentication.
* **Conditional Access:** require MFA, compliant devices or trusted locations for defined risk.
* **Authorization:** assign directory roles and Azure RBAC roles only to the required scope.
* **Identity governance:** joiner, mover and leaver processes; access reviews and entitlement
  management.
* **Privileged access:** separate privileged identities, use phishing-resistant MFA and
  just-in-time elevation where appropriate.
* **Monitoring:** correlate sign-in, audit, risk and provisioning logs with application logs.

Authentication establishes who is present. Authorization determines what that identity may do.
Those decisions belong to different systems: Entra authenticates and supplies claims or tokens,
while applications and resource owners enforce permissions.

## Managed identity pattern

Use a managed identity for Azure-hosted applications instead of storing an application secret.
The identity should be assigned only to the required Azure resource and the minimum roles needed
by the workload. Network restrictions and audit logs remain necessary even if authentication is
passwordless.

```{graphviz}
:caption: Entra identity and workload authorization
:align: center

digraph entra_identity {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    user [label="User or workload", fillcolor="#CCE5FF"]
    entra [label="Microsoft Entra ID\nAuthentication and token issuance", fillcolor="#D7BDE2"]
    policy [label="Conditional Access\nRisk, device and MFA policy", fillcolor="#F9E79F"]
    rbac [label="Azure RBAC or app authorization\nScope and role evaluation", fillcolor="#D5F5E3"]
    resource [label="Protected Azure or application resource", fillcolor="#F2F2F2"]
    evidence [label="Sign-in, audit and access logs", fillcolor="#FAD7A0"]

    user -> entra
    entra -> policy
    policy -> rbac
    rbac -> resource [label="authorized operation"]
    entra -> evidence
    rbac -> evidence
    resource -> evidence
}
```

## Common failure modes

* Entra tenant or MFA outage disrupts authentication without necessarily stopping existing
  sessions.
* Over-broad directory or Azure role assignments remain valid outside their original purpose.
* Guest, service and emergency identities receive insufficient lifecycle or review controls.
* Conditional Access policies are broad, untested or bypassed by legacy authentication.
* Application permissions and delegated permissions are confused during design or review.
* Log forwarding stops while identities continue to operate.

## Decision and verification guidance

| Control | Design question | Verification |
|---|---|---|
| MFA / passwordless | Is every privileged and external sign-in covered? | Test sign-in policy against a pilot identity and break-glass process. |
| Conditional Access | Are risk, device and location conditions explicit and enforceable? | Review reports and test expected allow/deny paths in a controlled tenant. |
| Azure RBAC | Does the role assignment match the resource and operation? | Enumerate effective assignments and remove unused or broad grants. |
| Managed identity | Is there a separate identity for each workload trust boundary? | Attempt denied operations and inspect audit/identity logs. |
| Privileged access | Are elevation and emergency identities separate and reviewed? | Rehearse JIT elevation, MFA and break-glass recovery. |
| Lifecycle | Is joiner/mover/leaver behavior automatic and reconciled? | Compare directory, application and resource access after a test lifecycle event. |

Do not treat an MFA prompt or an Azure role assignment as application authorization. The
application or resource still must validate the token audience, issuer, claims or resource scope
for each operation.

References:

* [Microsoft Entra ID documentation](https://learn.microsoft.com/en-us/entra/identity/)
* [Managed identities for Azure resources](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview)
* [Conditional Access overview](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview)