# Getting started

## Prerequisites

Clone this repository and open a shell at its root. Use Python 3.12 to match
documentation CI. You do not need cluster credentials to edit or preview docs.

## Install documentation dependencies

Create a virtual environment:

```text
python -m venv .venv
```

In PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-docs.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

On Linux or macOS, activate the environment and use its Python:

```sh
. .venv/bin/activate
python -m pip install -r requirements-docs.txt
python -m mkdocs serve
```

Open <http://127.0.0.1:8000>. MkDocs rebuilds pages as you edit them.
Stop the preview with Ctrl+C.

## Before opening a pull request

Follow the [documentation conventions](../reference/documentation.md) and run
the [strict build](../runbooks/documentation-site.md#build-and-verify).
Use a Conventional Commit PR title, such as `docs: document cluster recovery`.

## Infrastructure

Follow the [active roadmap](../reference/implementation-roadmap.md) for local
Proxmox provisioning and cluster setup.

The existing Ansible playbooks require an explicit inventory containing the
`k3s_nodes` group. Run Ansible from a Linux shell, such as WSL on Windows.
See [Node requirements](../reference/node-requirements.md) for the inventory
contract and current preflight checks.
