ass_lint
========

A Python tool to check ASS subtitles for common mistakes and errors.

## Installation

```
pip install --user ass-lint
```

## To do:

- Split some of the big classes into separate files
- Add human readable and numeric codes to each check
- Allow disabling each checks via command line and via inline comments
- Allow setting the language via command line
- Allow setting the fonts directory via command line
- Provide documentation for some more exotic checks such as the fonts check

## Contributing

```sh
# Clone the repository:
git clone https://github.com/bubblesub/ass_lint.git
cd ass_lint

# Install to a local venv:
uv sync

# Install pre-commit hooks:
uvx prek install

# Run the tests and the linters:
uv run pytest
uvx prek run --all-files
```

This project uses [uv](https://docs.astral.sh/uv/) for packaging, install
instructions at [uv#installation](https://docs.astral.sh/uv/getting-started/installation/).
Linting is done by [ruff](https://docs.astral.sh/ruff/) and
[ty](https://docs.astral.sh/ty/), run through [prek](https://prek.j178.dev/).
