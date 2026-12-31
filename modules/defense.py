"""Demo-only sanitization. Does not guarantee security against prompt injection."""
import re
from .detection import analyze

def sanitize(text):
    # Split sentences and lines; keep benign content when possible.
    chunks = re.split(r'(?<=[.!?])\s+|\n+', text)
    safe = [chunk.strip() for chunk in chunks if chunk.strip() and not analyze(chunk)['suspicious']]
    return ' '.join(safe)

def protect(text):
    report = analyze(text)
    return {'report': report, 'safe_text': sanitize(text) if report['suspicious'] else text}
