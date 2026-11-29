# Trust North Infrastructure Dependency Map

## Purpose

This diagram represents the planned dependencies in the synthetic Trust North legacy environment. It supports recovery planning and identification of infrastructure dependencies.

These are logical planning relationships, not proof of deployed services.

## Dependency diagram

```mermaid
flowchart TD
    rabtech["rabtech<br/>Proxmox hypervisor"]
    vmbr0["vmbr0<br/>Virtual network bridge"]

    dc01["dc01<br/>Primary AD, DNS and DHCP"]
    dc02["dc02<br/>Secondary AD and DNS"]
    frr01["frr01<br/>FRRouting"]
    sql01["sql01<br/>SQL Server host"]
    clinical_db["clinical-db<br/>Synthetic clinical database"]
    app01["app01<br/>Application host"]
    clinical_app["clinical-app<br/>Synthetic clinical application"]
    client01["client01<br/>User workstation"]
    admin01["admin01<br/>Administrator workstation"]
    pbs01["pbs01<br/>Proxmox Backup Server"]
    mon01["mon01<br/>Monitoring server"]
    gw01["gw01<br/>RRAS and NAT gateway"]

    rabtech --> vmbr0

    vmbr0 --> dc01
    vmbr0 --> dc02
    vmbr0 --> frr01
    vmbr0 --> sql01
    vmbr0 --> app01
    vmbr0 --> pbs01
    vmbr0 --> mon01
    vmbr0 --> gw01
    vmbr0 --> client01
    vmbr0 --> admin01

    dc01 --> dc02
    dc01 --> sql01
    dc01 --> app01
    dc01 --> client01

    sql01 --> clinical_db

    app01 --> clinical_app
    clinical_db --> clinical_app

    clinical_app --> client01
```

## Recovery considerations

1. The Proxmox hypervisor and virtual network bridge are foundational dependencies.
2. Domain services are required by several planned workloads.
3. The SQL Server host supports the synthetic clinical database.
4. The application host and database must both be available for the clinical application.
5. The secondary domain controller provides an additional domain-services component.
6. Backup, monitoring and gateway services are represented as infrastructure dependencies.

## Modelling limitations

- Arrows represent logical dependency relationships, not network traffic direction.
- This diagram does not establish recovery order by itself.
- Recovery priority must also consider the CMDB criticality, RTO, RPO and recovery priority fields.
- Trust North assets are planned or synthetic unless explicitly marked as existing in the CMDB.
