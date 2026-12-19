---
id: abphi-coding-tech-stack-infrastructure-networking-options-catalog
title: "Infrastructure networking options"
type: catalog
domain: coding
layer: tech-stack
tags: [technology-options, tradeoffs]
related: []
---

# Infrastructure networking options

Network architecture, connectivity, DNS, TLS, proxies, private networking, and traffic distribution.

## Options

| Option | Capability | Selection considerations |
|---|---|---|
| **Cloud VPC/VNet** | Isolated virtual networks and subnet boundaries. | Plan CIDR, peering, private endpoints, and egress. |
| **NGINX** | Reverse proxy, load balancer, and web server. | Distinguish L4/L7 routing and TLS termination. |
| **HAProxy** | TCP/HTTP proxy and load balancer. | Useful for explicit high-performance traffic control. |
| **Caddy** | Web server and reverse proxy with automated HTTPS. | Review certificate automation and production fit. |
| **WireGuard** | Modern VPN protocol and implementation. | Manage key lifecycle, routing, and revocation. |
| **Tailscale** | Managed mesh VPN based on WireGuard. | Evaluate identity provider and ACL model. |
| **OpenVPN** | Mature VPN solution with broad compatibility. | Assess certificate lifecycle and configuration burden. |
| **ACME / Let's Encrypt** | Automated certificate issuance and renewal ecosystem. | Monitor renewal and DNS validation. |
| **Envoy** | Programmable proxy for service networking. | Use when advanced routing is justified. |

## Selection procedure

1. Define workload, scale, data sensitivity, target environment, and operational owner.
2. Exclude candidates that fail hard requirements for license, hosting, region, security, interoperability, or budget.
3. Compare lifecycle cost, support maturity, integration fit, migration path, and failure modes.
4. Verify current capabilities, supported versions, license terms, and pricing against authoritative sources.
5. Record the selection, rejected alternatives, assumptions, owner, and exit strategy.

## Guardrails

Do not add overlapping tools without a concrete requirement. Protect secrets and personal data. Define failure and recovery behavior. Reassess when workload, team, regulatory scope, or pricing changes materially.
