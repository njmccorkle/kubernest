# Pulumi VM provisioning

Create and destroy one disposable Alpine cloud-init VM on Proxmox from the
laptop. The Pulumi project is in `pulumi/`. The code is written and unit
tested; VM 9000 has been successfully created and destroyed with Pulumi.

## Prerequisites

- Pulumi CLI logged in to Pulumi Cloud (`pulumi whoami`).
- Python venv with `pulumi/requirements.txt` installed in `pulumi/venv`.
- A dedicated Proxmox user `pulumi@pve` and privilege-separated API token
  `pulumi@pve!kubernest`. The scoped custom roles and ACLs below are the
  intended replacement for root-scoped `PVEVMAdmin`; they still require
  validation on the Proxmox host before being treated as verified.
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
  bridge `vmbr0`, VM ID `9000`, and resource pool `kubernest/dev`, a child of
  `kubernest`. The pool must exist before `pulumi up`; create it in the
  Proxmox UI under
  Datacenter → Permissions → Pools.

For unattended dev `up` or `destroy`, follow the bounded exception in
`AGENTS.md`. Any operation outside that exception requires explicit approval
of its target before applying.

## Admin bootstrap: scoped roles and ACLs

Run these shell commands on the Proxmox host as an administrator, separately
from the Pulumi identity. Do not grant the Pulumi user or token `PVEVMAdmin`
on `/`. The token must use privilege separation: its effective permissions
are the intersection of the user's ACLs and the token's ACLs, so assign the
scoped roles to both.

The VM role below matches the current `pulumi/__main__.py` configuration. It
does not grant VM console, clone, migration, snapshot, node, pool-management,
user-management, or ACL-management privileges. `VM.Config.HWType` is required
by the provider when creating VM 9000. The scoped roles were validated by
creating and destroying VM 9000 on node `pve`, and the token received HTTP 403
when tested against hand-built VM 103.

```shell
pveum role add KubernestPulumiVM --privs \
  "VM.Allocate,VM.Audit,VM.PowerMgmt,VM.Config.CPU,VM.Config.Memory,VM.Config.Disk,VM.Config.Network,VM.Config.CDROM,VM.Config.Cloudinit,VM.Config.Options,VM.Config.HWType"
pveum role add KubernestPulumiStorage --privs \
  "Datastore.Audit,Datastore.AllocateSpace"
pveum role add KubernestPulumiImageRead --privs "Datastore.Audit"
pveum role add KubernestPulumiNetwork --privs "SDN.Use"
```

For an existing role, use `pveum role modify` with the same privilege lists.
Create `pulumi@pve` in Datacenter → Permissions → Users and create the
`kubernest/dev` pool as described in Target environment before assigning its
ACL.

If the token does not already exist, create it with privilege separation
enabled. If it exists, confirm privilege separation is enabled; recreate it
if it is not. Proxmox displays a new token secret only once; store it securely
and never paste it into a committed file or command output.

```shell
pveum user token add pulumi@pve kubernest --privsep 1
```

Inspect `pveum acl list`. If `PVEVMAdmin` remains for this user or token at
`/` or `/pool/kubernest/dev`, remove only those entries:

```shell
pveum acl delete / --users pulumi@pve --roles PVEVMAdmin
pveum acl delete / --tokens 'pulumi@pve!kubernest' --roles PVEVMAdmin
pveum acl delete /pool/kubernest/dev --users pulumi@pve --roles PVEVMAdmin
pveum acl delete /pool/kubernest/dev --tokens 'pulumi@pve!kubernest' --roles PVEVMAdmin
```

Then assign the custom roles to both principals:

```shell
pveum acl modify /pool/kubernest/dev \
  --users pulumi@pve --roles KubernestPulumiVM --propagate 1
pveum acl modify /pool/kubernest/dev \
  --tokens 'pulumi@pve!kubernest' --roles KubernestPulumiVM --propagate 1
pveum acl modify /storage/ssd2 \
  --users pulumi@pve --roles KubernestPulumiStorage
pveum acl modify /storage/ssd2 \
  --tokens 'pulumi@pve!kubernest' --roles KubernestPulumiStorage
pveum acl modify /storage/local \
  --users pulumi@pve --roles KubernestPulumiImageRead
pveum acl modify /storage/local \
  --tokens 'pulumi@pve!kubernest' --roles KubernestPulumiImageRead
```

The confirmed ACL path that owns `vmbr0` is
`/sdn/zones/localnetwork/vmbr0`; do not grant this role at `/`.

```shell
pveum acl modify /sdn/zones/localnetwork/vmbr0 \
  --users pulumi@pve --roles KubernestPulumiNetwork
pveum acl modify /sdn/zones/localnetwork/vmbr0 \
  --tokens 'pulumi@pve!kubernest' --roles KubernestPulumiNetwork
```

If `PVEDatastoreUser` remains on either storage for this user or token, remove
those entries after the custom ACLs are in place:

```shell
pveum acl delete /storage/ssd2 --users pulumi@pve --roles PVEDatastoreUser
pveum acl delete /storage/ssd2 --tokens 'pulumi@pve!kubernest' --roles PVEDatastoreUser
pveum acl delete /storage/local --users pulumi@pve --roles PVEDatastoreUser
pveum acl delete /storage/local --tokens 'pulumi@pve!kubernest' --roles PVEDatastoreUser
```

Confirm the resulting network ACL uses only `SDN.Use` on the `vmbr0` network
object. Remove any broad network grant at `/`; do not change unrelated
principals. Validate the network path and role with the VM create/destroy
procedure below.

Confirm the resulting ACL list has no `PVEVMAdmin` grant at `/` or on the dev
pool and no `PVEDatastoreUser` grant on the two storages for the Pulumi user
or token. If the custom role fails a required operation, stop and inspect the
denied permission; do not restore root-scoped access. Remove the new role
assignments if backing out is necessary, then review the missing privilege
before retrying.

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

## Verify the access boundary

Use the existing hand-built QEMU VM 103 on node `pve`, outside
`kubernest/dev`. The API request must return HTTP 403; a different response
is not a successful denial check.

```powershell
$handBuiltVmId = "103"
$uri = "$($env:PROXMOX_VE_ENDPOINT.TrimEnd('/'))/api2/json/nodes/pve/qemu/$handBuiltVmId/status/current"
$headers = @{ Authorization = "PVEAPIToken=$env:PROXMOX_VE_API_TOKEN" }
$denied = $false
try {
  Invoke-RestMethod -Uri $uri -Headers $headers -ErrorAction Stop | Out-Null
} catch {
  $response = $_.Exception.Response
  if ($response -and [int]$response.StatusCode -eq 403) {
    $denied = $true
  } else {
    throw
  }
}
if (-not $denied) {
  throw "Expected HTTP 403 for the hand-built VM; access was not denied."
}
"Confirmed: the Pulumi token cannot access the hand-built VM."
```

Then use `pulumi preview` and the bounded dev-only apply procedure in
`AGENTS.md` to verify the token can create and destroy VM `9000`. The preview
must contain no changes to resources other than `dev-vm`. Record the result of
both checks before marking roadmap Task 4 complete.

Production is not provisioned by this task. When it is explicitly in scope,
use a separate `kubernest/prod` pool and a distinct user/token and credentials;
do not reuse the dev token.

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
