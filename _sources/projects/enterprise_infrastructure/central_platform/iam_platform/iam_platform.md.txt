# IAM Platform

IAM is a durable Central Platform provider capability responsible for directory, human
authentication, machine identity, workload identity, federation and authorization policy.

## Identity classes

The platform should not treat every identity as an employee account:

| Identity class | Typical owner | Primary concern |
|---|---|---|
| Human | User or HR lifecycle | Authentication, roles, MFA, joiner/mover/leaver |
| Machine | Host or infrastructure owner | Enrollment, attestation and revocation |
| Workload | Product or platform owner | Short-lived credentials and service authorization |
| Automation | Change or platform owner | Bounded privileged actions and auditable service accounts |
| Emergency | Central security owner | Break-glass access with independent recovery controls |

Shared service accounts and static tokens should be exceptions. A credential with broad
power is an identity boundary, not merely a configuration value.

## Initial implementation priorities

1. Define an authoritative identity source and controlled role mappings.
2. Separate human, machine and workload identities.
3. Use least-privilege, group-based access for users and service accounts.
4. Preserve independent emergency administrative access.
5. Revoke offboarded and retired identities while preserving required audit records.
6. Test cross-Area denial, privilege escalation and enrollment failures.

## Candidate implementation

One coherent Linux identity pattern is FreeIPA for directory and host identity, Samba AD
for Windows-compatible Active Directory requirements, and Keycloak or another federation
provider for application, protocol and external identity integration. These tools have
different roles and should not be presented as interchangeable.

Selection should account for:

* Linux-only versus Windows-compatible requirements;
* directory protocol and federation support;
* supported operating systems and versions;
* certificate and host-identity integration;
* group and role mapping semantics;
* emergency access;
* backup and restore;
* licensing and support boundaries.

Avoid creating a second "shadow IAM" inside every custom platform service. Custom software
should consume verified identities, policy decisions and revocation state through stable
interfaces rather than maintaining duplicate passwords or entitlement tables.

## Authentication and authorization

Authentication proves or establishes an identity. Authorization decides whether that identity
may perform an operation on a scoped resource. Network location, DHCP lease or membership
of an orchestration namespace is not authorization by itself.

Policy should distinguish:

* resource owner and namespace;
* Area and environment;
* read and write operations;
* privileged administration;
* machine enrollment;
* cross-Area service access;
* temporary and permanent exceptions.

Prefer narrowly scoped groups and attributes that can be tested as policy inputs. Document
default-deny behavior and ensure that policy evaluation remains safe during provider
degradation.

## Joiner, mover and leaver lifecycle

Human and workload identities should have a defined lifecycle:

```text
Create request
  -> authoritative source or sponsor
  -> identity and MFA setup
  -> scoped role assignment
  -> periodic review
  -> role or sponsor change
  -> offboarding or retirement
  -> credential and session revocation
  -> retained audit evidence
```

Host and workload identities need equivalent enrollment and retirement. An approved host
record must not remain capable of requesting credentials after decommissioning.

## Federation

Federation should declare which provider is authoritative for:

* human or organizational identifiers;
* attributes used in authorization;
* session lifetime and reauthentication;
* MFA or assurance level;
* claim or group mapping;
* logout and session revocation;
* account linking and collision handling.

A mapped external group should not be interpreted as an internal privileged role without
an explicit, reviewed policy mapping.

## Trust and revocation

IAM and the Trust provider are related but not identical. IAM establishes identity and
policy. The Trust provider issues secrets, certificates and short-lived credentials. The
lifecycle should support:

* credential issuance;
* renewal and rotation;
* expiration;
* explicit revocation;
* certificate and token validation;
* emergency replacement;
* audit of issuance and privileged use.

Revocation propagation may be asynchronous. A service must define whether it rejects
credentials immediately, validates against the issuer or provider, or permits a bounded
cache and how quickly state converges.

## Common pitfalls

* a local administrator account becomes the only real recovery path;
* a user, host and workload share the same credential;
* name or MAC address is treated as identity;
* directory groups are directly reused without an authorization review;
* federated claims are trusted without issuer, audience and signature validation;
* privileged automation has persistent broad credentials;
* offboarding disables the account but leaves active sessions or tokens;
* recovered systems reuse old identity state or trust roots;
* IAM is tested only by successful login, not denied and cross-Area requests.

## Verification

The IAM qualification scope should demonstrate:

* positive authentication for supported user, host and workload classes;
* denied authentication and authorization attempts;
* cross-Area and cross-environment access denial;
* least-privilege role behavior;
* MFA or alternative assurance where declared;
* joiner, mover and leaver behavior;
* session, credential and certificate revocation;
* independent emergency access;
* restore from backup;
* audit evidence and retention;
* provider and identity-source outage behavior.

No successful login is sufficient evidence that a system is correctly partitioned or
production-ready.

## Relationship to the architecture

IAM consumes foundational name resolution and time synchronization. It provides identity
and authorization to the Trust, Infrastructure Provisioning, FWaaS, SOC, observability,
delivery and consumer-cell capabilities.

## Authoritative references

* [NIST SP 800-63-3 Digital Identity Guidelines](https://pages.nist.gov/800-63-3/)
* [NIST SP 800-53 Rev. 5 identity and access control families](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
* [OAuth 2.0 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749)
* [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html)
