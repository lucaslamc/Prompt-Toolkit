from ptk.config import load
from pathlib import Path


def test_load_json(tmp_path: Path):
    p = tmp_path / "c.json"
    p.write_text('{"a": 1, "b": "x"}')
    assert load(p) == {"a": 1, "b": "x"}


def test_load_kv(tmp_path: Path):
    p = tmp_path / "c.env"
    p.write_text("""
    # comment
    A=1
    B = y
    
    """
    )
    assert load(p) == {"A": "1", "B": "y"}

