# IAM Platform

IAM is a durable Central Platform provider capability responsible for directory, human
authentication, machine identity, workload identity, federation and authorization policy.

## Initial implementation priorities

1. Define an authoritative identity source and controlled role mappings.
2. Separate human, machine and workload identities.
3. Use least-privilege, group-based access for users and service accounts.
4. Preserve independent emergency administrative access.
5. Revoke offboarded and retired identities while preserving required audit records.
6. Test cross-Area denial, privilege escalation and enrollment failures.

## Relationship to the architecture

IAM consumes foundational name resolution and time synchronization. It provides identity
and authorization to the Trust, Infrastructure Provisioning, FWaaS, SOC, observability,
delivery and consumer-cell capabilities.
