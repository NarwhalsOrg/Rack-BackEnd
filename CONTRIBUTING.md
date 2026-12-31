# Contributing to Rack-BackEnd

Thank you for contributing to `NarwhalsOrg/Rack-BackEnd`! This guide covers our workflow, branch naming, testing, and pull request expectations.

## 1. Picking an Issue
1. Browse the **Issues** tab and look for open tasks (especially those labeled `good first issue` or `needs-assignee`).
2. Comment on the issue or assign yourself before starting work to avoid duplicate effort.
3. Read the issue **Scope** and **Workflow & Branching** sections carefully—they specify the exact branch name and PR target.

## 2. Branching & Workflow
All feature, fix, and documentation branches should be created from `staging` and opened as PRs targeting **`staging`**.

- **Do not open PRs directly to `main`.** Only the manual release workflow may merge `staging` into `main`.

### Branch Naming Conventions
Use a descriptive prefix matching the type of change:
- `feat/<short-description>` — New features or endpoints
- `fix/<short-description>` — Bug fixes
- `docs/<short-description>` — Documentation updates (e.g., `docs/contributing-guide`)
- `test/<short-description>` — Test additions or fixes
- `chore/<short-description>` — Maintenance, config, or tooling changes

### Step-by-Step Workflow
1. **Sync with `staging`:**
   ```bash
   git fetch origin
   git checkout staging
   git pull origin staging