# 0003: Node resource floors

## Status

Accepted. Updated on 2026-12-05 to retain the shared requirements for Proxmox
VMs.

## Context

The Ansible preflight checks node resources before host preparation.
Environment inventories can override the shared resource requirements.

## Decision

Keep one shared preflight playbook with default floors of 2 vCPUs, 2900 MiB of
guest-visible memory, and 40 GiB of root filesystem capacity.

See [Node requirements](../reference/node-requirements.md) for the variables
and inventory contract.

## Consequences

Environments without overrides use the shared defaults. Size VM memory to
account for memory reserved by the OS and firmware.
