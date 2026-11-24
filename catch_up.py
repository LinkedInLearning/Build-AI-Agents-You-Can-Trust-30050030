"""
Put the course agent where a video starts (or ends) in the my-agent folder.

    python catch_up.py 03_04          the agent as it is at the start of video 03_04
    python catch_up.py 03_04 --end    the agent as it is at the end of video 03_04
    python catch_up.py --list         the videos you can choose

Then open the my-agent folder in the Claude desktop app's Code tab.

If my-agent already holds your work, it's moved to a my-agent-backup folder
first, so nothing you made is ever deleted.
"""
import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKPOINTS = HERE / "checkpoints"


def videos():
    """Every video that has exercise files, from the checkpoint folder names (01_02b -> 01_02)."""
    return sorted({p.name[:-1] for p in CHECKPOINTS.iterdir() if p.is_dir() and p.name[-1] in "be"})


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("video", nargs="?", help="the video number, such as 03_04")
    parser.add_argument("--end", action="store_true", help="use the end of the video instead of the start")
    parser.add_argument("--to", type=Path, default=HERE / "my-agent", help="where to put the agent (default: my-agent)")
    parser.add_argument("--list", action="store_true", help="list the videos you can choose")
    args = parser.parse_args()

    if not CHECKPOINTS.is_dir():
        sys.exit("The checkpoints folder is missing. Run this from the folder you downloaded the course files into.")
    if args.list or not args.video:
        print("Videos with exercise files: " + ", ".join(videos()))
        print("Example: python catch_up.py 03_04")
        return

    video = args.video.strip().rstrip("be")  # 03_04, 03_04b and 03_04e all mean video 03_04
    if video not in videos():
        sys.exit(f"There's no video {args.video}. Videos with exercise files: {', '.join(videos())}")
    stage = video + ("e" if args.end else "b")
    source = CHECKPOINTS / stage
    target = args.to.resolve()

    # Keep the learner's own work: move it aside instead of overwriting it.
    if target.exists() and any(target.iterdir()):
        backup = target.with_name(f"{target.name}-backup-{datetime.now():%Y%m%d-%H%M%S}")
        try:
            target.rename(backup)
        except OSError:
            # On Windows a folder can't be moved while a program has a file in it open.
            sys.exit(f"Couldn't move {target.name} aside. Close any file or terminal that's using it, then run this again.")
        print(f"Your earlier work is in {backup.name}")
    elif target.exists():
        target.rmdir()  # an empty folder holds nothing to keep

    shutil.copytree(source, target)
    # Git doesn't keep empty folders, so the ones the course shows empty are made here:
    # replies/ is in every video, and logs/ is there from 03_05 on (when the log hook arrives).
    (target / "replies").mkdir(exist_ok=True)
    if (target / ".claude" / "hooks" / "log_result.py").exists():
        (target / "logs").mkdir(exist_ok=True)

    when = "end" if args.end else "start"
    print(f"{target.name} now holds the agent as it is at the {when} of video {video}.")
    print("Open that folder in the Claude desktop app's Code tab, and set the permission mode to Manual.")


if __name__ == "__main__":
    main()
