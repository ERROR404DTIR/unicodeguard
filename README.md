# unicodeguard

Invisible Unicode scanner. Find invisible Unicode format characters, bidirectional controls and suspicious zero-width characters in text files.

## What it does

Find invisible Unicode format characters, bidirectional controls and suspicious zero-width characters in text files. The tool is deliberately read-only: it reports what it finds and leaves input files or system configuration untouched.

## Features

- Focused command-line interface with explicit error messages.
- Input validation and machine-readable JSON output.
- Python standard library only; no package installation required.
- Built-in regression checks through the self-test command.

## Run

    python3 main.py --help
    python3 main.py --self-test

See the command-line help for input paths and output modes.

## Design notes

Invisible Unicode scanner is kept as a single-file utility so it can be copied into an existing workflow without installing a package. Parsing and reporting logic remain separate from the CLI entry point.

## Project files

- main.py — complete implementation and built-in tests.
- assets/preview.svg — animated text integrity check illustration.
- .github/workflows/tests.yml — syntax check and self-test on pushes and pull requests.

## Limitations

This is a static inspection tool, not a replacement for the platform's native validator. It does not execute parsed commands or automatically rewrite configuration.

## Contributing

Please include a minimal, non-sensitive sample and expected output with bug reports. New parsing rules should include a self-test case.

## License

MIT — see LICENSE.
