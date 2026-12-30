# Debugger ritual

Framework version: v0.1.11 from R00S/buffy-partnership.

Home: `meater-in-local-haos`.

The KCE debug flow for a bug whose cause stays unclear after the source files are read, or whose fix failed. Set by Roos on 2026-12-29.

## Roles used

- Debugger: general role file `framework/roles/debugger.md` in the partnership copy. Reproduces the bug, tests causes at different depths, reports the cause to the Orchestrator (Buffy), and edits no source file (Roos decision, 2026-12-29).

Roles with no local addition in this copy: debugger.

## Purpose

Find and record the cause of a bug when the cause stays unclear after the source files are read, or a fix failed. Return a cause report to the bug-fix flow (`framework/rituals/bugfix/ritual.md`).

## Interface diagram

```mermaid
flowchart LR
  T["Orchestrator (Buffy)"]
  D["Debugger"]
  G["repo"]
  T --- IN(("bug report, source files, branch timeline file<br/>Issue number and version; reproduction, steps, expected vs actual; files read and attempts so far")) -.- S1(["bug report, source files, branch timeline file"]) --- D
  D --- OUT(("cause report, stint timeline file, branch timeline entry<br/>Bug reproduced; causes tested at different depths; ruled out stated; source file and faulty line named; every discovery and failed attempt in the stint timeline")) -.- S2(["cause report, stint timeline file, branch timeline entry"]) --- G
```

The ball and socket side is strict; inside each role the work follows the pull.

## Interfaces

| Edge | Rule inputs | Artifact in | Artifact out | Contract |
|---|---|---|---|---|
| Orchestrator (Buffy) to Debugger | general role file, ritual file, bug report | bug report, source files, branch timeline file | cause report | Bug reproduced; causes tested at different depths; ruled out stated; source file and faulty line named |
| Debugger to repo | role file, ritual file, branch timeline file | cause report | cause report, stint timeline file, branch timeline entry | Every discovery and failed attempt in the stint timeline; result copied to the branch timeline at stint end; debugger edits no source file |

## Order

### 1. Start and timeline

- Read the branch timeline first. Create it if it does not exist (`.github/copilot-instructions.md:39-54`).
- Read the stint timeline before you start. Add one line for each discovery and failed attempt during the stint (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` in `R00S/buffy-partnership` at v0.1.11 > Timeline).
- Every stint ends with a branch timeline entry (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` in `R00S/buffy-partnership` at v0.1.11 > Timeline).

### 2. Reproduce and stop when the cause is unclear

- Reproduce the bug and write the exact step and what happens (`framework/roles/debugger.md` > Method).
- Read the source files and test likely causes at different depths, not only the first idea. Record each discovery and failed attempt in the stint timeline (`framework/roles/debugger.md` > Method; `.github/copilot-instructions.md:279-295`).
- If the cause stays unclear, say so plainly and stop. Name what was ruled out and what could not be checked (`framework/roles/debugger.md` > Method; `.github/copilot-instructions.md:236-275`).

### 3. Hand off

- Hand the bug to a fresh agent with the cause report and the timelines (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` in `R00S/buffy-partnership` at v0.1.11 > Timeline).
- The Debugger edits no source file. If the cause is found, the fix goes back to the bug-fix flow (`framework/rituals/bugfix/ritual.md`; Roos decision, 2026-12-29).
- The branch timeline names the source file, the faulty line and the reproduction when the cause is found (`framework/rituals/bugfix/ritual.md`; Roos decision, 2026-12-29).

## Gates

- The branch timeline is read before any work, and each discovery and failed attempt is in the stint timeline (`.github/copilot-instructions.md:39-54`; Roos decision, 2026-12-29; `framework/FRAMEWORK.md` in `R00S/buffy-partnership` at v0.1.11 > Timeline).
- The stint ends with a branch timeline entry (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` in `R00S/buffy-partnership` at v0.1.11 > Timeline).
- An unclear cause stops plainly with what was ruled out and what could not be checked (`framework/roles/debugger.md` > Method).
- The bug is handed to a fresh agent, and the Debugger edits no source file (Roos decision, 2026-12-29).

## Resources

- The repo.
- The branch timeline file, `docs/<branch-name>-<A.B.C.x>.md`.
- The bug report, source files and the stint timeline.
- The ritual files for this flow and the bug-fix flow.
- The full shared resource list is in `framework/roles/orchestrator.md`.

## Folder layout

```text
framework/rituals/debugger/
  ritual.md
```

Roles with no local addition in this copy: debugger. General role files live in `R00S/buffy-partnership` under `framework/roles/`.
