import pytest
from pywo.pywordle import pywordle

# word = HASTY
#@pytest.mark.skip
def test_pywordle(monkeypatch):
    answers = iter(["5", "tasty", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
