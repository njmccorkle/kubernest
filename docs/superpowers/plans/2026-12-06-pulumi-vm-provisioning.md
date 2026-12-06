# Pulumi VM Provisioning Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Define one disposable Alpine cloud-init Proxmox VM in Pulumi/Python, previewable from the laptop.

**Architecture:** A `pulumi/` project with one `proxmoxve.vm.VirtualMachine` whose disk imports the uploaded qcow2. Config lives in `Pulumi.rehearsal.yaml`; the API token comes from environment variables.

**Tech Stack:** Python, Pulumi, `pulumi-proxmoxve` 8.x, pytest, MkDocs.

**Spec:** `docs/superpowers/specs/2026-12-06-pulumi-vm-provisioning-design.md`

## Global Constraints

- Node `pve`, endpoint `https://pve.mccorkle.co:8006/`, bridge `vmbr0`, storage `ssd2`.
- 2 vCPUs, 4096 MiB RAM, DHCP, cloud-init user `alpine`.
- TLS verification on; no secrets in Git.
- No live `pulumi up` without separate approval. Only `pulumi preview` is allowed.
- Conventional Commits with the Copilot co-author trailer.

## Review Focus

- Config missing a required key: fails with a clear error naming the key.
- Public key file content with trailing newline: trimmed before use.
- VM ID collision with an existing VM: preview/up fails rather than adopting.
- Image not importable from `local`: preview error is documented in the runbook.
- Token in Git or Pulumi config: never; only environment variables.

---

### Task 1: Pulumi project and VM definition

**Files:**
- Create: `pulumi/Pulumi.yaml`, `pulumi/Pulumi.rehearsal.yaml`, `pulumi/requirements.txt`, `pulumi/vm_config.py`, `pulumi/__main__.py`
- Test: `pulumi/tests/test_vm_config.py`

**Interfaces:**
- Produces: `VmSettings` dataclass and `load_settings(config: pulumi.Config) -> VmSettings` in `vm_config.py`; `__main__.py` exports `vm_id` and `mac_address`.

- [ ] **Step 1: Write failing tests** in `test_vm_config.py`: `test_missing_required_key_names_key` (error message contains the key), `test_public_key_is_stripped` (trailing newline removed), `test_defaults_are_2_vcpu_4096_mib`.
- [ ] **Step 2: Run** `python -m pytest pulumi/tests -v` from a venv with `pulumi/requirements.txt`. Expected: FAIL (module missing).
- [ ] **Step 3: Implement** `load_settings` using `config.require`/`require_int` with defaults `cores=2`, `memory_mb=4096`; reads the public key text from config value `ssh_public_key`.
- [ ] **Step 4: Implement** `__main__.py` creating the VM: `node_name=pve`, `cpu.cores`, `memory.dedicated`, disk on `ssd2` with `import_from` the image file ID, `network_devices` on `vmbr0`, `initialization` with DHCP and user `alpine` plus key, `agent.enabled=False`. Export `vm_id` and `mac_address`.
- [ ] **Step 5: Add** `Pulumi.rehearsal.yaml` with non-secret values: node, storage, bridge, image file ID (`local:import/alpine-3.25.0-x86_64-cloudinit-r0.qcow2`), VM ID, hostname.
- [ ] **Step 6: Run** the tests again. Expected: PASS.
- [ ] **Step 7: Commit** `feat(pulumi): define disposable Alpine VM`.

### Task 2: Preview verification, runbook, and docs

**Files:**
- Create: `docs/runbooks/pulumi-vm-provisioning.md`
- Modify: `mkdocs.yml`, `docs/architecture/index.md`, `docs/decisions/0004-proxmox-iac-and-deployment-boundaries.md`, `docs/reference/implementation-roadmap.md`, `.gitignore` (only if needed)

- [ ] **Step 1: Confirm target** with the owner (Proxmox `pve`, stack `njmccorkle/rehearsal`), then run `pulumi preview --stack rehearsal` with the token in env vars. Expected: one VM to create, or a documented import error.
- [ ] **Step 2: Write runbook:** prerequisites (token roles, `Import` content type, env vars), commands (`preview`, `up`, `destroy`), expected results, rollback.
- [ ] **Step 3: Update** architecture, ADR (import instead of clone), and roadmap status to "implemented; live apply awaiting approval". Add the runbook to `mkdocs.yml`.
- [ ] **Step 4: Run** `python -m mkdocs build --strict`. Expected: success.
- [ ] **Step 5: Commit** `docs: add Pulumi VM provisioning runbook`.

### Live apply (separate approval required)

Not part of this plan. After review I will ask for explicit approval, naming the stack and Proxmox target, before one `pulumi up` and one `pulumi destroy`.
