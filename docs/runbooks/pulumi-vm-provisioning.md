# Pulumi VM provisioning

Create and destroy one disposable Alpine cloud-init VM on Proxmox from the
laptop. The Pulumi project is in `pulumi/`. The code is written and unit
tested; VM 9000 has been successfully created and destroyed with Pulumi.

## Prerequisites

- Pulumi CLI logged in to Pulumi Cloud (`pulumi whoami`).
- Python venv with `pulumi/requirements.txt` installed in `pulumi/venv`.
- A dedicated Proxmox user `pulumi@pve` and API token, with `PVEVMAdmin` on
  `/` and `PVEDatastoreUser` on `/storage/ssd2` and `/storage/local`.
- Storage `local` has the **Import** content type, and the cloud image
  `alpine-3.25.0-x86_64-cloudinit-r0.qcow2` is in its import folder, so the
  disk can use `local:import/<file>`.
- The laptop trusts the Proxmox CA. Do not disable TLS verification.
- A public key for initial access in `pulumi/Pulumi.dev.yaml`
  (`kubernest:ssh_public_key`).

## Target environment

Do not set VM `tags`. Proxmox checks `VM.Config.Options` on `/vms/<id>` for
tags before the VM joins its pool, so pool-scoped permissions fail with a 403.
The pool identifies the environment instead.

The VM explicitly uses an empty virtual CD-ROM (`file_id="none"`). Omitting
this setting lets the provider default to the host's physical CD-ROM, which
requires `Sys.Console` at `/`. Do not grant node-console access to work around
that default.

- Pulumi stack `njmccorkle/dev`.
- Proxmox node `pve` at `https://pve.mccorkle.co:8006/`, storage `ssd2`,
  bridge `vmbr0`, VM ID `9000`, resource pool `kubernest/dev` (a child of the
  `kubernest` pool; `production` uses a separate `kubernest/prod` pool). The
  pool must exist before `pulumi up`; create it in the Proxmox UI under
  Datacenter → Permissions → Pools.

For unattended dev `up` or `destroy`, follow the bounded exception in
`AGENTS.md`. Any operation outside that exception requires explicit approval
of its target before applying.

## Set credentials

```powershell
$env:PROXMOX_VE_ENDPOINT = "https://pve.mccorkle.co:8006/"
$env:PROXMOX_VE_API_TOKEN = "pulumi@pve!kubernest=<secret>"
```

Never commit tokens. They exist only in the shell session.

## Preview

```powershell
cd pulumi
pulumi stack select njmccorkle/dev --create
pulumi preview
```

Expected: one `proxmoxve:vm:VmLegacy` to create and no other changes. If the
preview fails because the image cannot be imported, check the Import content
type and file location on `local`.

## Create and destroy

```powershell
pulumi up
pulumi destroy
```

Expected: the VM appears in Proxmox with the cloud-init user `alpine`. Find its
DHCP address in OPNsense or the Proxmox UI (the guest agent is off), then
`ssh -i ~/.ssh/kubernest-pulumi alpine@<address>`.

## Rollback

`pulumi destroy` removes the VM and its disk. If state and Proxmox disagree,
run `pulumi refresh`. If a VM remains after a failed run, delete VM `9000` in
the Proxmox UI and run `pulumi refresh`.

## Unit tests

```powershell
cd pulumi
venv\Scripts\python -m pytest tests -q
```
