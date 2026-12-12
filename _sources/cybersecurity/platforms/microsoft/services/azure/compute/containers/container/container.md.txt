# Containers

A container packages application code and dependencies into an executable unit. It improves
deployment consistency, but it does not by itself isolate applications from the host, supply
chain or Kubernetes control plane.

## Container security lifecycle

| Phase | Security objective | Evidence |
|---|---|---|
| Build | Reproducible, minimal and signed builds | Source commit, pinned dependencies, SBOM, build log |
| Supply chain | Trusted base images and approved artifacts | Registry policy, signature, provenance and vulnerability result |
| Distribution | Protected registry and controlled promotion | Access policy, immutable tags and environment promotion |
| Deployment | Least privilege and explicit workload configuration | Manifest, RBAC, network policy and admission result |
| Runtime | Prevent drift and detect suspicious behavior | Runtime policy, process, network and security telemetry |
| Retirement | Remove unused images and revoke exposed credentials | Registry cleanup and incident review |

## Baseline controls

* Use minimal, pinned and regularly rebuilt base images.
* Do not run application processes as root unless the workload genuinely requires it.
* Mount only required volumes and use read-only root filesystems where practical.
* Drop unnecessary Linux capabilities and disable privilege escalation.
* Scan images and operating-system packages in CI and at registry admission.
* Sign images or create verifiable provenance for regulated deployments.
* Keep application secrets out of Dockerfiles and image layers.
* Use managed identities or workload identity instead of static cloud credentials.
* Restrict registry write access and separate build, promotion and runtime identities.
* Record the difference between cluster policy, admission policy and enforcement coverage.

## Container Apps and Kubernetes

Azure Container Apps reduces Kubernetes operational responsibility and is suitable for
microservices, API endpoints, event-driven jobs and background processing. AKS is appropriate
when Kubernetes API access, custom controllers or ecosystem-specific operation is required.

Both require application identity, image trust, network boundaries, secrets, observability and
runtime review. Choosing a managed platform does not remove the workload and identity control
plane.

Reference:

* [Azure Container Apps overview](https://learn.microsoft.com/en-us/azure/container-apps/overview)

## Threat model

Container isolation limits the blast radius of a process, but it is not a hypervisor boundary.
The architecture should identify which components are trusted:

| Trust boundary | Example threat | Primary mitigation |
|---|---|---|
| Source and build | Compromised dependencies or injected build artifacts | Pinned sources, isolated builds, SBOM and provenance |
| Registry | Unauthorized image push or tag mutation | RBAC, immutable tags and signature verification |
| Cluster admission | An image bypasses approved policy | Admission or deployment policy and release audit |
| Pod runtime | Privilege escalation or container breakout | Least privilege, pod security, kernel isolation where required |
| Node and cluster | Compromised administrator or node identity | Separate identities, private API access and node protection |
| Data plane | Unauthorized storage or service access | Workload identity and resource authorization |

For hostile multi-tenant workloads, a Kubernetes cluster is not a sufficient trust boundary for
every tenant or process. An architecture requiring strong cross-tenant isolation should use
separately governed clusters or node pools and consider a hardware-backed TEE or other supported
hypervisor boundary.

## Common mistakes

* Using a minimal image without rebuilding when an operating-system or package vulnerability
  changes.
* Scanning only when building but never checking the registry or deployed digest.
* Granting the runtime identity permission to alter the cluster or registry.
* Mounting Docker sockets, host paths or Kubernetes credentials into application Pods.
* Keeping a privileged Pod as a debugging workaround after the incident or maintenance window.
* Using Kubernetes Secrets as encrypted storage without considering API read and backup access.
* Assuming a container-only network policy prevents DNS, metadata or application-layer abuse.
* Equating a successful deployment with a tested rollback.

## Verification pattern

For a representative workload, verify:

* the deployed image digest equals the artifact reviewed in the registry;
* the Pod cannot gain host privileges or escalate capabilities;
* only the expected ServiceAccount and Azure workload identity are usable;
* ingress and egress deny rules work in both directions;
* secrets are not exposed in environment variables, image layers or logs;
* an unapproved or unsigned image is denied by the chosen policy stage;
* node and Pod restart behavior preserve no unauthorized credentials;
* vulnerability, runtime and policy telemetry reach the intended operations system.