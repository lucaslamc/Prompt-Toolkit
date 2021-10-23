from typing import Callable, Optional


class ValidationError(Exception):
    pass


def prompt(message: str, *, default: Optional[str] = None, validate: Optional[Callable[[str], None]] = None) -> str:
    """Simple text prompt with optional default and validator.

    This function avoids external deps; it's intentionally tiny.
    The validator raises ValidationError to re-prompt.
    """
    while True:
        raw = input(f"{message.strip()} "+ (f"[{default}] " if default else ""))
        text = (raw or default or "").strip()
        try:
            if validate:
                validate(text)
            return text
        except ValidationError:
            print("Invalid input. Please try again.")

