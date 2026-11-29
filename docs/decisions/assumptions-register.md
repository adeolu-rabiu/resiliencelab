# ResilienceLab Phase 1 Assumptions Register

## Purpose

This register records assumptions used during discovery and planning of the synthetic NHF Trust North environment. Each assumption must be validated before it is relied upon during Phase 2 implementation.

## Assumptions

| ID | Assumption | Reason | Validation required |
|---|---|---|---|
| A001 | Trust North will use the proposed segmented IP addressing plan. | Provides a structured foundation for network segmentation. | Confirm subnet requirements before implementation. |
| A002 | Trust South will operate from a separate physical Proxmox host. | Supports remote-site resilience testing. | Confirm host availability and specifications. |
| A003 | Trust South will initiate secure connectivity to Trust North. | Avoids exposing management services publicly. | Validate VPN architecture and connectivity. |
| A004 | Proxmox storage capacity will support the proposed lab workloads. | Required for planned virtual machines and services. | Check available storage before provisioning. |
| A005 | The CMDB represents the intended logical environment. | Provides a baseline for dependency and flow validation. | Reconcile against the final implementation. |
| A006 | RTO and RPO values are provisional planning targets. | Initial recovery priorities are not yet workload-approved. | Review and approve targets before recovery testing. |
| A007 | Existing network and service dependencies may be incomplete. | Discovery is based on a synthetic design. | Validate dependencies during implementation. |
| A008 | Tailscale will be available for secure remote administration. | Provides a proposed remote management path. | Test access and define recovery access arrangements. |
| A009 | Backup and restore capabilities will be available for the lab. | Required to demonstrate recovery scenarios. | Confirm backup architecture and perform restore tests. |

## Review requirements

- Validate assumptions before Phase 2 implementation.
- Record evidence when an assumption is confirmed.
- Update or remove assumptions when evidence contradicts them.
- Convert unresolved assumptions into risks where appropriate.
- Do not treat assumptions as confirmed technical facts.

## Limitations

This register describes assumptions for a synthetic lab design. It does not represent confirmed NHF infrastructure, policies or organisational decisions.
