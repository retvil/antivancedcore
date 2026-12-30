---
name: find-github-oss
description: Search, verify, and compare open-source GitHub repositories, libraries, MCP servers, and CLI tools for a specific engineering task without blindly trusting star counts. Use when the user asks to find, vet, or compare an OSS GitHub repo / library / CLI / MCP server, or asks which OSS tool fits a task. Also triggers on "is this repo safe for production?", "compare 3 OSS options for X", "best OSS for <domain>", "is there a good open-source one for <task>?", "switch from X to something we can self-host", "architectural references from real OSS projects before building", and "best self-hosted alternative to a SaaS tool". Do NOT trigger on generic "best <package> for X" where the user has no open-source intent.
---

# Find GitHub OSS

Use this skill to discover, vet, and compare open-source solutions on GitHub before adding dependencies or writing custom infrastructure.

## TL;DR
1. Check project manifests → 2. Search: awesome-list + GitHub → 3. Filter: bus factor, telemetry, postinstall → 4. Compare ≤3 (MVP/Fallback/Defer) → 5. HARD STOP

## When to Use This Skill

Use this skill when the user:
- Asks to find a library, framework, CLI tool, or MCP server on GitHub for a task
- Wants to compare open-source alternatives ("what is the best OSS for X?")
- Needs architectural references from real open-source projects before building an MVP
- Asks whether a GitHub repository is maintained, safe, or suitable for production
- Asks "which OSS tool fits <task>" or "is this repo safe for prod?"

Do **not** use this skill when the target is an **agent skill** (not an OSS library/CLI/MCP server) — that is out of scope; defer to `npx skills find` or `find-skills` instead.

## Workflow

### 1. Define Constraints & Check Project Context
Before searching:
- Check the current project's manifests (`pyproject.toml`, `package.json`, `Cargo.toml`) so you do not recommend a library that conflicts with existing versions or duplicates what is already installed.
- Identify language/stack, target OS (Linux / Windows / macOS), acceptable licenses (`MIT`, `Apache-2.0`, `BSD` vs `GPL`/`AGPL`), execution model (local-only vs cloud), and hardware limits (VRAM, CPU, no Docker).

#### 1.1 Edge Case: User Named a Specific Repo
If the user already named a specific GitHub repo, skip Step 2 (search) and go directly to Steps 3–5 (vetting-only).

### 2. Targeted Search
- Check relevant curated catalogs first if applicable:
  - Awesome meta-index: https://github.com/sindresorhus/awesome
  - MCP servers: https://github.com/punkpeye/awesome-mcp-servers
  - Public APIs: https://github.com/public-apis/public-apis
  - Architecture / build-from-scratch: https://github.com/codecrafters-io/build-your-own-x
  - Python: https://github.com/vinta/awesome-python
  - Node.js / TS: https://github.com/sindresorhus/awesome-nodejs
  - Go: https://github.com/avelino/awesome-go
  - CLI tools: https://github.com/agarrharr/awesome-cli-apps
  - Self-hosted / Docker: https://github.com/awesome-selfhosted/awesome-selfhosted
  - Security: https://github.com/sbilly/awesome-security
- If the task is in a niche domain not covered above, run 1 targeted awesome-list search before searching individual repos. `awesome-<domain>` is a **GitHub repo-name pattern**, not a CLI command: search for a repo named `awesome-<domain>` (e.g. `awesome-mcp-server` → https://github.com/search?q=awesome-mcp-server&type=repositories), or use the qualifier `topic:awesome <domain>`.
- Run focused GitHub searches by keywords and qualifiers:
  - Libraries/CLI: `<task> language:<lang>`
  - MCP servers: `<tool> topic:mcp-server`
  - References: `<architecture/domain> stars:>200`

#### 2.1 Decision Framework

| User Task | Approach | Search Channel | GitHub Qualifiers |
|---|---|---|---|
| "Best linter/formatter for TS?" | Search + compare 3 | awesome-nodejs + GitHub | `language:typescript stars:>500` |
| "Is this specific repo safe?" | Vetting-only (Steps 3–5, skip search) | User-provided URL | N/A |
| "Architectural reference?" | `stars:>200` + read code (not just README) | build-your-own-x + GitHub | `stars:>200` |
| "MCP server needed?" | `topic:mcp-server` + awesome-mcp-servers | punkpeye/awesome-mcp-servers | `topic:mcp-server` |
| "Self-hosted solution?" | awesome-selfhosted + Docker | awesome-selfhosted/awesome-selfhosted | N/A |

**Note**: `stars:>500` and `topic:mcp-server` are GitHub qualifiers, not awesome-list filters.

### 3. Strict Filtering (Why: Star Counts Lie)
A high star count does not guarantee maintenance, license compatibility, or safety. Inspect the actual signals:
- **Skip** archived repositories, unmaintained projects, and empty wrappers (a repo with 10K stars but no commits in 6 months is not a dependency candidate).
- **Check activity & bus factor:** recent meaningful commits/releases, open critical issues, presence of tests/CI, and whether maintenance depends on a single inactive author. Use a **90-day window**: <30 days = active, 30–90 days = suspect (verify release cadence), **6+ months = Defer** (mark, do not reject outright — some projects ship via tags/packages instead of frequent commits).
- **Inspect manifests and code:** read `pyproject.toml`, `package.json`, `Cargo.toml`, `Dockerfile`, and `LICENSE` — not just `README.md` (READMEs market, manifests commit).
- **Check hidden traps & lock-in:** OS-incompatible extras, mandatory cloud telemetry, heavy transitive dependencies, suspicious `postinstall`/build scripts, and how hard it is to replace later (a lock-in that costs a week to migrate is a different risk class than one that costs an hour).

#### 3.1 Edge Case: Privacy-Sensitive (Healthcare, Finance)
Reject cloud-only, mandatory telemetry, or mandatory auth. Choose local-only solutions.

#### 3.2 Edge Case: Heavy Dependencies (torch, tensorflow)
Heavy deps have real VRAM/CPU costs; ask the user about their hardware before assuming, since "works on my machine" ≠ "works on the target host". If the candidate won't fit, propose a lighter alternative.

### 4. Compare Up to 3 Candidates (Standardized Format)
Present a concise table plus brief notes. If the user wants a **broader view** (>3 candidates), you may add 1–2 extra rows marked as "Also worth considering" (do NOT force Defer on them — note them as options).

| # | Candidate | License | Stack | Activity / CI | Risks / Privacy | Verdict |
|---|---|---|---|---|---|---|
| 1 | [owner/repo](https://github.com/owner/repo) | MIT | Python 3.11+ | [last commit, CI status] | [telemetry, local-only, etc.] | **MVP pick** |
| 2 | [owner/repo](https://github.com/owner/repo) | Apache-2.0 | Node 18+ | [last commit, CI status] | [telemetry, local-only, etc.] | Fallback |
| 3 | [owner/repo](https://github.com/owner/repo) | GPL | Go 1.21 | [last commit, CI status] | [license conflict, inactive] | **Defer** |
| — | [owner/repo](https://github.com/owner/repo) | [license] | [stack] | [activity] | [risks] | Also worth considering |

**Recommendation** (1–2 sentences):
"Install #1 if [condition], else #2 if [condition]"

#### 4.1 Single-Repo Verdict (when the user named exactly one repo)
Use this lighter template instead of the 3-candidate table:

| Signal | Finding |
|---|---|
| **License** | [SPDX + 1-line note on OSI/GPL compatibility] |
| **Activity** | [last commit date, release cadence, open issues] |
| **Bus factor** | [n distinct contributors in last 90d; single-author risk?] |
| **CI / tests** | [workflows present? test coverage? passing?] |
| **Key risks** | [telemetry, postinstall, lock-in, data format, heavy deps] |
| **Production-safe?** | **Yes / No / Defer** + 1-line reason |

## 5. HARD STOP
Before installing or running any candidate, the agent cannot reliably tell a safe `--version` probe apart from a destructive `pip install` — so it stops and lets the user approve each named command. This is a **safety gate, not a style choice**: an auto-approve client will execute the FORBIDDEN list regardless, so the real enforcement boundary is the client's tool-permission layer (ask/deny), not this skill.

**FORBIDDEN (without explicit user approval for the specific command in this turn):**
- Package install / fetch: `pip install`, `npm install`, `cargo add`, `npx skills add`, `bun add`, `yarn add`, `pnpm add`, `go mod download`
- Running candidate code: `docker run`, `npx <tool> --version`, `git clone` (for running tests), `cargo build`, `go test`
- Install probes: `--dry-run`, download-only, fetch-and-execute
- Project mutations: editing files, running migrations

**ALLOWED (static inspection only — reading is never "executing"):**
- Read code, manifests, `LICENSE`, `.github/workflows`
- Search awesome-lists / GitHub (read-only)
- Compare ≤3 candidates + runner-ups
- Ask user "Install?"

**Confirmation protocol**: "Explicit confirmation" = the user writes a specific approval word (YES / PROCEED / INSTALL) **naming the exact command**. "Go ahead" does not cover commands that were not named.

**Auto-approve caveat**: If your agent client runs in auto-approve mode, this HARD STOP is **advisory only** — the agent will not pause for confirmation. You are responsible for manually verifying that no forbidden command was executed.

## When Nothing Fits
If no maintained, license-compatible OSS meets the constraints:
1. State plainly why candidates were rejected.
2. Propose either a minimal custom implementation or a vetted non-OSS/API alternative.
3. Ask the user how to proceed.
