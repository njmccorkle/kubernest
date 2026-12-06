# Kubernest

Repository for a planned Proxmox-backed k3s homelab: Pulumi/Python (Pulumi
Cloud state) for new VMs, Ansible for guest configuration and k3s on Alpine, and
ArgoCD for cluster resources. Everything runs locally from the owner's laptop
for now.

The repository contains documentation, contribution workflows, and reusable
Ansible connectivity/preflight playbooks. Proxmox provisioning and cluster
deployment are not implemented.

## Documentation

Start with the [documentation home](docs/index.md) or
[local setup guide](docs/getting-started/index.md). See the
[planned architecture](docs/architecture/index.md) and
[active roadmap](docs/reference/implementation-roadmap.md) for the approved
direction and task boundaries.

To preview the site from the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-docs.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

Open <http://127.0.0.1:8000>. Use Python 3.12 to match documentation CI.
For other shells, see the local setup guide.

Contributors and agents should follow [AGENTS.md](AGENTS.md).
