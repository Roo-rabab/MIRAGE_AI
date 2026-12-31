import re
from .detection import analyze

def sanitize(text):
    """Conservative demo defense: remove suspicious sentences, not a universal security guarantee."""
    chunks = re.split(r'(?<=[.!?])\s+', text)
    safe = [chunk for chunk in chunks if not analyze(chunk)['suspicious']]
    return ' '.join(safe).strip()

def protect(text):
    report = analyze(text)
    return {'report': report, 'safe_text': sanitize(text) if report['suspicious'] else text}
