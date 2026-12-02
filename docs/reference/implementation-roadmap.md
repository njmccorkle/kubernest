# Implementation roadmap

This is the active roadmap for the
[approved Proxmox architecture](../superpowers/specs/2026-12-01-proxmox-architecture-design.md).
It replaces the rollout sequence in the
[historical end-to-end plan](../superpowers/plans/2026-11-26-kubernest-implementation.md).
Historical completion records remain evidence of past work, not permission to
continue the old sequence.

## Current task

**Task 1: Record the approved architecture and roadmap is complete.** It contains
documentation and ownership-rule changes only, under its separately approved
[documentation plan](../superpowers/plans/2026-12-01-record-proxmox-architecture.md).

**Next task: Task 2, read-only discovery, awaiting separate approval.**
Tasks 2-7 have not started and are not approved. Architecture approval does not
approve those tasks, account creation, network changes, or deployment.

## Tasks

| Task | Scope and deliverable | Status |
| --- | --- | --- |
| 1. Record architecture | Approved design, ADR 0004, current architecture, ownership rules, and this roadmap | Complete; documentation only |
| 2. Read-only discovery | Proxmox/Pulumi compatibility, environment inputs, provider permissions, GitHub protection support, and Tailscale bootstrap requirements | Not started; awaiting separate approval |
| 3. GitHub safeguards | Laptop bootstrap/import of selected repository safeguards and a record of unsupported settings | Not started; not approved |
| 4. Private connectivity | New gateway bootstrap/import, scoped hosted-runner connectivity, and rejected-access checks | Not started; not approved |
| 5. Disposable VM rehearsal | One new VM, repeatable lifecycle, Ansible connectivity, and approved targeted cleanup | Not started; not approved |
| 6. Cluster bootstrap | Shared guest preparation and k3s/ArgoCD bootstrap for new lab VMs, with manual ArgoCD sync initially | Not started; not approved |
| 7. Recovery exercises | Recovery/security-boundary verification and operational documentation | Not started; not approved |

## Approval boundaries

Show the complete proposed scope, design, and implementation plan before asking
for approval. Approval of one task does not authorize planning, preparation,
implementation, or verification of later tasks.

Stop after completing or blocking the current task. Identify the next task and
wait for explicit approval before starting it.

Configuration edits and PR merges do not authorize live application. Confirm
the named GitHub repository, Proxmox target, Ansible inventory, or Kubernetes
context, as applicable, before separately approved live changes.

For planned hosted deployment jobs, environment approval must precede the job's
network and credential access. The solo owner may approve their own runs.
ArgoCD changes initially require explicit approval and manual sync of the named
Application/context.

## Scope exclusions

Existing VMs, Proxmox host reconfiguration/upgrades, TrueNAS migration, existing
workload migration, additional-host expansion, and physical-host HA are outside
this roadmap. Existing VirtualBox rehearsal definitions and commands remain
available; this roadmap does not remove or redevelop them.

Proxmox VE `9.3.1` is owner-reported. Provider compatibility, exact network and
storage inputs, supported tool versions, credentials/permissions, and VM sizing
remain discovery work for Task 2, not completed architecture validation.
