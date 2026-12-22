# pyfile-organizer

A dependency-free CLI that sorts files into folders based on their extensions.

## Features
- Preview-first: files are not moved unless `--apply` is passed.
- Categories for images, documents, audio, video, archives, code, and other files.
- Python API and pytest tests.

## Install
```bash
git clone https://github.com/Marconieb/pyfile-organizer.git
cd pyfile-organizer
python -m pip install -e .
```

## Usage
```bash
pyfile-organizer ~/Downloads
pyfile-organizer ~/Downloads --apply
```
Review the preview before applying. The tool classifies by extension and does not recurse into subdirectories.

## Development
```bash
python -m pip install -e ".[test]"
python -m pytest
```

## Roadmap
Configurable rules, recursive mode, collision policies, and undo manifests.

## License
MIT. See [LICENSE](LICENSE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and bug-report guidance.
