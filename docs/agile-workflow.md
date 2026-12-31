# Agile Working Agreement & Sprint Demo Checklist

A lightweight working agreement for **@VibhuSahu**, **@NeuroCPP**, and **@Anshita6** to keep iterations, pull requests, and sprint demos aligned for `NarwhalsOrg/Rack-BackEnd`.

## 1. Workflow & Branching
All backlog items follow the same flow into `staging`:

1. **Pick an issue** from the backlog, assign yourself, and check for any blockers.
2. **Branch from `upstream/staging`** using the appropriate prefix:
   - `feature/*` — New endpoints, pipelines, or functionality
   - `test/*` — Unit and integration test suites
   - `docs/*` — Documentation, guides, and planning docs
   - `fix/*` — Bug fixes
3. **Open a Pull Request targeting `staging`.**
   - **Do not open PRs directly to `main`.** Only the manual release workflow may merge `staging` into `main`.
4. **Link the issue** in the PR description using `Closes #<issue-number>`.

## 2. Definition of Done (DoD)
A task is considered **Done** when:
- [ ] All unit and integration tests pass locally (`py -m pytest -v`).
- [ ] Linting checks and code review are complete with at least one approval.
- [ ] Relevant documentation (`README.md`, `CONTRIBUTING.md`, or `docs/`) is updated.
- [ ] PR targets `staging` and is merged cleanly without conflicts or leftover temp files.

## 3. Sprint Demo Script
Keep sprint demos focused and reproducible. Walk through:
1. **Health Check:** Hit the health endpoint and confirm a `200 OK` status.
2. **Listing Endpoint:** Call the listing endpoint and show the sample response payload.
3. **Sample Image Request:** Send a valid image request and confirm the parsed API response format.
4. **Error Handling:** Send a missing or invalid image input and confirm a clean error response (`400` / `422`, no `500` crash).
5. **Staging Readiness:** Confirm all M1 PRs are merged into `staging`, CI/tests pass, and no temporary artifacts are committed.

## 4. M1 Milestone Tracking & Blockers
Milestone: **M1: Core API, Docker & Staging Readiness**

| Issue | Description | Owner | Status / Notes |
| --- | --- | --- | --- |
| **#14** | Add contribution documentation (`CONTRIBUTING.md`) | @Anshita6 | Ready / PR targeting `staging` |
| **#15** | Parent: Basic application, endpoints, tests, and listing | Team | Tracking #16, #17, #18 |
| **#16** | Create the basic API endpoint (`feature/basic-endpoint`) | @VibhuSahu | In progress |
| **#17** | Add an image-input LangChain pipeline (`feature/image-langchain-pipeline`) | @NeuroCPP | In progress |
| **#18** | Test the API endpoint (`test/api-endpoint`) | @Anshita6 | **Blocked by #17** |
| **#20** | Document Agile workflow, sprint demo checklist, and M1 scope | Team | In progress |

### Active Blockers
- **#18** is blocked until **#17** merges into `staging` so endpoint routes, inputs, and response schemas are finalized.
- Track any unassigned M1 issues, auth/API key setup, or environment configuration fixes here as they come up.