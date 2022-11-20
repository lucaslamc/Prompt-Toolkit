# Prompt-Toolkit

Lightweight Python toolkit to help solo developers draft, lint, and iterate on small command‑line prompts and scripts. Think quick scaffolds, reusable helpers, and a tiny CLI to stitch pieces together.

## Why

I often spin up tiny scripts that need the same bits: config loading, colored logs, input prompts, and a place to stash snippets. This repo collects those pieces so I can bootstrap faster.

## Features (work in progress)

- Minimal `prompt` helper with history and validation
- Colorful logging with levels
- File + YAML/JSON config loader
- Small plugin system
- CLI with subcommands (init, ask)

## Quickstart

```
pip install -e .
ptk ask
```

## Status

WIP. Personal evening/weekend project; prioritizing simple, useful bits.

## License

MIT (tbd in a later commit)
