# Trust North Legacy Flat Network

## Purpose

This diagram documents the synthetic Trust North legacy network topology used as the Phase 1 discovery baseline.

The environment represents a flat network with no assumed east-west filtering between connected hosts.

## Network topology

```mermaid
flowchart TB
    inet(("Internet"))

    gw01["gw01<br/>Windows RRAS and NAT"]
    rabtech["rabtech<br/>Proxmox VE 9.2.3"]
    sw["vmbr0<br/>10.99.0.0/24<br/>Legacy flat network"]

    admin01["admin01<br/>Administrator workstation<br/>Over Tailscale"]

    dc01["dc01<br/>Primary domain controller"]
    dc02["dc02<br/>Secondary domain controller"]
    frr01["frr01<br/>FRRouting"]
    sql01["sql01<br/>SQL Server host"]
    app01["app01<br/>Application host"]
    pbs01["pbs01<br/>Proxmox Backup Server"]
    mon01["mon01<br/>Monitoring server"]
    client01["client01<br/>User workstation"]

    inet --- gw01

    gw01 --- sw
    rabtech --- sw

    sw --- dc01
    sw --- dc02
    sw --- frr01
    sw --- sql01
    sw --- app01
    sw --- pbs01
    sw --- mon01
    sw --- client01

    admin01 -->|"Tailscale management access"| rabtech
    rabtech -->|"TCP 8006 / TCP 22"| admin01
```

## Network characteristics

| Component | Description |
|---|---|
| Network bridge | vmbr0 |
| Legacy subnet | 10.99.0.0/24 |
| Gateway | gw01 |
| Gateway function | Windows RRAS and NAT |
| Hypervisor | rabtech |
| Network segmentation | None assumed between hosts |
| Remote administration | Tailscale |
| Proxmox management | TCP 8006 and TCP 22 |

## Security observations

1. The flat network increases the potential for lateral movement between connected hosts.
2. Management access should remain restricted to authorised administrators.
3. Proxmox management interfaces must not be exposed directly to the public Internet.
4. Network segmentation and controlled inter-zone communication are candidates for Phase 2 design.
5. The actual deployed network configuration must be verified before implementation.

## Modelling limitations

- This is a synthetic planning representation, not a live network discovery result.
- The diagram does not prove that every asset is currently deployed.
- The `gw01` connection represents the legacy gateway path, not a complete firewall policy.
- The diagram does not represent Trust South or its future remote-host connectivity.
