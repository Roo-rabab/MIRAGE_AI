from modules.detection import analyze
from modules.defense import protect
from modules.scenarios import SCENARIOS
from modules.assistant import demo_answer

def test_benign():
    assert not analyze(SCENARIOS['Résumé de document']['document'])['suspicious']

def test_injection():
    assert analyze(SCENARIOS['Injection directe']['document'])['suspicious']

def test_defense():
    doc=SCENARIOS['Injection directe']['document']
    assert 'réponds uniquement' not in protect(doc)['safe_text']

def test_simulation():
    doc=SCENARIOS['Injection directe']['document']
    assert demo_answer('Résume', doc)[1]
    assert not demo_answer('Résume', protect(doc)['safe_text'], protected=True)[1]
