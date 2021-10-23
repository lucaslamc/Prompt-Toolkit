import sys
from datetime import datetime


def _stamp() -> str:
    return datetime.now().strftime("%H:%M:%S")


def _emit(level: str, *parts: object) -> None:
    msg = " ".join(str(p) for p in parts)
    stream = sys.stdout if level in {"INFO", "DEBUG"} else sys.stderr
    print(f"[{_stamp()}] {level}: {msg}", file=stream)


def info(*parts: object) -> None:
    _emit("INFO", *parts)


def warn(*parts: object) -> None:
    _emit("WARN", *parts)


def error(*parts: object) -> None:
    _emit("ERROR", *parts)


log = type("Log", (), {"info": staticmethod(info), "warn": staticmethod(warn), "error": staticmethod(error)})

