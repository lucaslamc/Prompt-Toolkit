from __future__ import annotations

import argparse
from pathlib import Path

from .log import log
from .prompt import prompt, ValidationError
from .config import load as load_config


def _is_nonempty(s: str) -> None:
    if not s:
        raise ValidationError("empty")


def init_cmd(args: argparse.Namespace) -> int:
    target = Path(args.path).resolve()
    target.mkdir(parents=True, exist_ok=True)
    (target / ".keep").write_text("")
    log.info("initialized", target)
    return 0


def ask_cmd(_: argparse.Namespace) -> int:
    name = prompt("Project name:", validate=_is_nonempty)
    owner = prompt("Owner:", default="me")
    cfg = load_config(".ptk.env")
    log.info("ok", {"name": name, "owner": owner, **cfg})
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="ptk", description="Tiny prompt toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="init a project folder")
    p_init.add_argument("path")
    p_init.set_defaults(func=init_cmd)

    p_ask = sub.add_parser("ask", help="interactive ask demo")
    p_ask.set_defaults(func=ask_cmd)

    args = p.parse_args(argv)
    return int(args.func(args) or 0)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
