# Alpine guest readiness

Verify that one disposable Alpine VM is reachable and meets the shared k3s
node floors before installing k3s. This runbook does not change the guest.

## Prerequisites

- An approved dev VM exists and the owner has confirmed SSH reachability.
- The laptop has an SSH key usable as the `alpine` user.
- An Ansible inventory is supplied explicitly.
- The inventory does not contain passwords or private-key paths.
- The target is limited to the approved dev VM.

The repository example is
`ansible/inventory/dev/hosts.yml.example`. Copy it to an untracked inventory
file, replace the placeholder address, and keep credentials in the SSH agent
or the laptop's SSH configuration.

## Run preflight

From the repository root:

```powershell
ansible-playbook -i <approved-inventory> ansible/playbooks/preflight.yml
```

Preflight expects `k3s_nodes` and checks:

- Ansible connectivity.
- Alpine or Ubuntu 24.04.
- At least 2 vCPUs.
- At least 2900 MiB guest-visible memory.
- At least 40 GiB of root filesystem capacity.

## Expected result

Every host in `k3s_nodes` should report a successful ping and all assertions
passing. Unsupported distributions fail at the OS assertion. Resource failures
name the unmet vCPU, memory, or root-storage requirement.

## Live-change boundary

Preflight is read-only, but running it against a live guest still requires
explicit approval of the named inventory and target. If VM 9000 is the target,
record that confirmation before running the command. Do not expand the
inventory to production or existing VMs.

## Rollback

Preflight makes no host changes, so no rollback is required. Correct an
inventory address or SSH configuration and rerun the playbook.
