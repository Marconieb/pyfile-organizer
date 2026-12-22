import argparse
from pathlib import Path
from .core import organize

def main():
    parser = argparse.ArgumentParser(description="Organize files into folders by file type.")
    parser.add_argument("directory", type=Path)
    parser.add_argument("--apply", action="store_true", help="Move files; default is preview only")
    args = parser.parse_args()
    try:
        plan = organize(args.directory, dry_run=not args.apply)
    except OSError as exc:
        parser.error(str(exc))
    for source, destination in plan:
        print(f"{source.name} -> {destination.parent.name}/{destination.name}")
    print(f"{'Moved' if args.apply else 'Previewed'} {len(plan)} file(s).")
    if not args.apply:
        print("No changes made. Use --apply to move files.")
if __name__ == "__main__":
    main()
