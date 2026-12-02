# Kubernest

Kubernest is a planned Proxmox-backed k3s homelab. The approved design uses
Pulumi/Python for new VMs and GitHub repository settings, Ansible for guest
configuration and cluster bootstrap, and ArgoCD for in-cluster configuration.

## Current status

This repository contains documentation and contribution workflows, plus a
Vagrant/VirtualBox rehearsal definition and Ansible connectivity/preflight
tooling. Historical rehearsal results do not establish current VM health.

Proxmox provisioning, Pulumi, private-network deployment workflows, k3s, and
ArgoCD are not implemented. Instructions for future infrastructure must be
labelled as planned until implementation exists.

## Find documentation

- [Getting started](getting-started/index.md): install documentation tools and preview the site.
- [Architecture](architecture/index.md): distinguish the current repository from the planned cluster.
- [Implementation roadmap](reference/implementation-roadmap.md): current task, status, and separate approval boundaries.
- [Documentation runbook](runbooks/documentation-site.md): build, verify, and troubleshoot the site.
- [Documentation conventions](reference/documentation.md): page locations, links, and Mermaid diagrams.
- [Architecture decision](decisions/0004-proxmox-iac-and-deployment-boundaries.md): IaC ownership, state, and deployment boundaries.

The [approved Proxmox design](superpowers/specs/2026-12-01-proxmox-architecture-design.md)
records design intent, not evidence of a deployed environment. The
[initial cluster design](superpowers/specs/2026-11-25-kubernest-design.md) remains
available as history.
