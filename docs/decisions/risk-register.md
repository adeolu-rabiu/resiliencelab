# ResilienceLab Phase 1 Risk Register

## Purpose

This register records the initial technical and operational risks identified during Phase 1 discovery of the synthetic Trust North environment.

Risk ratings are preliminary planning assessments and must be reviewed as the design develops.

## Risk assessment scale

| Rating | Meaning |
|---|---|
| Low | Limited impact or likelihood |
| Medium | Moderate impact or likelihood |
| High | Significant impact or likelihood |
| Critical | Potentially severe impact requiring priority attention |

## Identified risks

| ID | Risk | Likelihood | Impact | Rating | Mitigation |
|---|---|---|---|---|---|
| R001 | Flat legacy network allows potential lateral movement between connected systems. | High | High | High | Design segmented network zones and controlled inter-zone firewall policies. |
| R002 | Single Proxmox host creates a potential infrastructure single point of failure. | Medium | Critical | Critical | Develop backup, restore and remote recovery arrangements. Assess a second physical host. |
| R003 | Backup availability does not guarantee successful recovery. | Medium | Critical | Critical | Perform documented backup restoration tests and record recovery evidence. |
| R004 | Proxmox management interfaces could be exposed through incorrect network configuration. | Medium | Critical | Critical | Restrict management access, use Tailscale and prohibit direct public exposure. |
| R005 | Undocumented dependencies could disrupt workloads during recovery or migration. | High | High | High | Maintain the CMDB, dependency map and network flow inventory. |
| R006 | Remote Trust South connectivity may be affected by unknown network conditions. | Medium | High | High | Assess the remote site's connectivity, addressing, security and VPN requirements before implementation. |
| R007 | Recovery targets may not reflect actual workload or business requirements. | Medium | High | High | Validate RTO, RPO and recovery priorities against workload requirements. |
| R008 | Legacy operating systems or application versions may introduce security and compatibility issues. | Medium | High | High | Confirm versions, support status and remediation requirements during discovery. |
| R009 | Migration without workload-level assessment could increase cost or service disruption. | Medium | High | High | Apply the 6Rs assessment and approve migration decisions individually. |

## Risk ownership

Risk ownership is assigned provisionally for planning purposes.

| Area | Proposed owner |
|---|---|
| Infrastructure availability | Infrastructure Team |
| Network security | Network Team |
| Backup and recovery | Backup and Recovery Team |
| Application dependencies | Application Team |
| Database recovery | Database Team |
| Remote connectivity | Network Team |

## Review and monitoring

- Review risks before Phase 2 implementation.
- Update likelihood and impact when new evidence becomes available.
- Record mitigation actions and supporting evidence.
- Escalate critical risks before implementation approval.
- Reassess risks after major architecture or infrastructure changes.

## Limitations

This register is based on a synthetic lab design.
