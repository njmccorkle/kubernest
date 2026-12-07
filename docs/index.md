# Kubernest

Kubernest is a planned Proxmox-backed k3s homelab. The design uses
Pulumi/Python for new VMs, Ansible for guest configuration and k3s on Alpine,
and ArgoCD for in-cluster configuration, all run locally for now.

## Current status

This repository contains documentation, contribution workflows, and reusable
Ansible connectivity/preflight playbooks.

A Pulumi project for one disposable Proxmox VM exists but has not been applied
live. k3s and ArgoCD are not implemented. Instructions for future infrastructure
must be labelled as planned until implementation exists.

## Find documentation

- [Getting started](getting-started/index.md): install documentation tools and preview the site.
- [Architecture](architecture/index.md): distinguish the current repository from the planned cluster.
- [Implementation roadmap](reference/implementation-roadmap.md): current task, status, and separate approval boundaries.
- [Documentation runbook](runbooks/documentation-site.md): build, verify, and troubleshoot the site.
- [Documentation conventions](reference/documentation.md): page locations, links, and Mermaid diagrams.
- [Pulumi VM provisioning](runbooks/pulumi-vm-provisioning.md): preview, create, and destroy the disposable VM.
- [Architecture decision](decisions/0004-proxmox-iac-and-deployment-boundaries.md): IaC ownership and scope.
