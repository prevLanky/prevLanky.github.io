# Azure Kubernetes Service (AKS) Confidential Containers

AKS Confidential Containers, identified by Microsoft as **Confidential containers (CoCo),
preview**, run eligible pods in hardware-backed Trusted Execution Environments (TEEs). The
current Microsoft overview describes the AKS implementation as using AMD SEV-SNP, Kata-based
runtime isolation and remote attestation. Preview status and support matrices can change; a
production deployment should verify the exact AKS, OS, region, VM SKU and Kubernetes feature
support at implementation time.

Confidential Containers protect a different part of the stack from ordinary container hardening:
they reduce exposure of a running workload's memory and runtime integrity to the underlying host,
hypervisor and infrastructure administrators. They do not make application code trustworthy and
do not replace image signing, Kubernetes RBAC, workload identity, network controls or application
authentication.

## How it fits the AKS architecture

An ordinary AKS pod is isolated logically and by the shared node kernel/container runtime. A
Confidential Container pod is also placed in a TEE-backed pod virtual machine. The guest workload
can authenticate and receive sensitive material only after the attesting environment, image and
policy meet the configured trust criteria.

```{graphviz}
:caption: High-level AKS Confidential Containers trust and data flow
:align: center

digraph confidential_containers {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    client [label="Client or upstream service\nAuthenticated application request", fillcolor="#CCE5FF"]
    app [label="Ordinary AKS application\nAPI, ingress or orchestrator", fillcolor="#D7BDE2"]
    pod [label="Confidential pod\nTEE-backed Kata VM", fillcolor="#F9E79F"]
    att [label="Attestation verifier\nRuntime, guest and policy evidence", fillcolor="#D5F5E3"]
    release [label="Secret or key release\nKey Vault or Managed HSM", fillcolor="#FAD7A0"]
    data [label="Sensitive data store\nDatabase or storage", fillcolor="#FCE4EC"]
    host [label="AKS node and Azure host\nOutside the primary workload enclave", fillcolor="#F2F2F2"]

    client -> app [label="HTTPS and application authentication"]
    app -> pod [label="bounded application operation"]
    pod -> att [label="hardware and runtime evidence"]
    att -> release [label="allow only matching evidence"]
    release -> pod [label="short-lived secret or key"]
    pod -> data [label="authorized data operation"]
    pod -> host [style=dashed label="outside the TEE trust path"]
}
```

The exact attestation and secret-release implementation can add an attestation sidecar or service,
policy engine and key provider. The architecture should distinguish hardware attestation from
application authorization: attestation proves something about the runtime environment; it does not
prove that the application will handle data safely.

## Protection model

Confidential Containers add protection for **data in use**. Their Microsoft Learn documentation
describes hardware-based memory encryption, guest attestation and runtime code and configuration
integrity. Transparency and auditability depend on being able to verify guest OS, container runtime
and policy measurements, and on retaining evidence.

| Security property | What the TEE adds | What it does not automatically provide |
|---|---|---|
| Memory confidentiality | Encrypts workload memory in hardware and restricts host/VM visibility | Application memory safety or protection from a compromised application process |
| Runtime integrity | Provides attestation evidence for guest and container configuration | Correct authorization logic, input validation or secure data handling |
| Isolation | Adds a VM/hardware boundary around eligible pods | A guaranteed defense against every implementation bug or workload misconfiguration |
| Secret delivery | Can gate key or secret release on attestation | Secret revocation, rotation or application misuse controls |
| Audit evidence | Exposes verifiable measurements and release decisions | Complete Kubernetes, identity or application audit coverage |

Microsoft documentation also describes isolation from customer and tenant administrator-level
attacks as a design goal. Such guarantees are implementation and threat-model dependent. An
architecture review should not claim blanket protection from every cloud operator or administrator.
The cluster control plane, policy lifecycle, attestation policy and secret-release identity remain
security-critical even for a TEE workload.

## When to use it

Consider Confidential Containers when all of the following are important:

* processing highly sensitive data that must remain confidential while it is used;
* reducing trust in the underlying host or infrastructure administrator for a documented
  threat;
* remote verification of the runtime before a cryptographic key or secret is released;
* a supported workload and dependency set that satisfies the preview limitations;
* an operational owner who can verify node, guest, policy and attestation behavior.

Representative use cases include confidential analytics, privacy-preserving model inference,
collaborative data processing, software signing, protected key or cryptographic tasks, and regulated
data processing. These use cases still require secure APIs, storage, identity, audit and incident
response.

Do not select it merely to label a workload as confidential. If the application is compromised,
processes unauthorized input or logs plaintext, the TEE does not restore application integrity.
Standard AKS isolation is usually the simpler choice when the threat is limited to workloads
sharing a node, and confidentiality of host-visible application memory is not required.

## Pros

* Adds hardware-backed memory protection and isolation for eligible workloads.
* Allows a remote party to verify claims about the launched environment before trusting it.
* Can keep key or secret release coupled to an attested guest and container configuration.
* May reduce the need to trust host administrators for a narrowly defined data-processing
  operation.
* Supports lift-and-shift-style container deployment in supported scenarios, subject to the
  workload compatibility constraints.

## Cons and limitations

* The AKS Confidential Containers feature is preview.
* AMD SEV-SNP and AKS availability, region, SKU and OS support must be checked for every cluster.
* Microsoft documentation has listed Azure Linux 2.0 support and also notes Azure Linux 2.0
  retirement; therefore, OS support and release notes must be verified before and during upgrades.
* Microsoft documentation lists restrictions for use with Confidential VMs, pod sandboxing,
  Trusted Launch, FIPS, Arm64 VM sizes, Windows, node auto-provisioning, AKS Automatic and virtual
  nodes in some configurations.
* Pod startup is slower than ordinary `runc` pods.
* Docker image manifest schema v1, host networking and some troubleshooting patterns are unsupported.
* Resource `requests` are not passed to the Kata shim; use resource `limits` in supported manifest
  paths.
* Writing to the container filesystem can consume TEE memory and can crash a pod.
* Termination logs and some Kubernetes troubleshooting behavior are not available from the host.
* Microsoft Defender for Containers documentation states that it does not assess Kata runtime pods.

The support matrix is an implementation gate. A claim that a workload is confidential is not enough
to establish that the entire dependency chain, attestation policy or secret release path is
supported.

## Threat model

The intended threat model should explicitly cover one or more of the following actors:

* a hostile workload or administrator attempting to read another workload's memory;
* an untrusted shared host or hypervisor component observing guest memory;
* a node operator or infrastructure path attempting to alter workload launch state;
* a service that must reject an unexpected guest image or runtime before releasing a secret;
* a stolen node, disk or snapshot that should not reveal live workload state.

Out of scope or not automatically mitigated:

* vulnerable application code, SQL/command injection or unsafe deserialization;
* compromised application identities or over-privileged Kubernetes service accounts;
* an attacker who supplies intentionally malicious data to an approved application;
* secrets typed or logged in plaintext by the application;
* denial of service through CPU, memory or storage exhaustion;
* malicious cluster administrators who can change policy, nodes or attestation dependencies;
* a remote application bug that is identical on every healthy and attested guest;
* social engineering or key holder abuse outside the attestation protocol.

A security review should include an explicit attacker, asset, trust boundary and control that each
design decision addresses. Otherwise, “confidential” becomes a marketing term rather than a
verifiable architecture claim.

## Security architecture

Use a dedicated confidential node pool and schedule only workloads that have a documented need
for TEE isolation. Standard system workloads should remain on ordinary node pools unless there is
an architecture reason to isolate them.

Recommended patterns:

* use private ingress and private data-plane endpoints where they fit the workload;
* use Microsoft Entra Workload ID for pod-to-Azure service authentication;
* grant a workload identity only the required Key Vault, storage or database operation;
* use Azure RBAC for Kubernetes API authorization and namespace-scoped Kubernetes roles;
* keep cluster-admin credentials and deployment identities separate;
* use immutable, pinned image digests and approved registries;
* generate and version a security policy that measures the expected guest and container configuration;
* enable network policy and an explicit egress allow list;
* use resource limits and capacity planning based on TEE memory behavior;
* record attestation, secret-release and policy changes in restricted audit systems;
* test upgrades, node replacement and key-release outage behavior.

Microsoft Learn documentation calls for the security policy to encode container image layer
measurements and warns against mutable `latest` tags. The deployed pod, policy and attestation
reference data should be released through the same governed change process.

## Configuration approach

Configuration is a sequence, not a single cluster feature:

1. Verify the AKS subscription, region, VM SKU, Kubernetes version and OS support matrix.
2. Create or identify a dedicated node pool whose runtime supports the confidential workload.
3. Label or taint the pool if appropriate and schedule only the target workloads onto it.
4. Build a minimal image, pin dependencies and publish an immutable digest.
5. Generate the workload security policy from the exact image and supported deployment tools.
6. Add the Microsoft-documented confidential pod annotation/runtime requirement for the chosen
   product and AKS version. Preview syntax should be taken from the implementation guide at deploy
   time rather than copied from an unsupported example.
7. Set resource **limits** for CPU and memory. Do not assume pod `requests` are supported.
8. Configure attestation and secret release, then test denied and allowed evidence paths.
9. Restrict ingress, egress, host access, Kubernetes API access and workload identity.
10. Enable collection for cluster, application, policy and secret-release audit evidence.

### Illustration of workload resource allocation

The following manifest shape illustrates the need for a pinned digest and resource limits. It does
not include the exact preview annotation or attestation policy and should not be deployed as an
operational template without the Microsoft-supported instructions for the target release.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: sensitive-processor
spec:
  containers:
    - name: processor
      image: registry.example.net/apps/sensitive-processor@sha256:REPLACE_WITH_REAL_DIGEST
      resources:
        limits:
          cpu: "2"
          memory: "4Gi"
```

Microsoft Learn has documented that the confidential container handler adds memory for the guest
utility VM plus the container limits, and that writing to the container filesystem can consume
memory allocated to the pod. Capacity planning therefore needs measured pod startup, runtime memory
and concurrency behavior rather than a copy of ordinary pod sizing.

## Common mistakes

* Treating the TEE as an application firewall or as protection for SQL, API or credential bugs.
* Using a mutable `latest` image tag or changing a pod from the measured policy.
* Copying image, guest or attestation policy into production without a version and owner.
* Setting only resource `requests` and expecting CPU or memory reservations to be honored.
* Logging plaintext data or returning sensitive fields through an application debug endpoint.
* Enabling `kubectl exec`, streams or ephemeral containers without understanding that this changes
  or requires policy approval.
* Expecting normal host access or host-network behavior from the pod.
* Putting Confidential Containers into a node pool that already uses an incompatible feature.
* Assuming standard Defender for Containers views will assess the Kata runtime pod.
* Failing to test what happens when attestation, DNS or Key Vault is unavailable.
* Keeping a cluster-admin role or secret-fetch role on the workload identity.

## Failure modes

| Failure | Possible effect | Containment or recovery |
|---|---|---|
| Attestation mismatch | Workload cannot start or secret/key release is denied | Compare policy and runtime measurements; roll policy and image together |
| Key Vault or HSM unavailable | Workload can become unavailable or return no sensitive operation | Preplanned degraded mode, cache limits and recovery identity |
| Policy drift | Previously valid pod no longer attests or policy blocks valid traffic | Compare signed policy version and use controlled rollback |
| Insufficient memory or CPU limit | Pod fails, restarts or becomes unresponsive | Size with measured TEE overhead and capacity; alert on restarts |
| Container filesystem growth | Local writes can exhaust TEE memory and terminate the pod | Move state to approved external storage and set quotas/alerting |
| Unsupported image or manifest | Image pull or startup fails | Validate signature/digest and use supported manifest and OS combination |
| Network policy or DNS misconfiguration | Attestation or application path cannot reach dependencies | Test private DNS, route and TCP/UDP protocol assumptions before cutover |
| Node, cluster or TEE firmware issue | Pods are rescheduled or no eligible capacity remains | Maintain alternate capacity and test restart/upgrade paths |
| Upgrade or policy change | Valid workloads stop because guest or image measurements change | Stage in dev/test, canary, retain rollback and document change windows |

For availability, define whether the application fails closed (withholds plaintext or operations)
or remains available in a non-confidential mode. A fail-open “ordinary pod fallback” may silently
remove the security property and should require an explicit change-review decision.

## Verification and evidence

Before promotion, verify:

* the cluster, node pool, region and VM SKU appear in the supported feature matrix;
* the confidential pod is scheduled only onto the expected dedicated node pool;
* the node/runtime and pod reach steady state without repeated restarts;
* the image is pinned to a digest and matches the policy that was attested;
* attestation succeeds for the expected guest, runtime and policy measurements;
* an invalid image, modified policy or unexpected guest is denied before sensitive data release;
* the workload identity can perform only expected Azure operations;
* ingress and egress follow the intended private and policy-controlled paths;
* CPU and memory limits support startup and peak operation;
* normal logs do not expose plaintext secrets or confidential data;
* Kubernetes, Azure and secret-release audit paths capture relevant events;
* node replacement, pod restart and cluster upgrade have been tested;
* the application remains unavailable or explicitly fails closed when attestation cannot complete.

Useful operational evidence includes:

* `az aks show` and node-pool configuration output;
* `kubectl get nodes`, `kubectl get pods -o wide` and pod events;
* pod identity, role, network-policy and security-policy exports;
* attestation/verifier reports and secret-release decision logs;
* image digest, signature/provenance and policy version;
* Key Vault or Managed HSM audit and diagnostic logs;
* resource metrics, restart counts and capacity alerts;
* upgrade and rollback records.

The exact attestation report fields and release decisions vary by implementation and policy. Verify
against the deployed service rather than assuming a single vendor or runtime call establishes the
entire trust chain.

## References

* [Confidential containers (preview) on AKS — Microsoft Learn](https://learn.microsoft.com/en-us/azure/aks/confidential-containers-overview)
* [Confidential containers on Azure — Microsoft Learn](https://learn.microsoft.com/en-us/azure/confidential-computing/confidential-containers)
* [Security concepts for AKS — Microsoft Learn](https://learn.microsoft.com/en-us/azure/aks/concepts-security)
* [AKS cluster security best practices — Microsoft Learn](https://learn.microsoft.com/en-us/azure/aks/operator-best-practices-cluster-security)
* [Microsoft Entra Workload ID for AKS — Microsoft Learn](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview)
* [AKS supported Kubernetes and OS releases — Microsoft Learn](https://learn.microsoft.com/en-us/azure/aks/supported-kubernetes-versions)
