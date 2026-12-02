# Record Proxmox Architecture Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans for native execution, or superpowers:subagent-driven-development if the owner selects that method. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Record the approved Proxmox architecture and replace the active documentation roadmap without implementing infrastructure.

**Architecture:** One public GitHub repository contains Pulumi/Python VM and GitHub administration definitions, Ansible guest configuration, and ArgoCD cluster definitions. Private Free Pulumi Cloud state and gated GitHub-hosted jobs over Tailscale are planned, not implemented. This plan covers only Task 1 of the approved roadmap.

**Tech Stack:** Markdown, MkDocs, existing Mermaid renderer, Git; Pulumi/Python, Proxmox VE 9.3.1, Ansible, k3s, ArgoCD, GitHub Actions, and Tailscale are documented future components.

**Spec:** The architecture approved in this conversation, recorded at [Proxmox architecture design](../specs/2026-12-01-proxmox-architecture-design.md).

## Global Constraints

- No repository edits until this implementation plan is approved.
- No live changes, account creation, credentials, dependency-manifest changes, infrastructure scaffolding, VM imports, or provisioning.
- Existing VMs, TrueNAS, Proxmox host configuration, and VirtualBox rehearsal definitions remain untouched.
- Do not implement or investigate Task 2 or later; do not resume Task 3 of the old rollout plan.
- Keep new architecture labelled planned and historical validation labelled historical.
- Preserve shared environment-neutral Ansible definitions and existing rehearsal commands.
- Record a public repository with GitHub environments, environment secrets, required-reviewer approval before privileged jobs, selected deployment branches, and no administrator bypass.
- Permit the solo owner to approve their own deployment runs; do not enable prevention of self-review.
- GitHub administration initially runs from the laptop, never with credentials available to lab jobs.
- Separate Pulumi stacks do not guarantee credential isolation on a personal backend account.
- Use relative Markdown links, add pages to MkDocs navigation, and preview changed Mermaid diagrams in a browser.
- Use one Conventional Commit with the required Copilot co-author trailer after validation, only as part of approved execution. Do not open or merge a PR without a separate request.

## Review Focus

- Historical material appears active: supersession notices and navigation must identify the new roadmap without rewriting historical results.
- VM ownership conflicts: root rules and ADR 0002 must distinguish Pulumi VM lifecycle from Ansible guest configuration.
- Approval bypass: docs must not imply merging authorizes infrastructure application or enables automatic ArgoCD sync.
- False deployment claims: no page may describe planned runners, Pulumi, gateway, k3s, or ArgoCD as installed.
- Broken links or diagrams: strict MkDocs build and browser inspection must cover all new pages and the changed architecture diagram.

---

### Task 1: Record the approved architecture and active roadmap

**Files:**
- Create: `docs/superpowers/specs/2026-12-01-proxmox-architecture-design.md` - the approved design, including alternatives, ownership, security, recovery, and exclusions.
- Create: `docs/decisions/0004-proxmox-iac-and-deployment-boundaries.md` - accepted architecture decision, with status, context, decision, and consequences.
- Create: `docs/reference/implementation-roadmap.md` - the authoritative seven-task roadmap, approval boundaries, and current status.
- Create: `docs/superpowers/plans/2026-12-01-record-proxmox-architecture.md` - copy of this approved Task 1 plan, for execution history.
- Modify: `AGENTS.md` - clarify Pulumi VM/GitHub ownership, Ansible guest ownership, and ArgoCD bootstrap/handoff without weakening existing rules.
- Modify: `README.md` - short planned-architecture introduction and documentation links.
- Modify: `docs/index.md` - accurate current status and links to current architecture and roadmap.
- Modify: `docs/architecture/index.md` - planned ownership, bootstrap, trust boundaries, and Mermaid diagram.
- Modify: `docs/getting-started/index.md` - distinguish existing optional VirtualBox/WSL rehearsal from planned Proxmox/hosted execution; leave commands intact.
- Modify: `docs/decisions/0002-cluster-bootstrap-and-networking.md` - precise partial-supersession notice linking ADR 0004.
- Modify: `docs/superpowers/specs/2026-11-25-kubernest-design.md` - historical/supersession notice only.
- Modify: `docs/superpowers/plans/2026-11-26-kubernest-implementation.md` - historical/supersession notice only; preserve task checkboxes and recorded results.
- Modify: `mkdocs.yml` - register new pages and label old rollout material historical.

**Interfaces:**
- Consumes: the approved conversation design and existing implemented-rehearsal documentation.
- Produces: one current architecture page, one accepted ADR, one active roadmap, and traceable historical documents.
- Future tasks consume these documents only after separate approval. No executable infrastructure interface is introduced.

- [x] **Step 1: Check the workspace and scoped inputs.**

Run `git status --short` and reread the listed files before editing. Preserve unrelated changes; stop if they conflict. Check existing ADR filenames before using number 0004. Read `ansible/AGENTS.md` only if a later separately approved scope actually modifies Ansible; this task does not.

- [x] **Step 2: Record the approved design and this plan.**

Create the design with the full approved content: scope, alternatives, selected tools, resource ownership, gateway bootstrap/import, public-CI isolation, live approvals, state/secrets, recovery, layout, and seven separately approved tasks. Identify Proxmox VE 9.3.1 as owner-reported, not provider-validated. Save this plan at its repository path only after plan approval. Do not add requirements that were not approved.

- [x] **Step 3: Record ADR 0004 and reconcile ownership rules.**

Record Pulumi/Python, Free Pulumi Cloud state, hosted runners over Tailscale, and laptop-only GitHub administration. Distinguish new VM lifecycle from guest configuration and initial ArgoCD bootstrap from ongoing reconciliation. Preserve the gateway's separate protected stack and exclusion of existing resources.

In ADR 0002, mark the production-VM Ansible ownership decision superseded and the old version/network assumptions subject to later discovery before Proxmox use. Preserve its historical content. Do not select a new k3s pin, API endpoint, service pool, or Traefik ownership change in this task.

- [x] **Step 4: Write the active roadmap and mark old documents historical.**

The new roadmap contains only:

1. Record approved architecture, decisions, ownership rules, and roadmap.
2. Read-only provider/environment discovery and compatibility planning.
3. Bootstrap/import GitHub safeguards from the laptop, with apply approval.
4. Bootstrap the gateway, import only its new VM, and verify restricted connectivity.
5. Provision and validate one disposable new VM, then approved targeted cleanup.
6. Implement new lab guest preparation and k3s/ArgoCD bootstrap.
7. Exercise recovery/security boundaries and finish operational documentation.

Initially mark Task 1 in progress and Tasks 2-7 not started/not approved. Keep workload migration, extra-host expansion, and TrueNAS migration outside this roadmap. Add top-level notices to the old design and rollout linking the new architecture/roadmap; leave their original bodies and results unchanged.

- [x] **Step 5: Update current-facing documentation and navigation.**

Describe the existing documentation/CI and Vagrant/Ansible rehearsal foundation as implemented, but not freshly live-verified. Describe Pulumi, hosted deployment jobs, gateway, k3s, and ArgoCD as planned.

Keep the README short. Link the current architecture to ADR 0004 and the new roadmap. Preserve getting-started rehearsal commands and shared-definition guidance. Add each new documentation page to `mkdocs.yml`; distinguish the old rollout as historical.

Replace the planned architecture diagram to show isolated public PR checks, approval before hosted Tailscale access, laptop GitHub administration/bootstrap, Pulumi VM ownership, Ansible guest/bootstrap ownership, and ArgoCD manual-sync ownership. Show Free Pulumi Cloud state separately. Do not imply public CI can reach the lab or that TrueNAS is required.

- [x] **Step 6: Verify documentation content and scope.**

Check each Review Focus item against the changed pages:

- Historical notices link to the new authoritative material without changing old completed results.
- No current rule assigns new Proxmox VM lifecycle to Ansible.
- Privileged jobs require approval before network/credential access; merging alone is not apply approval; ArgoCD starts with manual sync.
- Solo-owner self-approval is permitted, and personal-state credential limits are explicit.
- No planned component is described as deployed.
- `git diff --name-only` contains only the listed files; no changes to Ansible, Vagrant, executable workflows, provider files, or dependency manifests.

- [x] **Step 7: Build and preview the documentation.**

Use the existing documented Python environment. Run `python -m mkdocs build --strict`; expect exit 0 with no warnings. Install `requirements-docs.txt` only if the command fails because documentation dependencies are missing.

Run `python -m mkdocs serve --dev-addr 127.0.0.1:8000` as a bounded preview helper. Verify HTTP readiness, open the site in the browser canvas, and inspect the architecture diagram and new navigation links. Expect rendered Mermaid with the correct trust/ownership boundaries and no broken pages. Stop the helper before handing control back. Do not commit generated `site` output.

Run `git diff --check`; expect exit 0 and no output. Documentation-only work does not require VM, Ansible connectivity, provider, or deployment tests.

- [x] **Step 8: Record completion, commit, and stop.**

After the checks pass, mark roadmap Task 1 complete and Task 2 awaiting separate approval, then rerun the strict build and `git diff --check`.

Stage only the listed files and create one commit:

Subject: `docs: record approved Proxmox architecture`

Trailer: `Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>`

Report the documentation-only scope and next task. Do not start discovery, create accounts, apply GitHub settings, deploy resources, or open/merge a PR unless separately requested.

## Execution handoff

Native execution approved on 2026-12-01. This is one coherent documentation task
with no executable infrastructure changes.

Validation: `python -m mkdocs build --strict` and `git diff --check` passed.
The architecture diagram rendered in the browser with no Mermaid errors; new
documentation pages returned HTTP 200. Historical document bodies and rehearsal
command blocks remained unchanged. Only the 13 listed files changed.
The fresh read-only review found no Critical, Important, or Minor issues.
