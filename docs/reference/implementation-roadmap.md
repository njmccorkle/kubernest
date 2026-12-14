# Implementation roadmap

This is the active roadmap for the Proxmox architecture in
[ADR 0004](../decisions/0004-proxmox-iac-and-deployment-boundaries.md).

## Current task

**Task 4, environment-scoped Pulumi permissions, is complete.** The
privilege-separated Pulumi token has custom roles scoped to the dev pool,
required datastores, and `vmbr0`; root-scoped `PVEVMAdmin` was removed. The
runbook records the separate admin bootstrap path and production's separate
future pool and credential. Validation on node `pve`: VM 9000 was created and
destroyed successfully, and the token received HTTP 403 for hand-built VM
103. The VM resource is absent from Pulumi state.

Task 5 is split into separately approved and separately shipped increments:

- **Task 5a, Alpine guest readiness:** generalize preflight and validate one
  disposable Alpine VM. This increment is in progress.
- **Task 5b, single-node k3s:** prepare the guest and install a pinned k3s
  server on VM 9000 or an explicitly approved dev VM.
- **Task 5c, three-node k3s:** expand the cluster to three dev server nodes
  and verify embedded-etcd health.

Task 6 has not started.

## Tasks

| Task | Scope and deliverable | Status |
| --- | --- | --- |
| 1. Record architecture | Original design, ADR, and ownership rules | Complete; documentation only |
| 2. Simplify and record discovery | Reduced scope and known Proxmox inputs | Complete; documentation only |
| 3. Local VM provisioning | Pulumi/Python project with Pulumi Cloud state; one disposable Alpine cloud-init VM created and destroyed from the laptop | Complete |
| 4. Environment-scoped Pulumi permissions | Create a Proxmox resource pool for Pulumi-managed dev VMs; set `pool_id`; replace root-scoped VM-admin access with a privilege-separated token and least-privilege ACLs for that pool and required datastores; manage pool setup through a separate admin/bootstrap path; verify access is denied to a hand-built VM. Document production as a separate pool and credential, to be provisioned only when production Pulumi is explicitly in scope. | Complete; create/destroy and VM 103 denial verified |
| 5a. Alpine guest readiness | Generalise preflight for Alpine and Ubuntu; verify one disposable dev VM is reachable and meets resource floors | In progress |
| 5b. Single-node k3s | Ansible guest preparation and pinned k3s install on one disposable dev VM | Not started; not approved |
| 5c. Three-node k3s | Expand the dev cluster to three server nodes and verify embedded-etcd health | Not started; not approved |
| 6. ArgoCD bootstrap | Ansible installs ArgoCD; manual sync initially | Not started; not approved |

## Approval boundaries

Show the complete proposed scope and plan before asking for approval. Approval
of one task does not authorize later tasks. Stop after completing or blocking
the current task and wait for explicit approval of the next.

Configuration edits and PR merges do not authorize live application. Confirm
the Proxmox target, Ansible inventory, or Kubernetes context before each
approved live change.

## Scope exclusions

Existing VMs, Proxmox host reconfiguration, and TrueNAS are outside this
roadmap. Tailscale is deferred until a documented remote-access need is
approved as a separate task.
