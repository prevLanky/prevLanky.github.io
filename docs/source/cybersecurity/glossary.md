# Security glossary

This glossary defines terms used across the platform and security-engineering sections.
Where a vendor uses a different product meaning, distinguish the general concept from the
vendor implementation.

## A

**Asset**  
Anything of value to be protected: a user, identity, system, data set, service or operational
capability.

**Attack surface**  
The network, identity, interface and dependency paths through which a system can be reached or
abused.

**Authentication**  
Evidence used to establish who or what is making a request. Authentication does not determine
which operations the identity may perform.

**Authorization**  
The decision that permits or denies an authenticated identity to perform an operation on a
resource.

**Audit evidence**  
Records that show a security-relevant event, change or decision sufficiently to establish actor,
action, time and outcome.

## B

**Blast radius**  
The maximum scope affected if a component, identity or control is compromised or fails.

**Business continuity**  
Keeping priority operations available or rapidly restarting them during disruption.

**Break-glass access**  
Emergency privileged access held for a limited and monitored failure mode. It should be
auditable and rotateable.

## C

**Control**  
A mechanism or process that prevents, detects, reduces or recovers from a security risk.

**Confidentiality**  
Limiting unauthorized disclosure of data or information.

**Credential**  
Evidence used to prove or exercise an identity, such as a password, key, certificate or token.

**Compensating control**  
A control that reduces risk while a primary control is unavailable or unsuitable.

**CSPM**  
Cloud security posture management: continuous assessment of cloud configuration and policy
against a security baseline.

## D

**Data classification**  
A policy for labeling data by sensitivity and required handling, retention or disclosure controls.

**Defense in depth**  
Using independent controls across layers so compromise of one layer does not automatically
compromise the entire system.

**Disaster recovery**  
Restoring systems and data after a major failure or loss. It includes recovery order, validation,
identity and credentials.

**Deny by default**  
A starting policy that permits only explicitly approved identities or flows.

## E

**Endpoint detection and response (EDR)**  
Security telemetry and investigation capabilities for endpoint devices.

**Entitlement**  
A granted permission or service allocation that may be reviewed and revoked.

**Exception**  
A documented departure from a standard or policy, including scope, reason, owner and expiry.

## F

**Federation**  
Trust relationships that allow an identity accepted by one system to be used in another system.

**Fail closed**  
A failure mode that denies access or unsafe operation instead of continuing without a required
control.

**Fail open**  
A failure mode that continues operation despite a control or dependency being unavailable.
This may be appropriate for low-risk data but is not generally suitable for authorization or
security-critical decisions.

## I

**Identity**  
A security principal representing a person, workload, service, device or other actor.

**Identity lifecycle**  
Creation, verification, authorization, change, suspension and deletion or revocation of identity.

**Integrity**  
Protecting data or behavior from unauthorized or unintended modification.

**Ingress**  
Network traffic entering a security or application boundary.

**Isolation**  
Reducing unintended shared access or influence between workloads, tenants or trust zones.

## J

**JIT access**  
Just-in-time privileged access granted for a short approved period instead of retained broadly.

**JIT provisioning**  
Creating an application or target-system account when identity is first authenticated. It does
not replace complete joiner-mover-leaver lifecycle management.

## L

**Least privilege**  
Granting the minimum permission needed for an operation for the shortest practical duration.

**Logging**  
Recording application or system events. Security logging requires integrity, scope and operational
handling.

## M

**Managed identity**  
An automatically managed identity for an Azure-hosted service or workload.

**MTD / MTTD**  
Mean time to detect. Use against a specific incident class and compare it with meaningful
incident outcomes.

**MTTR**  
Mean time to respond or recover. The definition must state whether it includes detection,
containment, eradication or full restoration.

## P

**PAM**  
Privileged access management: controls for elevating, approving and recording privileged operations.

**Private endpoint**  
A private network address used to reach a supported PaaS service instead of an internet or public
service endpoint.

**Provenance**  
Evidence about an artifact's origin, build process and chain of custody.

**RBAC**  
Role-based access control: authorization based on assigned roles and their allowed permissions.

**Residual risk**  
Risk remaining after existing controls are applied.

**RTO**  
Recovery time objective: target time for restoring an affected capability.

**RPO**  
Recovery point objective: maximum acceptable data-loss interval.

## S

**Security principal**  
An identity to which permissions or roles can be assigned.

**SBOM**  
A software bill of materials describing components in an application or artifact.

**SIEM**  
A security information and event management platform for collecting, correlating and investigating
security telemetry.

**SOAR**  
Security orchestration, automation and response: workflows that coordinate security actions or
automate approved response.

**STRIDE**  
A threat-model prompt for spoofing, tampering, repudiation, information disclosure, denial of
service and elevation of privilege.

**Supply chain**  
The sources, build systems, dependencies and promotion paths that produce a deployed artifact.

## T

**TEE**  
A trusted execution environment that isolates code and data from parts of the underlying host
while processing it.

**Threat**  
A possible source or path of harm against an asset.

**Threat model**  
A structured description of protected assets, trust boundaries, abuse paths, controls and
assumptions.

**Trust boundary**  
The boundary where identity, privilege or control behavior changes.

## Z

**Zero trust**  
A design approach that explicitly verifies context and grants least privilege rather than
assuming a network zone or source is trusted. It is not a product, perimeter removal or a
guarantee against compromise.
