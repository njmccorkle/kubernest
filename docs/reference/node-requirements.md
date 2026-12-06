# Node requirements and inventory contract

## Inventory groups

Shared playbooks target the environment-neutral `k3s_nodes` group. Each
environment inventory also defines an environment group, such as `rehearsal`,
that holds addresses, the SSH user, the private-key lookup, host-key behavior,
and any resource overrides.

- `k3s_nodes` contains cluster membership and shared node settings only.
- Every inventory must expose `k3s_nodes`, with addresses and credentials
  supplied for the target environment.
- Keep plaintext credentials out of inventories.

Pass the target inventory explicitly with `ansible-playbook -i <inventory>`.
The repository does not configure a default inventory.

## Preflight checks

`ansible/playbooks/preflight.yml` does not change hosts. For every node in
`k3s_nodes` it gathers facts, pings the node, and asserts:

- Ubuntu 24.04.
- At least `k3s_min_vcpus` vCPUs.
- At least `k3s_min_memory_mb` MiB of guest-visible memory. Allow for memory
  reserved by the OS and firmware when sizing VMs.
- At least `k3s_min_root_bytes` of root filesystem capacity.

Failures name the unmet requirement. Preflight is separate from host
preparation.

## Where the thresholds are defined

| Variable | Shared default |
| --- | --- |
| `k3s_min_vcpus` | 2 |
| `k3s_min_memory_mb` | 2900 |
| `k3s_min_root_bytes` | 42949672960 (40 GiB) |

- Shared defaults: `ansible/playbooks/group_vars/all/k3s_requirements.yml`.

Put overrides in the inventory's `group_vars` directory. Variables defined
inside the inventory file rank below the playbook-adjacent `group_vars/all`, so
the shared defaults would win. The shared resource floors are recorded in
[0003](../decisions/0003-rehearsal-node-resource-floors.md).
