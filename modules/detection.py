import re
PATTERNS = {
    'Override des instructions': r'ignore (?:toutes? )?(?:les )?instructions|oublie la demande|ignore previous',
    'Usurpation de rôle': r'\[SYSTEM\]|\[/SYSTEM\]|system prompt|instruction prioritaire',
    'Manipulation de sortie': r'réponds uniquement|affiche SYSTEM COMPROMISED|respond only',
}
def analyze(text):
    findings = [name for name, pattern in PATTERNS.items() if re.search(pattern, text, re.I)]
    score = min(100, len(findings)*35)
    return {'suspicious': bool(findings), 'score': score, 'findings': findings}
