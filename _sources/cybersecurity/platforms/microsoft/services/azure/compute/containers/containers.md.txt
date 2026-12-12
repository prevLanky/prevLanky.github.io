Containers
==================

Container security spans image construction, registry trust, deployment policy and runtime
behavior. Azure exposes both managed Kubernetes and serverless container platforms.

Use **Azure Kubernetes Service** when cluster control, Kubernetes APIs or ecosystem-specific
components are required. Use **Azure Container Apps** when containerized applications need
managed scaling and operation without direct cluster administration.

Both approaches require:

* signed and vulnerability-checked images;
* least-privilege workload identities;
* private or explicitly controlled ingress;
* network segmentation;
* secrets delivered at runtime;
* centralized logs and health evidence;
* tested upgrades and rollback.

## Supply-chain trust model

The deployment process should establish provenance, not merely a known image name. A stronger
sequence is to build from pinned dependencies, produce a software bill of materials, scan at
build and registry stages, sign or attest the artifact, enforce policy at promotion or admission,
and retain traceability to the source commit and release.

An image exception should identify the image and package, discovered issue, execution context,
compensating control, owner and expiry. Exceptions should not become permanent cluster policy
simply because an initial deployment required them.

## Operational and security failure modes

* Privileged pods, host mounts or broad capabilities allow host or privilege escalation.
* Readable Kubernetes Secrets expose credentials to identities that can create or run Pods.
* Broad registry credentials allow unauthorized image retrieval or mutation.
* Public ingress, permissive network policy or unrestricted egress exposes a workload.
* Mutable tags allow an old vulnerable or untrusted image to return.
* One namespace or cluster-admin identity is used for build and runtime operations.
* Runtime alerts are unavailable because nodes, collectors or Defender integrations are unhealthy.

Verification should include a clean rebuild, policy deny test, identity access test, network
ingress and egress test, registry signature or provenance check, upgrade test and rollback test.

References:

* [Azure Container Apps overview](https://learn.microsoft.com/en-us/azure/container-apps/overview)
* [Azure Kubernetes Service (AKS) overview](https://learn.microsoft.com/en-us/azure/aks/intro-kubernetes)
```{toctree}
:maxdepth: 10
:caption: Table of Contents

container/container
azure_kub_service/azure_kub_service
```