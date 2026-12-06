# Implementation roadmap

This is the active roadmap for the Proxmox architecture in
[ADR 0004](../decisions/0004-proxmox-iac-and-deployment-boundaries.md).

## Current task

**Task 3, local Pulumi VM provisioning, is complete.** The Pulumi project and
runbook are written; VM 9000 was successfully created and destroyed with
Pulumi. Task 4 is next; only its roadmap entry is approved, not implementation.

Tasks 4-7 have not started.

## Tasks

| Task | Scope and deliverable | Status |
| --- | --- | --- |
| 1. Record architecture | Original design, ADR, and ownership rules | Complete; documentation only |
| 2. Simplify and record discovery | Reduced scope and known Proxmox inputs | Complete; documentation only |
| 3. Local VM provisioning | Pulumi/Python project with Pulumi Cloud state; one disposable Alpine cloud-init VM created and destroyed from the laptop | Complete |
| 4. Environment-scoped Pulumi permissions | Create a Proxmox resource pool for Pulumi-managed dev VMs; set `pool_id`; replace root-scoped VM-admin access with a privilege-separated token and least-privilege ACLs for that pool and required datastores; manage pool setup through a separate admin/bootstrap path; verify access is denied to a hand-built VM. Document production as a separate pool and credential, to be provisioned only when production Pulumi is explicitly in scope. | Not started; implementation not approved |
| 5. Tailscale VM | Owner-created Tailscale VM, documented; Ansible configuration if wanted | Not started; not approved |
| 6. k3s on Alpine | Ansible guest preparation and k3s install on new VMs; generalise the Ubuntu-only preflight | Not started; not approved |
| 7. ArgoCD bootstrap | Ansible installs ArgoCD; manual sync initially | Not started; not approved |

## Approval boundaries

Show the complete proposed scope and plan before asking for approval. Approval
of one task does not authorize later tasks. Stop after completing or blocking
the current task and wait for explicit approval of the next.

Configuration edits and PR merges do not authorize live application. Confirm
the Proxmox target, Ansible inventory, or Kubernetes context before each
approved live change.

## Scope exclusions

Existing VMs, Proxmox host reconfiguration, and TrueNAS are outside this
roadmap.
