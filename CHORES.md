# CHORES.md

**Purpose:** This file contains important but mechanical maintenance tasks that keep the repository healthy and ready for releases and future work.

**When to run:** When I say "do CHORES.md", please carry out the tasks below.

---

### Tasks:

* Bump version according to the version bumping scheme — **the fourth digit is the agent's, the third is the owner's**:
  increment the fourth digit (`0.10.x.N` → `0.10.x.N+1`) for every change you make, and never touch the
  third digit or reset the fourth to 0 unless the owner has explicitly approved opening a new line.  
* Update the branch history file with any missing information about what has been done in this branch  
* Update the user guide with changes made in this branch, and update any GUI help button anchors in `panel-class-template.js` that link to sections whose headings have changed (anchors are in `_openHelp(...)` calls)

---

**Note to Agent:**  
These are routine but necessary tasks. Please do them carefully and completely. Once finished, feel free to return to the previous work with the same focus and quality you had before.
