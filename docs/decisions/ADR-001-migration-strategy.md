# ADR-001: Migration Strategy for Trust North

## Status

Proposed

## Date

29 November 2026

## Context

The synthetic Trust North environment represents a legacy infrastructure estate containing:

- Proxmox virtualisation infrastructure.
- A flat legacy network using `10.99.0.0/24`.
- Active Directory, DNS and DHCP services.
- SQL Server and a synthetic clinical application.
- Backup, monitoring and gateway services.
- Administrative access through Tailscale.

The environment requires a structured modernisation approach that considers service availability, security, recovery objectives, cost and operational complexity.

A single migration approach may not be suitable for every workload.

## Decision

Adopt the AWS 6Rs migration framework as the initial workload assessment model:

1. **Rehost:** Move workloads with minimal architectural changes.
2. **Replatform:** Make limited platform improvements without redesigning the entire application.
3. **Refactor:** Redesign applications to use cloud-native capabilities.
4. **Repurchase:** Replace existing applications with suitable commercial or SaaS alternatives.
5. **Retire:** Remove workloads that are no longer required.
6. **Retain:** Keep workloads in their existing environment where migration is not currently justified.

Each workload will be assessed individually before a migration decision is approved.

## Rationale

The 6Rs framework provides a structured way to assess different workload characteristics without assuming that every system should move to the cloud.

It supports:

- Reduced migration risk through phased delivery.
- Better alignment between workload requirements and target platforms.
- Identification of applications requiring redesign.
- Improved cost and operational planning.
- Retention of workloads where migration introduces unnecessary risk.

## Consequences

### Positive

- Provides a consistent migration assessment framework.
- Supports hybrid infrastructure planning.
- Encourages workload-level risk and dependency analysis.
- Allows migration priorities to reflect business criticality and recovery objectives.

### Negative

- Requires detailed workload discovery.
- Introduces additional planning and assessment effort.
- Some workloads may require temporary hybrid connectivity.
- Refactoring can increase delivery time and complexity.

## Security and resilience considerations

- Preserve administrative access controls during migration.
- Avoid exposing Proxmox management interfaces directly to the Internet.
- Validate backup and restore procedures before workload migration.
- Consider network segmentation and least-privilege access.
- Review RTO and RPO requirements for every workload.
- Test recovery procedures after migration.

## Alternatives considered

### Lift and shift everything

Rejected because it does not account for workload-specific dependencies, cost or modernisation opportunities.

### Refactor everything

Rejected because a complete redesign would introduce unnecessary complexity and delivery risk for workloads that may not require it.

### Retain the entire estate

Rejected because it would not address the modernisation objectives of the project.

## Implementation approach

1. Complete the Phase 1 discovery inventory.
2. Validate asset dependencies and network flows.
3. Assess each workload against the 6Rs.
4. Identify security, availability and recovery risks.
5. Propose target architectures.
6. Approve migration priorities before Phase 2 implementation.

## References

- AWS Cloud Adoption Framework.
- AWS Prescriptive Guidance: Migration strategies.
