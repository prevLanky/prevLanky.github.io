# Microsoft Sentinel

Microsoft Sentinel is a cloud-native SIEM and SOAR service for collecting security data,
detecting threats, investigating incidents and orchestrating response. It can correlate signals
across Microsoft products and third-party sources.

## Operating pipeline

| Stage | Sentinel role | Engineering concern |
|---|---|---|
| Collection | Ingest Azure, Microsoft 365, endpoint, identity and external logs | Coverage, cost and source reliability |
| Normalization | Map fields with parsers and Advanced Security Information Model | Query consistency and field quality |
| Detection | Run analytics, fusion, anomaly and threat-intelligence logic | False positives and explicit severity |
| Triage | Group alerts into incidents and map entities | Ownership and investigation SLA |
| Investigation | Query logs and timeline, endpoints and identities | Evidence completeness and auditability |
| Response | Automate containment or notify human responders | Safe action, approval and rollback |
| Hunting | Search for activity not yet covered by rules | Hypothesis, evidence and rule promotion |

```{graphviz}
:caption: Sentinel collection, detection and response
:align: center

digraph sentinel_pipeline {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    sources [label="Identity, endpoint,\ncloud and external sources", fillcolor="#CCE5FF"]
    ingest [label="Connectors and APIs\nData ingestion", fillcolor="#D7BDE2"]
    workspace [label="Log Analytics workspace\nNormalized security data", fillcolor="#D9F2D9"]
    analytics [label="Analytics, correlation\nand threat intelligence", fillcolor="#F9E79F"]
    incident [label="Incident and entity\ntriage", fillcolor="#FAD7A0"]
    analyst [label="Analyst investigation\nand hunting", fillcolor="#FCE4EC"]
    action [label="Automated or approved\nresponse action", fillcolor="#F2F2F2"]

    sources -> ingest -> workspace -> analytics -> incident
    incident -> analyst
    analyst -> action
    action -> sources [label="containment or recovery"]
    analyst -> workspace [label="new query and evidence"]
}
```

## Design considerations

* Define a complete data source and retention matrix, including source owner and ingestion SLA.
* Separate collection, analytics and privileged response permissions.
* Use content solutions or rules only after validating the required fields and query behavior.
* Measure false-positive rate, missed detections and time-to-triage.
* Assign playbook approvals for destructive or disruptive actions.
* Protect Sentinel workspaces and automation identities from tenant, subscription and role abuse.
* Plan for cost growth from high-volume logs and duplicate connectors.
* Preserve immutable or independently retained evidence where legal or incident requirements apply.

## Detection engineering

Rules should start with a documented hypothesis and explicit entities. Define the source table,
expected field names, query interval, delay, severity, incident grouping and response owner.
Suppressions or exclusions should identify the tenant, identity, resource or time period affected
and expire for review.

Detection quality should be measured rather than inferred from rule count:

* source freshness and percentage of expected devices or tenants reporting;
* alert volume and false-positive rate;
* average time to triage and close;
* percentage of incidents enriched with identity, endpoint and network context;
* controlled replay or test-event coverage;
* cost per retained and queried dataset.

## Common failure modes

* Log sources are onboarded but essential fields are absent or delayed.
* Connector credentials expire or lose required permissions.
* Duplicate or unrelated tables create inconsistent time ranges.
* Playbooks run with broad identities and become a new privilege escalation path.
* Retention is changed for cost reasons without preserving an incident or audit requirement.
* A rule is enabled but never tested against an approved scenario.

Before production use, replay representative data or run an isolated test event. Verify the incident
owner, entity mapping, workbook or investigation path and response approval. Destructive containment
such as account disablement or device isolation should require a human authorization path or a
tightly scoped preapproved playbook.

Reference:

* [What is Microsoft Sentinel SIEM?](https://learn.microsoft.com/en-us/azure/sentinel/overview)