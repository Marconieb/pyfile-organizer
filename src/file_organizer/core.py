from pathlib import Path
import shutil

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".bz2", ".7z", ".rar"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".rs", ".go"},
}

def category_for(path: Path) -> str:
    for category, extensions in CATEGORIES.items():
        if path.suffix.lower() in extensions:
            return category
    return "Other"

def plan_moves(directory: Path):
    directory = directory.expanduser().resolve()
    if not directory.is_dir():
        raise NotADirectoryError(directory)
    plan = []
    for item in sorted(directory.iterdir()):
        if item.is_file():
            destination = directory / category_for(item) / item.name
            if destination.exists():
                destination = destination.with_name(f"{destination.stem}_1{destination.suffix}")
            plan.append((item, destination))
    return plan

def organize(directory: Path, dry_run: bool = True):
    plan = plan_moves(directory)
    if not dry_run:
        for source, destination in plan:
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                raise FileExistsError(destination)
            shutil.move(str(source), str(destination))
    return plan
