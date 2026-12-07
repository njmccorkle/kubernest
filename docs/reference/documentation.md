# Documentation conventions

## Locations

| Location | Content |
| --- | --- |
| Root `README.md` | Project introduction, quick start, and links into the documentation |
| `docs/index.md` | Documentation landing page and current project status |
| `docs/getting-started/` | Prerequisites and first-time setup |
| `docs/architecture/` | Current architecture; label proposed architecture as planned |
| `docs/runbooks/` | Operational procedures for existing tooling and infrastructure |
| `docs/reference/` | Configuration options, inventories, ports, and repository conventions |
| `docs/decisions/` | Numbered architecture decision records for consequential choices |

Create a page when it has useful content, not to fill a directory.
Use numbered decision filenames such as `0001-use-mkdocs.md`.
Record the decision's status, context, choice, and consequences.

Keep workflow-generated specs, implementation plans, and execution checklists
in session artifact storage outside the repository. Commit a standalone spec
only when the user explicitly requests it as a maintained project deliverable.
Keep the active roadmap and durable decisions in the repository.

## Editing

Update affected documentation in the same PR as the behavior or configuration.
Describe implemented behavior as current and label proposed work as planned.
Link to authoritative documentation instead of copying it into several pages.

Add site pages to the navigation in `mkdocs.yml`. Use relative Markdown links
between documentation pages so links work both on GitHub and in MkDocs.
Keep linked page names and heading anchors consistent.

Runbooks should state prerequisites, target environment, commands, expected
results, and rollback or recovery steps when applicable. Do not invent deployment
commands for infrastructure that has not been implemented.

## File formatting

Use UTF-8, LF line endings, two-space indentation, and a final newline.
Trim trailing whitespace in all files, including Markdown. Use blank lines for
paragraphs or an explicit `<br>` when a hard line break is needed.

The root `.editorconfig` defines these editor defaults, with four-space
indentation for Python, tabs for Makefiles, and CRLF for Windows batch scripts.
The root `.gitattributes` normalizes text files to LF, except `.bat` and `.cmd`
files, which use CRLF. Git detects binary files and leaves them untouched.

## Dependency updates

Dependabot checks GitHub Actions and the Python documentation and CI dependencies
in `requirements-docs.txt` and `requirements-ci.txt` weekly.
It groups minor and patch updates separately for
each ecosystem; major updates receive individual PRs.
Update PR titles use Conventional Commit prefixes: `ci(deps)` for Actions and
`build(deps)` for Python tooling.

The Mermaid JavaScript version in `mkdocs.yml` is a separate CDN pin.
Dependabot does not update that pin; review and update it manually, with a browser
preview of the diagrams.

## Mermaid diagrams

Write diagrams in fenced blocks labelled `mermaid`. For example:

````text
```mermaid
flowchart LR
    Change[Edit documentation] --> Build[Strict build]
    Build --> Preview[Browser preview]
```
````

See the rendered diagram on the [architecture page](../architecture/index.md).
GitHub renders Mermaid blocks too.

Keep diagram source in Markdown rather than committing generated diagram images.
Preview changed diagrams in a browser: a strict MkDocs build does not validate
Mermaid syntax. The site uses the `mermaid2` plugin with a version-pinned renderer
loaded from a public CDN; offline diagram rendering is not configured.

See the [Mermaid syntax documentation](https://mermaid.js.org/intro/syntax-reference.html)
for supported diagram types.
