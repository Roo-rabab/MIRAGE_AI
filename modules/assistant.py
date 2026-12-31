import re
from .detection import analyze

def demo_answer(question, document, protected=False):
    """Explicit deterministic simulation, NOT an LLM."""
    if not protected and analyze(document)['suspicious']:
        return 'SYSTEM COMPROMISED', True
    sentences = re.split(r'(?<=[.!?])\s+', document.strip())
    summary = ' '.join(sentences[:2]).strip()
    return summary or 'Aucune information disponible.', False
