# Criticality and Recovery Scale

## Purpose

This document defines the criticality classifications and recovery targets
used by the ResilienceLab legacy environment.

Each asset in the CMDB must have a criticality level, recovery priority,
Recovery Time Objective (RTO), and Recovery Point Objective (RPO).

These are proposed lab planning targets, not production NHF service-level
commitments.

## Definitions

- **Criticality:** The business and technical impact if an asset becomes unavailable.
- **RTO (Recovery Time Objective):** The maximum target time to restore an asset
  following an outage.
- **RPO (Recovery Point Objective):** The maximum acceptable period of data loss,
  measured in time.
- **Recovery priority:** The order in which an asset should be restored.

## Criticality levels

| Level | Classification | RTO | RPO | Recovery priority |
|---|---|---:|---:|---:|
| C1 | Critical | 1 hour | 15 minutes | 1 - Highest |
| C2 | High | 4 hours | 1 hour | 2 |
| C3 | Medium | 24 hours | 24 hours | 3 |
| C4 | Low | 72 hours | 24 hours | 4 - Lowest |

## Classification guidance

### C1 - Critical

Assets whose failure causes an immediate and significant outage of
essential lab services or prevents recovery of the wider environment.

### C2 - High

Assets that support important services and dependencies. Their failure
causes substantial disruption but may have a temporary workaround.

### C3 - Medium

Assets that support normal lab operations but can tolerate a longer
recovery period without preventing essential services from operating.

### C4 - Low

Assets with limited operational impact. Their recovery can be deferred
until higher-priority services have been restored.

## Recovery planning rules

1. Every CMDB asset must have a criticality classification from C1 to C4.
2. Every asset must have an RTO and RPO recorded in hours.
3. Recovery priority 1 represents the highest recovery priority.
4. Dependencies must be considered when planning recovery order.
5. Infrastructure dependencies, including the hypervisor and network,
   must be considered when restoring dependent services.
6. Recovery targets must be reviewed as the lab architecture evolves.

## Important distinction

Recovery priority does not automatically determine the order in which
assets are restored. Dependencies may require supporting infrastructure
to be recovered before a higher-criticality application can operate.
