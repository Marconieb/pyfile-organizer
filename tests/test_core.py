from pathlib import Path
from file_organizer.core import category_for, organize

def test_category_for():
    assert category_for(Path("photo.JPG")) == "Images"
    assert category_for(Path("unknown.xyz")) == "Other"

def test_preview_does_not_move(tmp_path):
    source = tmp_path / "report.pdf"
    source.write_text("demo")
    organize(tmp_path)
    assert source.exists()

def test_apply_moves(tmp_path):
    source = tmp_path / "song.mp3"
    source.write_text("demo")
    organize(tmp_path, dry_run=False)
    assert (tmp_path / "Audio" / "song.mp3").exists()
