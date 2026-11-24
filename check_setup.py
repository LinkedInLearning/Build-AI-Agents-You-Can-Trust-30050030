"""
Check that this computer is ready for the course.

    python check_setup.py

It checks Python, the python command the course files use, Claude Code's
command-line tool, and the course files themselves. It also warns about
instruction files that would load into the course agent. It changes nothing.
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
problems = []


def check(ok, good, bad):
    print(("  ok    " if ok else "  FIX   ") + (good if ok else bad))
    if not ok:
        problems.append(bad)


print("Checking your setup for Build AI Agents You Can Trust\n")

check(sys.version_info >= (3, 9),
      f"Python {sys.version.split()[0]}",
      f"Python {sys.version.split()[0]} is too old. Install Python 3.9 or later from python.org.")

# The hooks and tools are started with the command "python", which a Mac often lacks (it has python3).
check(shutil.which("python") is not None,
      "The python command works",
      "The python command isn't found. On a Mac, see the README's one-line fix for python3.")

claude = shutil.which("claude")
version = ""
if claude:
    try:
        version = subprocess.run([claude, "--version"], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        version = ""
check(bool(version),
      f"Claude Code's command-line tool: {version}",
      "Claude Code's command-line tool isn't found. Install it (see What you need in the README), "
      "then open a new terminal and run this again.")

checkpoints = HERE / "checkpoints"
count = len([p for p in checkpoints.iterdir() if p.is_dir()]) if checkpoints.is_dir() else 0
check(count > 0,
      f"Course files: {count} checkpoint folders",
      "The checkpoints folder is missing or empty. Download the whole repository again.")

# Claude Code reads every CLAUDE.md in the folders above the one it opens, so a stray
# file there would quietly change what the course agent does.
above = [p / "CLAUDE.md" for p in HERE.parents if (p / "CLAUDE.md").is_file()]
check(not above,
      "No CLAUDE.md in the folders above the course files",
      "These instruction files would load into the course agent: " + ", ".join(str(p) for p in above)
      + ". Move the course files to a folder outside them, such as C:\\Course or ~/Course.")

personal = Path.home() / ".claude" / "CLAUDE.md"
if personal.is_file():
    print(f"  note  You have a personal instruction file ({personal}). It loads into every agent run."
          " For results that match the course, switch it off or use a separate Claude Code profile.")

print()
if problems:
    print(f"{len(problems)} thing(s) to fix before you start.")
    sys.exit(1)
print("Ready. Next: python catch_up.py 01_02")
