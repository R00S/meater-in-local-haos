# Debugger ritual

Framework version: v0.1.0.155 from R00S/buffy-partnership.

Home: `meater-in-local-haos`.

The KCE debug flow for a bug whose cause stays unclear after the source files are read, or whose fix failed. Set by Roos on 2026-12-29.

## Roles used

- Debugger: general role file `framework/roles/debugger.md` in the partnership copy. Reproduces the bug, tests causes at different depths, reports the cause to the Top agent or Buffy, and edits no source file (Roos decision, 2026-12-29).

Roles with no local addition in this copy: debugger.

## Purpose

Find and record the cause of a bug when the cause stays unclear after the source files are read, or a fix failed. Return a cause report to the bug-fix flow (`framework/rituals/bugfix/ritual.md`).

## Interface diagram

```mermaid
flowchart LR
  T["Top agent or Buffy"]
  D["Debugger"]
  G["repo"]
  T --- IN(("bug report, source files, branch timeline file<br/>Issue number and version; reproduction, steps, expected vs actual; files read and attempts so far")) -.- S1(["bug report, source files, branch timeline file"]) --- D
  D --- OUT(("cause report, stint timeline file, branch timeline entry<br/>Bug reproduced; causes tested at different depths; ruled out stated; source file and faulty line named; every discovery and failed attempt in the stint timeline")) -.- S2(["cause report, stint timeline file, branch timeline entry"]) --- G
```

The ball and socket side is strict; inside each role the work follows the pull.

## Interfaces

| Edge | Rule inputs | Artifact in | Artifact out | Contract |
|---|---|---|---|---|
| Top agent or Buffy to Debugger | general role file, ritual file, bug report | bug report, source files, branch timeline file | cause report | Bug reproduced; causes tested at different depths; ruled out stated; source file and faulty line named |
| Debugger to repo | role file, ritual file, branch timeline file | cause report | cause report, stint timeline file, branch timeline entry | Every discovery and failed attempt in the stint timeline; result copied to the branch timeline at stint end; debugger edits no source file |

## Artifacts

- Bug report with issue number and version, reproduction, steps, expected vs actual, files read and attempts so far (`framework/rituals/bugfix/ritual.md`; `docs/USER_GUIDE.md:1999-2000`; `.github/workflows/README.md:457-466`).
- Cause report to the Top agent or Buffy, with the source file, faulty line and reproduction (`framework/roles/debugger.md`; Roos decision, 2026-12-29).
- Stint timeline file `stint-timeline-<feature>.md` with one line per discovery and failed attempt, and a branch timeline entry at stint end (`framework/FRAMEWORK.md` > Timeline; Roos decision, 2026-12-29).

## Order

### 1. Read the timelines

- Read the branch timeline first. Create it if it does not exist, and update it after each discovery, failed attempt or implemented fix (`.github/copilot-instructions.md:39-54`).
- Read the stint timeline before you start, and add one line for each discovery and failed attempt during the stint (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` > Timeline).
- Every stint ends with a branch timeline entry (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` > Timeline).

### 2. Reproduce and list causes

- Reproduce the bug and write the exact step and what happens (`framework/roles/debugger.md` > Method).
- List possible causes at different depths, not only the first idea. Say which is most likely and why (`framework/roles/debugger.md` > Method).
- Read the actual source files first. Do not guess or invent method or property names (`.github/copilot-instructions.md:279-295`).
- Record the root cause from the actual source code, and name the files read in the branch timeline (`docs/fix-issue-85-0.7.0.x.md:7-10`; `docs/fix-meater-cook-error-0.8.2.x.md:10-14`).

### 3. Test causes and report the cause

- Test or check each likely cause and report the evidence. State plainly what was ruled out and what could not be checked (`framework/roles/debugger.md` > Method).
- Do not patch code to hide a cause (`.github/copilot-instructions.md:236-275`; `framework/roles/debugger.md` > Method).
- The branch timeline names the source file, the faulty line and the reproduction. The cause is considered found when that source explains the reported symptom (`framework/rituals/bugfix/ritual.md`; Roos decision, 2026-12-29).
- Report the cause to the Top agent or Buffy. The Debugger edits no source file. The fix, if needed, goes back to the bug-fix flow (`framework/rituals/bugfix/ritual.md`; Roos decision, 2026-12-29).

### 4. Close the stint

- Add the final result to the stint timeline and add one branch timeline entry for the stint (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` > Timeline).
- If the cause is not found, say so plainly and stop. Name what was ruled out and what could not be checked (`.github/copilot-instructions.md:236-275`; `framework/roles/debugger.md` > Method).

## Flow

Top agent or Buffy -> bug report and source files -> Debugger -> cause report and timelines -> repo. If the cause is found, the bug fix goes back to the bug-fix ritual.

## Gates

- The branch timeline is read before any work and updated after each discovery and failed attempt (`.github/copilot-instructions.md:39-54`).
- The stint timeline has one line per discovery and failed attempt, and the stint ends with a branch timeline entry (Roos decision, 2026-12-29; `framework/FRAMEWORK.md` > Timeline).
- The bug is reproduced and the causes are tested, not guessed (`framework/roles/debugger.md` > What good work looks like).
- The branch timeline names the source file, the faulty line and the reproduction (`framework/rituals/bugfix/ritual.md`; Roos decision, 2026-12-29).
- The Debugger edits no source file (Roos decision, 2026-12-29).

## Folder layout

```text
framework/rituals/debugger/
  ritual.md
```

Roles with no local addition in this copy: debugger. General role files live in `R00S/buffy-partnership` under `framework/roles/`.
