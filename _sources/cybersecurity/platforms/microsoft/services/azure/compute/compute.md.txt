Compute
==================

Azure compute choices trade operational control against platform-managed operation.

| Compute model | Choose when | Main security responsibility |
|---|---|---|
| Virtual machines | OS or runtime control is required | Patching, host hardening, identity, network and storage |
| Virtual machine scale sets | Stateless VM fleets need elastic scaling | Uniform configuration, update rings, secrets and fleet observability |
| Containers | Application isolation and portable deployment are useful | Image supply chain, registry, runtime, orchestration and workload identity |
| AKS | Kubernetes control and ecosystem features are required | Cluster, nodes, workloads, RBAC, network policy and add-ons |
| Container Apps | Serverless container operation is preferred | Application identity, ingress, revisions, secrets and dependencies |

The platform should not select compute based only on familiar or convenient tooling. Review
operational skill, patch expectations, network behavior, startup time, scaling, cost and required
isolation. A managed service can reduce infrastructure work but can also introduce new public
endpoints and tenant or region dependencies.

## Selection and threat-model lens

| Requirement | Preferred evidence | Main residual risk |
|---|---|---|
| Full OS control | VM build, patch, disk and access baseline | Configuration drift and patch lag |
| Hostile tenant isolation | Physically or hypervisor-separated compute | Shared-cluster management remains a trust boundary |
| Kubernetes ecosystem | AKS architecture and upgrade runbook | Cluster and namespace privilege concentration |
| Rapid application operations | Container Apps ingress, identity and revision controls | Application dependencies and platform service configuration |
| Confidential processing | TEE support matrix and attestation policy | Preview status, compatibility, attestation and application threats |

For every selection, record the expected isolation boundary, secret and data flow, administrative
plane, recovery plane and security telemetry. The fact that Azure manages a control plane does not
remove the customer's responsibility for workload identities, application authorization, source
code, data and operational response.
```{toctree}
:maxdepth: 10
:caption: Table of Contents

virtual_machines/virtual_machines
containers/containers
```