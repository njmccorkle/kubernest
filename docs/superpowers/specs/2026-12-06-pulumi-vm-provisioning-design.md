# Task 3: local Pulumi VM provisioning design

Historical design intent. Current behavior is documented in the runbooks and
architecture pages.

## Intent

Prove the Pulumi/Python path by creating and destroying one disposable Alpine
cloud-init VM on Proxmox from the owner's laptop, with Pulumi Cloud state.

## Goals

- A `pulumi/` project (Python, `pulumi-proxmoxve` 8.x) defining one VM.
- Non-secret configuration in `Pulumi.rehearsal.yaml`; credentials only in
  environment variables.
- TLS verification stays on.
- A runbook for token setup, preview, up, destroy, and rollback.

## Non-goals

- Tailscale, k3s, ArgoCD, or Ansible changes (Tasks 4-6).
- Managing existing VMs, the Proxmox host, or TrueNAS.
- Any live apply without separate explicit approval.

## Constraints

- Node `pve`, endpoint `pve.mccorkle.co:8006`, bridge `vmbr0`, storage `ssd2`.
- DHCP addressing; the VM IP is found via OPNsense or Proxmox because the guest
  agent may be absent.
- 2 vCPUs and 4 GiB RAM.
- cloud-init user `alpine` with the key from `~/.ssh/kubernest-pulumi.pub`.
- Pulumi org `njmccorkle`; image `alpine-3.25.0-x86_64-cloudinit-r0.qcow2`.

## Approaches

- **A (chosen):** the VM disk imports the uploaded qcow2 (`import_from`). No
  template, fully in code. Needs the `Import` content type on `local` and the
  file in its import folder.
- B: manual `qm` template, then clone. Matches ADR wording but adds a manual,
  unrecorded step.
- C: Pulumi downloads the image. Unnecessary; the image is already uploaded.

## Left to the builder

- Exact resource arguments and file layout.
- If the image is not importable from its current location, stop and report
  rather than switching approach.
