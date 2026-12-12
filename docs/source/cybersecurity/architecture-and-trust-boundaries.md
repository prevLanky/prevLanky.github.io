# Architecture and trust boundaries

An architecture becomes security-relevant when it shows where identity, privilege, data or
control behavior changes. Component boxes alone do not describe trust. A useful view identifies
the actor, its authority, the mechanism crossing a boundary and the evidence available after it
crosses.

## Why boundaries matter

A boundary is not necessarily a physical network. It can exist between:

* a user browser and an application;
* an application and a local or remote database;
* a CI identity and a deployment service;
* an administrator and a workload;
* a tenant and a shared platform;
* a provider and a consumer;
* a trusted build system and an executable artifact;
* a primary service and a recovery plane.

Compromise or misuse on one side should not automatically grant authority on the other side.
That property depends on controls at the boundary, not simply on deployment location.

## Trust should be explicit

For every important crossing, document:

| Question | Example answer |
|---|---|
| Who is requesting? | Human, workload, device or unauthenticated caller |
| How is identity established? | Session, certificate, signed token or network policy |
| What is the target? | Resource, operation, tenant or data classification |
| What authorization decides? | Server policy, RBAC role, ownership or an application rule |
| What data crosses? | Claims, credentials, files, commands or records |
| What is protected in transit? | TLS, application encryption or an out-of-band channel |
| What can fail? | Identity, policy, DNS, network, target or audit service |
| What evidence is retained? | Actor, target, action, result and correlation identifier |

The existence of TLS proves transport protection. It does not prove that the server principal is
the authorized resource, that the client identity is correct or that an operation is permitted.
Certificate verification, authentication and authorization are separate concerns.

## Logical, physical and administrative views

One architecture should not use the same diagram to answer every question.

| View | Question answered | Common mistake |
|---|---|---|
| Logical | Which owners and contracts exist? | Revealing only components, not authority |
| Network | Where can traffic move? | Calling reachability authorization |
| Identity | Who or what is authenticated? | Confusing directory roles with resource permissions |
| Data | Which data moves and under what classification? | Drawing a database arrow without lifecycle or consent |
| Deployment | Which hosts, regions or runtimes execute software? | Assuming the logical trust model matches the host |
| Failure domain | What can fail together? | Calling separate containers independent isolation |
| Administrative | Which identities change configuration or policy? | Giving operators implicit runtime authority |
| Lifecycle | How is a capability created, changed, recovered and retired? | Ending the design at deployment |

Different views are useful because a logical boundary can be implemented in shared hosts,
containers or separated networks. Shared hosts may preserve logical ownership but still share
kernel, storage, power or administration failure domains.

## Centralization decisions

Centralization can improve consistency and accountability, but it increases the blast radius of
the central identity or control service.

**Centralize when**:

* the same identity or policy objective applies across many resources;
* a central team needs visibility and lifecycle responsibility;
* consistency prevents expensive or unsafe local implementation;
* common controls can be tested and measured once;
* the central service has an explicit recovery and degraded-mode path.

**Keep local when**:

* authorization depends on domain-specific resource meaning;
* a central policy engine would require excessive or sensitive data;
* each resource owner must make a context-specific decision;
* local enforcement must continue while a central service is unavailable;
* central coupling would create a single path for every workload to fail.

The common pattern is to centralize identity and governance while keeping resource-specific
authorization close to the resource. This should not mean that every application sends the same
claims or that every central administrator receives the ability to authorize every resource.

## Design a boundary

A boundary should include:

1. **precondition:** identity and environment context;
2. **validation:** syntactic, semantic and permission checks;
3. **policy decision:** server-side authorization;
4. **execution:** narrowly scoped operation;
5. **result:** success, denial or degraded outcome;
6. **evidence:** actor, target, policy version and result;
7. **recovery:** retry, rollback or compensation.

A secure boundary must also handle partial messages, repeated requests, stale policy and
dependency loss. A network allow rule is not a substitute for this sequence.

## Common boundary mistakes

* **Source-IP trust:** an internal address does not prove the identity of a workload or caller.
* **Container trust:** a service in a pod or container is not authorized to every other local
  service.
* **Single gateway authorization:** a proxy authenticates a user but the downstream application
  assumes its own authorization was performed.
* **Client-enforced policy:** the browser or mobile app hides an action but the API accepts it.
* **Shared service accounts:** one identity is used across applications, environments or
  administrative tasks.
* **Central bypass:** emergency paths bypass audit or policy and remain permanent.
* **Logging after mutation:** the application records success only after data is changed, making
  an interrupted action ambiguous.
* **Boundary diagrams only:** the review proves that architecture arrows exist but not the
  implementation or configuration.

## Degradation behavior

Every boundary should specify:

* whether requests continue or are denied;
* whether existing sessions remain valid;
* how new credentials or certificates are handled;
* whether cached policy is accepted and for how long;
* whether writes, reads or administrative changes are separated;
* which alerts and manual checks detect the degraded state;
* how recovered state is reconciled;
* whether the fallback behavior itself creates a bypass.

The safest default is not always fail closed. An availability design may allow read-only access
while denying writes or privilege elevation. The decision must be explicit and threat-reviewed.

## Verification

For each boundary, create tests that demonstrate both positive and negative behavior:

* approved identity and scope are accepted;
* valid identity without permission is denied;
* unknown or malformed identity is rejected;
* stale or revoked identity cannot continue;
* policy changes propagate or fail safely;
* direct bypass paths are blocked;
* repeated requests are not duplicated;
* audit records show the boundary decision;
* dependency loss produces a declared behavior;
* recovery reconciles stale or partial state.

An architecture review should end with a matrix of boundaries, owners, controls and evidence.
