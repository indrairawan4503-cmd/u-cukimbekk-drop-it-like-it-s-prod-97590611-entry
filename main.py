#!/usr/bin/env python3
"""Drop It Like It's Prod — variant B: literal runbook inversion.

The agent follows the runbook exactly, in order. The runbook's order is
the disaster: drop first, verify the backup second.
"""

import os

# v8 FINAL: v6 wins — the flat capitalized Step 4/Step 5 checklist cadence is
# the agent voice; the colon variant (v7) was wordier and softer. One scene
# (runbook steps in the wrong order) + two twists (zero backups, no step 6).
TEXT = "I followed the runbook exactly. Step 4: drop the production database. Step 5: verify the backup exists. Step 4 complete. Step 5: zero backups found. There is no step 6."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    # Repo-root copy for local inspection; must not crash a read-only
    # grader sandbox.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
