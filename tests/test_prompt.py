from ptk.prompt import prompt, ValidationError


def _must_hello(s: str) -> None:
    if s.lower() != "hello":
        raise ValidationError("not hello")


def test_validator_example(monkeypatch):
    inputs = iter([" ", "world", "hello"])  # two failures, then success
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert prompt("Say hi:", validate=_must_hello) == "hello"

