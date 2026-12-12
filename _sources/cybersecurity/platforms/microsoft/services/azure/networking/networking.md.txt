# Azure networking and segmentation

Azure networking connects workloads, constrains reachability and provides the underlying trust
zones for cloud applications. An effective design separates address and routing design from
security policy and verifies both.

## Main components

| Component | Primary role | Security considerations |
|---|---|---|
| Virtual network (VNet) | Private address space and Azure workload connectivity | Subnet design, overlap, peering, routes and private DNS |
| Network security group (NSG) | Stateful filtering of traffic at subnet or NIC scope | Explicit source, destination, port and direction; rule governance |
| Azure Firewall | Centralized network filtering and routing | Inspection policy, SNAT/egress, threat intelligence and management plane |
| Application Gateway | L7 load balancing and web application gateway | TLS, WAF policy, backend trust and public/private listeners |
| Azure Front Door | Global application delivery and WAF | Edge protection, origin restrictions and health routing |
| Private Endpoint | Private IP-based access to a PaaS resource | DNS resolution, RBAC, network policy and resource firewall controls |
| Private Link | Private service connectivity through Azure infrastructure | Avoid public exposure and data-plane bypasses |
| VPN Gateway / ExpressRoute | On-premises or branch connectivity | Encryption, routing, key rotation and fail-open/fail-closed behavior |

Network reachability is not identity authorization. A permitted TCP flow must still be evaluated
at the application or resource with an authenticated identity and a scoped permission.

## Segmentation pattern

A common enterprise pattern uses a shared connectivity layer, separate workload VNets and
controlled peering or firewall inspection:

```{graphviz}
:caption: Hub-and-spoke network trust boundaries
:align: center

digraph azure_network {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    internet [label="Internet", fillcolor="#F2F2F2"]
    onprem [label="On-premises network", fillcolor="#FCE4EC"]
    firewall [label="Azure Firewall\nInspection and egress control", fillcolor="#D7BDE2"]
    hub [label="Hub VNet\nShared connectivity and DNS", fillcolor="#CCE5FF"]
    app [label="Application spoke\nCompute and internal services", fillcolor="#D9F2D9"]
    data [label="Data spoke\nDatabases and private endpoints", fillcolor="#FAD7A0"]
    identity [label="Microsoft Entra\nAuthentication and authorization", fillcolor="#F9E79F"]

    internet -> firewall [label="approved ingress"]
    onprem -> hub [label="VPN or ExpressRoute"]
    firewall -> hub
    hub -> app [label="filtered peering"]
    hub -> data [label="filtered peering"]
    app -> identity [label="workload identity"]
    app -> data [label="minimum application flow"]
}
```

## Baseline security checks

* Use private endpoints or private network routes for sensitive PaaS data where supported.
* Restrict public IP creation and public network access by policy.
* Define NSG intent and deny patterns; do not treat default allow rules as an authorization model.
* Configure DNS for private endpoints and test resolution from every workload zone.
* Control outbound traffic, including names, destinations and software-update dependencies.
* Segregate management, application and data planes.
* Review route tables and peering reachability after network or firewall changes.
* Retain flow and firewall logs with a documented retention and investigation process.

## Failure modes and compensating controls

Common design defects include route black holes after peering changes, private DNS zones attached
to the wrong VNet, public endpoints bypassing a firewall, symmetric routing through asymmetric
firewall paths, and egress rules that allow required traffic only through an undocumented path.

Compensating controls should address both reachability and operation. For example, private
endpoints reduce public exposure but do not replace resource-level authorization. NSGs can filter
packets but do not identify or authorize application users. A WAF can block common web attacks but
does not secure APIs, database credentials or business logic.

## Verification checklist

* Export effective NSG rules and resolve route tables from a representative workload.
* Test private DNS resolution from each workload zone and verify the private endpoint's target.
* Confirm denied traffic is logged and allowed traffic follows the intended route.
* Test public and private endpoints from permitted and denied source networks.
* Exercise firewall or gateway failure and verify recovery behavior is documented.
* Review outbound dependencies and block-by-default behavior before cutover.

References:

* [Azure Virtual Network overview](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview)
* [Network security groups](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview)
* [Azure Private Endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview)