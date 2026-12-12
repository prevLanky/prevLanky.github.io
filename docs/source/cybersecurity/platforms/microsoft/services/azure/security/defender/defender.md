# Microsoft Defender for Cloud

Microsoft Defender for Cloud provides cloud security posture management and workload protection
across Azure and, when connected, supported multicloud and on-premises environments.

## Security capabilities

| Capability | Purpose |
|---|---|
| Cloud Security Posture Management | Inventory, recommendations, secure score and regulatory mapping |
| Defender for Servers | Host-level protection, vulnerability awareness and runtime alerts |
| Defender for Containers | Container and Kubernetes posture and workload protection |
| Defender for Storage | Detect suspicious storage activity and misconfiguration |
| Defender for Databases | Database threat protection and vulnerability assessment |
| Defender for DevOps | Security results and posture across supported DevOps services |
| Defender for Key Vault | Detect suspicious access and operational anomalies |

## Control flow

Defender for Cloud evaluates resource configuration and, for supported workloads, security
telemetry. It produces recommendations, secure score changes and security alerts. Alerts require
triage and may need Defender for Endpoint, identity or Sentinel telemetry to provide the full
incident context.

```{graphviz}
:caption: Defender for Cloud posture and response flow
:align: center

digraph defender_cloud {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    cloud [label="Azure, multicloud\nand hybrid resources", fillcolor="#CCE5FF"]
    connector [label="Resource inventory\nand security agents", fillcolor="#D7BDE2"]
    analyze [label="CSPM and workload protection\nRecommendations and detections", fillcolor="#D9F2D9"]
    portal [label="Defender for Cloud\nSecure score and alerts", fillcolor="#F9E79F"]
    owner [label="Resource owner\nRemediate or accept risk", fillcolor="#FAD7A0"]
    sentinel [label="Microsoft Sentinel\nEnriched investigation and automation", fillcolor="#FCE4EC"]
    evidence [label="Audit, alert and remediation evidence", fillcolor="#F2F2F2"]

    cloud -> connector -> analyze -> portal
    portal -> owner [label="recommendation or alert"]
    owner -> cloud [label="change configuration"]
    portal -> sentinel [label="security alert"]
    owner -> evidence
    portal -> evidence
}
```

## Using Secure Score responsibly

Secure score is a prioritization aid, not a probability of compromise or a complete compliance
assessment. Before acting, determine:

* whether the recommendation applies to the workload;
* who owns the affected resource;
* whether enforcement could break availability;
* whether the finding is a configuration, identity or runtime issue;
* whether a compensating control exists;
* how the change will be tested and rolled back.

## Deployment and coverage model

Defender for Cloud coverage varies by resource type and plan. Before relying on a finding or
secure-score state, verify:

* whether the subscription and management scope are onboarded;
* whether required Defender plans are enabled for the resource type;
* whether agents or agentless collection are supported and healthy;
* whether Azure Policy and resource exemptions affect the result;
* whether the finding is from configuration analysis or runtime telemetry;
* whether alert forwarding and ticketing preserve resource, identity and incident context.

Recommendations should be triaged with the owner and availability impact. A single
secure-score increase is not an incident-response metric and should not replace workload-specific
testing.

## Common failure modes

* Onboarding is incomplete for a new subscription or management group.
* Resource ownership is unknown, so recommendations remain accepted or unassigned.
* Defender agents or container sensors are deployed but unhealthy or unsupported.
* A broad exemption suppresses findings unrelated to the original risk.
* Alert routing omits on-call ownership or creates duplicate incidents.
* Infrastructure changes reintroduce a recommendation after remediation.

## Verification

Use configuration exports or policy evidence for posture findings and controlled test activity for
supported workload detections. Record the event, expected alert or recommendation, observed
result, ingestion delay and follow-up action. Where testing could disrupt production, use an
approved simulation or isolated environment rather than assuming the absence of an alert proves
detection is complete.

Reference:

* [Microsoft Defender for Cloud documentation](https://learn.microsoft.com/en-us/azure/defender-for-cloud/)