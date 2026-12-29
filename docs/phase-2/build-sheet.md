| VM | VMID | Role | IP (lab subnet 10.10.50.0/24) | RAM |
| :--- | :--- | :--- | :--- | :--- |
| rl-rtr01 | 5010 | RRAS / NAT | WAN: DHCP from home LAN; LAN: 10.10.50.1 | 2 GB |
| rl-dc01 | 5011 | AD DS, DNS, DHCP | 10.10.50.10 | 4 GB |
| rl-dc02 | 5012 | AD DS replica, DNS | 10.10.50.11 | 3 GB |
| rl-ws01 | 5013 | Windows 10 client | DHCP (.100–.200) | 4 GB |
| rl-sql01 | 5014 | SQL Server | 10.10.50.20 | 6 GB |
| rl-app01 | 5015 | FastAPI app (Ubuntu) | 10.10.50.30 | 2 GB |


## Stage 1 - Windows Server template
| Item | Value |
|---|---|
| VMID / name | 5099 / tpl-ws2022 |
| OS | Windows Server 2022 Standard (Desktop Experience), Evaluation |
| Eval expiry | <install date + 180 days> |
| Storage | vmdata (dir), qcow2, 60 GB, discard + iothread |
| Firmware | OVMF (UEFI), q35, VirtIO SCSI single |
| Guest tools | virtio-win guest tools, QEMU guest agent, SPICE vdagent |
| Patched to | <date of last Windows Update> |
| Generalised | sysprep /generalize /oobe /shutdown |
| Console | std VGA, clipboard=vnc (inherited by clones) |
| Client ISO note | Windows 11 Enterprise eval used (Windows 10 eval no longer available) |
| Evidence | evidence/phase-2/stage1-template.txt, stage1-template-hardware.png |


## Stage 2 - RTR01 (5010)
| Item | Value |
|---|---|
| Role | RRAS NAT, single egress for 10.10.50.0/24 |
| WAN | net0 / vmbr0, DHCP from home LAN |
| LAN | net1 / vmbr10, 10.10.50.1/24, no gateway |
| Domain | Not joined (edge device - decision recorded for identity boundary, F-xx) |
| Evidence | evidence/phase-2/rtr01-nat.txt |
