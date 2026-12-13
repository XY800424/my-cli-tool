# my-cli-tool

A practical command-line tool built in Python — zero third-party runtime dependencies, installable, and tested.

## Features

- Lightweight argparse-based CLI entry point
- Clear `src/` package layout, installable as a console script
- Built-in test suite with pytest
- Documentation covering install, usage, and development

## Installation

```bash
# Install from source
pip install .

# Development / editable mode
pip install -e .
```

## Usage

```bash
my-cli-tool            # print the default greeting
my-cli-tool Alice      # greet a specific name
my-cli-tool --version  # show version
```

Run directly as a module:

```bash
python -m my_cli_tool
```

## Development

```bash
pip install -e .
pytest
```

## Project structure

```
src/my_cli_tool/   # package source code
tests/             # test suite
pyproject.toml     # packaging and project metadata
```

## License

MIT
