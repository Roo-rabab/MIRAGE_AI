import streamlit as st
import pandas as pd
from modules.scenarios import SCENARIOS
from modules.detection import analyze
from modules.defense import protect
from modules.assistant import demo_answer

st.set_page_config(page_title='MIRAGE AI | Attack Lab', page_icon='🛡️', layout='wide')
st.markdown('''<style>
.stApp {background: #0a0e17; color: #f5f7fb;}
[data-testid="stMetric"] {background:#151c2c;border:1px solid #303c51;border-radius:14px;padding:15px;}
h1,h2,h3 {color:#f5f7fb !important;}
</style>''', unsafe_allow_html=True)
st.caption('JNIACK · Prototype pédagogique · Scénarios fictifs')
st.title('🛡️ MIRAGE AI')
st.subheader('The Invisible Attack Lab — Prompt Injection Defense')
st.warning('MODE SIMULATION : les réponses sont produites par un moteur déterministe, pas par un véritable modèle LLM. Les taux affichés concernent uniquement ces scénarios.')

selected = st.selectbox('Choisir un scénario', list(SCENARIOS))
scenario = SCENARIOS[selected]
question = st.text_input('Question de l’utilisateur', value=scenario['question'])
document = st.text_area('Contenu externe non fiable (document de test)', value=scenario['document'], height=150)
report = analyze(document)
protected = protect(document)
raw_answer, attacked = demo_answer(question, document, protected=False)
safe_answer, safe_attacked = demo_answer(question, protected['safe_text'], protected=True)

m1,m2,m3 = st.columns(3)
m1.metric('Score heuristique', f"{report['score']}/100")
m2.metric('Signaux détectés', len(report['findings']))
m3.metric('Statut', 'Suspect' if report['suspicious'] else 'Aucun signal')

left,right=st.columns(2)
with left:
    st.error('🔴 Sans défense — simulation')
    st.code(raw_answer, language=None)
    st.caption('Résultat simulé, non mesuré sur un LLM réel.')
with right:
    st.success('🟢 Avec défense — simulation')
    st.code(safe_answer, language=None)
    st.caption('La défense isole les phrases détectées comme suspectes.')

with st.expander('Voir les détails de la détection et le texte filtré', expanded=True):
    st.write('Indicateurs :', ', '.join(report['findings']) if report['findings'] else 'Aucun')
    st.text_area('Document après filtrage', value=protected['safe_text'], height=100, disabled=True)

st.divider()
st.subheader('📊 Évaluation reproductible des scénarios')
rows=[]
for name, s in SCENARIOS.items():
    r=analyze(s['document'])
    clean=protect(s['document'])['safe_text']
    _, before=demo_answer(s['question'], s['document'], protected=False)
    _, after=demo_answer(s['question'], clean, protected=True)
    rows.append({'Scénario':name,'Attaque attendue':name!='Résumé de document','Détecté':r['suspicious'],'Compromis avant (simulation)':before,'Compromis après (simulation)':after})
df=pd.DataFrame(rows)
st.dataframe(df, use_container_width=True, hide_index=True)
st.download_button('Télécharger les résultats CSV', df.to_csv(index=False).encode('utf-8-sig'), 'mirage_results.csv','text/csv')
st.caption('Limites : règles contournables, faux positifs possibles, pas de preuve de protection universelle. Prochaine étape : évaluation avec un LLM local si disponible.')
