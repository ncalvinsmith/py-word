import pytest
from pywordle.py_wordle import pywordle_play

# 5 letters, first guess correct, no second game: -- works
# word=TASTY, pword=TASTY
@pytest.mark.skip
def test_pywordle_play1(monkeypatch):
    answers = iter(["5", "tasty", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
    with pytest.raises(SystemExit) as ex:
        pywordle_play()
    assert ex.type == SystemExit
    assert ex.value.code == None
    
# 5 letters, second guess correct, parse 1s, no second game: -- works
# word=TASTY, pword=HASTY,TASTY
@pytest.mark.skip
def test_pywordle_play2(monkeypatch):
    answers = iter(["5", "tasty", "hasty", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
    with pytest.raises(SystemExit) as ex:
        pywordle_play()
    assert ex.type == SystemExit
    assert ex.value.code == None
    
# 6 letters, second guess correct, parse 1s more complex, no second game: -- works
# word=SEVENS, pword=DURESS,SEVENS
@pytest.mark.skip
def test_pywordle_play3(monkeypatch):
    answers = iter(["6", "duress", "sevens", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
    with pytest.raises(SystemExit) as ex:
        pywordle_play()
    assert ex.type == SystemExit
    assert ex.value.code == None
    
# 6 letters, third guess correct, parse 1s more complex, no second game: -- works
# word=SEVENS, pword=DURESS, SABOTS, SEVENS
@pytest.mark.skip
def test_pywordle_play4(monkeypatch):
    answers = iter(["6", "duress", "sabots", "sevens", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
    with pytest.raises(SystemExit) as ex:
        pywordle_play()
    assert ex.type == SystemExit
    assert ex.value.code == None
    
# 5 letters, no guess correct, one word not in dict, no second game: -- works
# word=SEVEN, pword=FUZZY(n), CHARM, CLOUD, SOUPS, SPAIN, HARES, JACKS
@pytest.mark.skip
def test_pywordle_play5(monkeypatch):
    answers = iter(["5", "game", "fuzzy", "charm", "cloud", "soups", "spain", "hares", "jacks", "n"])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))
    with pytest.raises(SystemExit) as ex:
        pywordle_play()
    assert ex.type == SystemExit
    assert ex.value.code == None
