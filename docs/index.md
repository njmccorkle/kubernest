# Kubernest

Kubernest is a planned Proxmox-backed k3s homelab. The design uses
Pulumi/Python for new VMs, Ansible for guest configuration and k3s on Alpine,
and ArgoCD for in-cluster configuration, all run locally for now.

## Current status

This repository contains documentation and contribution workflows, plus a
Vagrant/VirtualBox rehearsal definition and Ansible connectivity/preflight
tooling. Historical rehearsal results do not establish current VM health.

Proxmox provisioning, Pulumi, k3s, and ArgoCD are not implemented. Instructions for future infrastructure must be
labelled as planned until implementation exists.

## Find documentation

- [Getting started](getting-started/index.md): install documentation tools and preview the site.
- [Architecture](architecture/index.md): distinguish the current repository from the planned cluster.
- [Implementation roadmap](reference/implementation-roadmap.md): current task, status, and separate approval boundaries.
- [Documentation runbook](runbooks/documentation-site.md): build, verify, and troubleshoot the site.
- [Documentation conventions](reference/documentation.md): page locations, links, and Mermaid diagrams.
- [Architecture decision](decisions/0004-proxmox-iac-and-deployment-boundaries.md): IaC ownership and scope.

The [original Proxmox design](superpowers/specs/2026-12-01-proxmox-architecture-design.md)
is superseded in scope by ADR 0004 and records design intent only. The
[initial cluster design](superpowers/specs/2026-11-25-kubernest-design.md) remains
available as history.
