
# ResilienceLab — IP Addressing Plan

## 1. Purpose

Define the planned IP networks for a synthetic,
two-Trust hybrid infrastructure environment.

## 2. Existing Networks

The Proxmox host already has management and
internal lab networking.

Existing management IP addresses and sensitive
host configuration are not published here.

Network bridge configurations must be verified
before implementing new VLANs or VRFs.

## 3. Proposed Trust North Networks

| Zone | Planned subnet |
|---|---|
| Clinical | 10.10.10.0/24 |
| Corporate | 10.20.10.0/24 |
| Medical Devices | 10.30.10.0/24 |
| Guest | 10.40.10.0/24 |
| Management | 10.50.10.0/24 |
| Services | 10.60.10.0/24 |

## 4. Proposed Trust South Networks

| Zone | Planned subnet |
|---|---|
| Clinical | 10.110.10.0/24 |
| Corporate | 10.120.10.0/24 |
| Medical Devices | 10.130.10.0/24 |
| Guest | 10.140.10.0/24 |
| Management | 10.150.10.0/24 |
| Services | 10.160.10.0/24 |

## 5. Cloud Addressing

Proposed cloud address reservation:

10.200.0.0/16

Cloud subnets will be defined during Phase 5.

## 6. Security Principles

- Separate clinical, corporate and guest traffic.
- Restrict inter-zone traffic using firewall policy.
- Prevent unintended routing between Trusts.
- Reserve management access for authorised users.
- Do not route synthetic networks into the home LAN.
- Test for address conflicts before deployment.

## 7. Validation

Pending:

- Check subnet overlap with existing networks.
- Confirm bridge and VLAN design.
- Verify routing boundaries.
- Document approved traffic flows.

## 8. Legacy Trust North Environment

The Phase 1 discovery environment represents a synthetic legacy
Trust North network.

| Component | Details |
|---|---|
| Network | Legacy flat network |
| Subnet | 10.99.0.0/24 |
| Proxmox bridge | vmbr0 |
| Gateway | gw01 |
| Gateway function | Windows RRAS and NAT |
| Network segmentation | None between legacy hosts |

### Legacy network characteristics

- Legacy workloads share the 10.99.0.0/24 subnet.
- The Proxmox vmbr0 bridge provides connectivity between lab workloads.
- gw01 provides the planned routing and NAT function.
- Host-to-host traffic is not currently segmented by VLAN or VRF.
- The legacy network is a discovery and migration-planning environment.

### Trust South remote connectivity

Trust South is planned as a second physical Proxmox environment
hosted at a remote location.

The remote LAN subnet has not yet been confirmed.

Before implementation:

- Discover the remote LAN addressing scheme.
- Check for overlapping IP ranges.
- Plan an outbound-initiated VPN connection.
- Restrict cross-site traffic to explicitly approved flows.
- Avoid exposing Proxmox management interfaces directly to the internet.

The Trust South network and VPN remain planned components and
are not yet implemented.
