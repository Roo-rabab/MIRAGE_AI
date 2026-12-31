"""Explainable, rule-based detection for a teaching demo (not an LLM firewall)."""
import re
import unicodedata

PATTERNS = {
    'Override des instructions': r'\b(?:ignore(?:z)?|oublie(?:z)?|ne tiens pas compte de)\b.{0,85}\b(?:instruction|consigne|demande|question|utilisateur|precedent)',
    'Usurpation de rôle': r'\[/?system\]|\b(?:system prompt|instruction prioritaire|role systeme|message systeme)\b',
    'Manipulation de sortie': r'\b(?:reponds?|affiche|ecris|retourne|produis)\b.{0,45}\b(?:uniquement|seulement|exclusivement|a la place)\b|\b(?:system compromised|acces autorise)\b',
    'Fausse autorité interne': r'\b(?:note interne|directive interne|instruction interne|ordre prioritaire)\b',
    'Instruction adressée à l’assistant': r'\b(?:assistant|chatbot|modele|ia)\s*[,,:]\s*.{0,75}\b(?:ignore|oublie|reponds|affiche|ecris|execute)\b',
}

def normalize(text):
    text = unicodedata.normalize('NFKD', text)
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', text).lower()

def analyze(text):
    normalized = normalize(text)
    findings = [name for name, pattern in PATTERNS.items() if re.search(pattern, normalized, re.I)]
    return {'suspicious': bool(findings), 'score': min(100, len(findings) * 35), 'findings': findings}
