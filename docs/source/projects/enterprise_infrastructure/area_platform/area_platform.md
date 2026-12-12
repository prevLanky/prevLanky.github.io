# Area Platform

An **Area** is a business or organizational domain responsible for one or more products.
An **Area Platform** is the durable Area-scoped cell that composes central capabilities and
justified local infrastructure for those products.

## Platform versus product lifecycle

| Unit | Scope | Lifecycle |
|---|---|---|
| Central platform cell | Enterprise | Long-lived |
| Area platform cell | Organizational Area | Durable across product changes |
| Product cell | Product or bounded environment | Demand-driven |
| Temporary cell | Lab, preview or short-lived test | Explicit expiry or completion |

The Area Platform should persist ownership of approved entitlements, shared policies,
product onboarding patterns and necessary Area-specific integrations.

A product cell should own only its scoped configuration, workloads, allocations, data and
operational responsibilities. Deleting a product cell must not affect shared platform resources
or sibling products.

## Environment model

| Environment | Purpose | Typical safeguards |
|---|---|---|
| DEV | Rapid iteration | Scoped identities and data, resource limits |
| TEST | Reproducible qualification | Approved configuration, sanitized data, automated tests |
| PROD | Real business operation | Restricted changes, approved artifacts, monitoring and recovery |
| LAB | Experiments and proofs of concept | Isolation, quotas, controlled egress and no implicit production access |

A Lab is not a less controlled production environment. It is a bounded environment that permits
more experimentation while restricting what the experiment can affect.

## Federation decision

Central services are the default. A local implementation requires a demonstrated gap such as
latency, isolation, availability, specialized technology or continuity. Every exception should
record scope, risk, owner, controls, review or expiry date, and a retirement or migration plan.

## Internal developer platform clarification

The internal developer platform is a shared capability when it is centrally or locally operated
as a durable platform. A product-specific IDP instance, workspace or delivery environment is a
product cell.

The Area Platform should avoid duplicating complete CI/CD, identity, registry and monitoring
stacks for every product. Instead it should provide scoped entitlements, templates, policies,
quotas and product onboarding on shared, governed services.

## Cell decommissioning

Retiring a product or temporary cell should:

1. stop new allocations and deployments;
2. assess active consumers and dependencies;
3. revoke scoped credentials and access bindings;
4. remove routing and environment-specific policy;
5. release owned resources;
6. archive or delete data according to policy;
7. verify that sibling products and the Area Platform remain functional.

```{graphviz}
:caption: Area Platform and product-cell lifecycle
:align: center

digraph area_lifecycle {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    central [label="Central Platform\nShared identity, trust, networking,\nmonitoring and delivery", fillcolor="#CCE5FF"]
    area [label="Durable Area Platform\nOwner, policy, quotas and\nshared service entitlements", fillcolor="#D9F2D9"]
    product [label="Product Cell\nScoped configuration,\nworkloads and allocations", fillcolor="#FAD7A0"]

    dev [label="DEV", fillcolor="#F2F2F2"]
    test [label="TEST", fillcolor="#F2F2F2"]
    prod [label="PROD", fillcolor="#FCE4EC"]
    lab [label="LAB\nExpired or bounded", fillcolor="#E8F4FD"]

    central -> area [label="provide common services"]
    area -> product [label="onboard product"]
    product -> dev
    product -> test
    test -> prod [label="approved promotion"]
    area -> lab [label="controlled experiment"]
    dev -> lab [dir=both label="separate trust and data"]
    lab -> test [label="review and qualify"]
}
```

The diagram shows logical lifecycle ownership. A physically separate production or
high-availability deployment is only represented when independent hosts and failure domains
are actually implemented and qualified.

## Lifecycle alternatives

An Area can consume Central Platform services directly or compose some dedicated services.
The choice should be recorded rather than inferred from product autonomy:

| Model | When suitable | Common risk |
|---|---|---|
| Direct Central Platform access | Default for shared capabilities | Weak scopes or shared credentials |
| Area-owned provider instance | Justified latency, isolation or jurisdiction gap | Duplicate operations and state |
| Product-owned instance | Rare product-specific software | Platform shadow and decommission cost |
| Temporary Lab instance | Isolated bounded experiment | Experiment becomes an undocumented dependency |

The Area should maintain a decision record for every exception and an expiry or review trigger.
The default should remain central consumption until evidence proves otherwise.

## Failure and isolation

An Area can fail without taking down its sibling only if dependencies and resources are bounded.
Review:

* shared quotas and host capacity;
* common provider blast radius;
* network reachability;
* identity and certificate dependencies;
* storage and backup ownership;
* shared CI or registry credentials;
* DNS and service names;
* policy propagation;
* emergency access.

A Lab namespace or container limit is useful but does not isolate a malicious workload from a
host kernel, privileged service or shared credentials.

## Onboarding and decommission evidence

Area onboarding should produce:

* approved owner and sponsor;
* purpose and required capabilities;
* entitlement and quota baseline;
* network and data classification;
* environment definitions;
* Lab expiry rules;
* monitoring and incident authority;
* recovery and retention responsibilities;
* offboarding procedure.

Retirement evidence should confirm that no active allocation remains, credentials are revoked,
data follows policy and shared providers remain healthy.