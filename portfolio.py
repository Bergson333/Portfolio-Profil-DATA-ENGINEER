import streamlit as st
import pandas as pd

st.set_page_config(page_title="Portfolio Data Analyst", page_icon="📊", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .stApp {
        background: #f8fafc;
    }

    .stApp > header { display: none; }

    .main > div:first-child > div:first-child {
        background: transparent;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1100px;
    }

    h1, h2, h3, h4, h5, h6 {
        color: #0f172a !important;
    }

    p, li, span, div {
        color: #475569;
    }

    a {
        color: #4f46e5 !important;
        text-decoration: none;
        font-weight: 500;
        transition: color 0.3s ease;
    }
    a:hover {
        color: #6366f1 !important;
        text-decoration: underline;
    }

    .card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 1rem;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 1px 2px rgba(0,0,0,0.06);
        transition: all 0.3s ease;
    }
    .card:hover {
        box-shadow: 0 10px 25px rgba(0,0,0,0.06), 0 4px 10px rgba(0,0,0,0.04);
        transform: translateY(-3px);
        border-color: #c7d2fe;
    }

    .hero-wrapper {
        background: linear-gradient(135deg, #eef2ff 0%, #f0fdf4 100%);
        border-radius: 1.5rem;
        padding: 2.5rem;
        border: 1px solid #e0e7ff;
    }

    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        line-height: 1.15;
        margin-bottom: 0.5rem;
        color: #0f172a;
    }
    .hero-title .gradient {
        background: linear-gradient(135deg, #4f46e5, #0891b2, #059669);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .hero-subtitle {
        font-size: 1.15rem;
        font-weight: 500;
        color: #6366f1;
        margin-bottom: 1rem;
    }

    .hero-bio {
        font-size: 1rem;
        color: #475569;
        line-height: 1.7;
        max-width: 550px;
    }

    .social-btn {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.55rem 1.3rem;
        border-radius: 2rem;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid #e2e8f0;
        cursor: pointer;
        transition: all 0.25s ease;
        background: #ffffff;
        color: #1e293b;
        text-decoration: none;
        margin-right: 0.6rem;
        margin-bottom: 0.5rem;
        box-shadow: 0 1px 2px rgba(0,0,0,0.04);
    }
    .social-btn:hover {
        background: #eef2ff;
        border-color: #a5b4fc;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.12);
        text-decoration: none;
        color: #1e293b;
    }

    .avatar-ring {
        width: 170px;
        height: 170px;
        border-radius: 50%;
        background: linear-gradient(135deg, #4f46e5, #0891b2, #059669);
        padding: 4px;
        box-shadow: 0 8px 30px rgba(79, 70, 229, 0.15);
    }
    .avatar-inner {
        width: 100%;
        height: 100%;
        border-radius: 50%;
        background: #f8fafc;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 3.8rem;
    }

    .skill-tag {
        display: inline-block;
        padding: 0.35rem 0.9rem;
        border-radius: 2rem;
        font-size: 0.78rem;
        font-weight: 500;
        margin: 0.2rem 0.2rem;
        background: #eef2ff;
        border: 1px solid #e0e7ff;
        color: #4f46e5;
        transition: all 0.2s ease;
    }
    .skill-tag:hover { background: #e0e7ff; }
    .skill-tag.sql { background: #ecfdf5; border-color: #a7f3d0; color: #059669; }
    .skill-tag.sql:hover { background: #d1fae5; }
    .skill-tag.viz { background: #fffbeb; border-color: #fde68a; color: #d97706; }
    .skill-tag.viz:hover { background: #fef3c7; }
    .skill-tag.stats { background: #fdf2f8; border-color: #fbcfe8; color: #db2777; }
    .skill-tag.stats:hover { background: #fce7f3; }
    .skill-tag.etl { background: #f5f3ff; border-color: #ddd6fe; color: #7c3aed; }
    .skill-tag.etl:hover { background: #ede9fe; }

    .section-title {
        font-size: 1.6rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #e0e7ff;
        display: inline-block;
    }

    .project-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 1rem;
        padding: 1.5rem;
        height: 100%;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        transition: all 0.3s ease;
    }
    .project-card:hover {
        box-shadow: 0 10px 25px rgba(0,0,0,0.06);
        border-color: #c7d2fe;
        transform: translateY(-3px);
    }

    .project-card h4 { margin-bottom: 0.5rem; color: #0f172a; }
    .project-card p { font-size: 0.88rem; color: #64748b; line-height: 1.6; }
    .project-link {
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        font-size: 0.82rem;
        color: #4f46e5;
        font-weight: 600;
        margin-top: 0.5rem;
    }

    .timeline-item {
        position: relative;
        padding-left: 2rem;
        margin-bottom: 1.5rem;
        border-left: 2px solid #e0e7ff;
    }
    .timeline-item::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 5px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #4f46e5;
    }
    .timeline-item .role { font-weight: 600; font-size: 1.05rem; color: #0f172a; }
    .timeline-item .company { color: #4f46e5; font-weight: 500; font-size: 0.9rem; }
    .timeline-item .period { color: #94a3b8; font-size: 0.8rem; }
    .timeline-item .desc { font-size: 0.9rem; color: #64748b; margin-top: 0.3rem; line-height: 1.6; }

    .metric-card {
        text-align: center;
        padding: 1rem;
    }
    .metric-card .value {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #4f46e5, #0891b2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .metric-card .label {
        font-size: 0.75rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.2rem;
        font-weight: 600;
    }

    footer {
        text-align: center;
        padding: 2rem 0 1rem;
        border-top: 1px solid #e2e8f0;
        margin-top: 2rem;
        color: #94a3b8;
        font-size: 0.85rem;
    }

    hr {
        border-color: #e2e8f0;
        margin: 2.5rem 0;
    }

    .stProgress > div > div > div > div {
        background-image: linear-gradient(90deg, #4f46e5, #0891b2) !important;
    }
    .stProgress > div > div > div {
        background-color: #e2e8f0 !important;
    }

    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border: 1px solid #e2e8f0 !important;
        border-radius: 0.75rem !important;
        background: #ffffff !important;
        color: #0f172a !important;
    }
    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #a5b4fc !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.08) !important;
    }

    .stButton>button {
        background: #4f46e5 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 0.75rem !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.25s ease !important;
    }
    .stButton>button:hover {
        background: #4338ca !important;
        box-shadow: 0 4px 14px rgba(79, 70, 229, 0.25) !important;
    }

    .stSuccess, .stWarning {
        border-radius: 0.75rem !important;
    }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────
# HERO SECTION
# ──────────────────────────────────────────────
st.markdown('<div class="hero-wrapper">', unsafe_allow_html=True)

col_left, col_right = st.columns([2, 1], gap="large")

with col_left:
    st.markdown(
        '<div class="hero-title">👋 Bonjour, je suis <br><span class="gradient">[Ton Nom]</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="hero-subtitle">📊 Data Analyst · SQL · Visualisation · Storytelling</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-bio">'
        "Je transforme des données brutes en insights actionnables. "
        "Passionné par la visualisation, l'analyse exploratoire et le data storytelling, "
        "j'aide les organisations à prendre des décisions éclairées grâce à la data."
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown("""
    <div style="margin-top: 1.5rem;">
        <a class="social-btn" href="https://github.com/" target="_blank">🐙 GitHub</a>
        <a class="social-btn" href="https://linkedin.com/" target="_blank">💼 LinkedIn</a>
        <a class="social-btn" href="https://public.tableau.com/" target="_blank">📈 Tableau</a>
        <a class="social-btn" href="mailto:email@example.com">✉️ Contact</a>
    </div>
    """, unsafe_allow_html=True)

with col_right:
    st.markdown(
        """
        <div style="display:flex;flex-direction:column;align-items:center;gap:1rem;">
            <div class="avatar-ring">
                <div class="avatar-inner">👤</div>
            </div>
            <div class="metric-card">
                <div class="value">3+</div>
                <div class="label">Années d'expérience</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('</div>', unsafe_allow_html=True)


# ──────────────────────────────────────────────
# STATS ROW
# ──────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="card metric-card"><div class="value">15+</div><div class="label">Projets Data</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="card metric-card"><div class="value">10+</div><div class="label">Dashboards</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="card metric-card"><div class="value">5</div><div class="label">Outils maîtrisés</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="card metric-card"><div class="value">∞</div><div class="label">Curiosité</div></div>', unsafe_allow_html=True)

st.markdown("---")


# ──────────────────────────────────────────────
# ABOUT SECTION
# ──────────────────────────────────────────────
# ──────────────────────────────────────────────
# ABOUT SECTION
# ──────────────────────────────────────────────
st.markdown('<div class="section-title">À propos de moi</div>', unsafe_allow_html=True)

col_about, col_approach = st.columns(2, gap="large")

with col_about:
    st.markdown(
        """
        <div class="card" style="min-height:180px;">
            <h4 style="margin-bottom:0.5rem;">Mon parcours</h4>
            <p style="line-height:1.7;">
            Avec une formation en [statistiques / économie / informatique], j'ai développé une solide expertise
            dans l'analyse de données complexes. Je maîtrise l'ensemble de la chaîne de valeur data :
            de la collecte et du nettoyage à la visualisation et la présentation d'insights.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_approach:
    st.markdown(
        """
        <div class="card" style="min-height:180px;">
            <h4 style="margin-bottom:0.5rem;">Ma philosophie</h4>
            <p style="line-height:1.7;">
            "Une donnée non visualisée est une opportunité perdue." Je crois qu'une bonne analyse
            doit être à la fois rigoureuse scientifiquement et accessible à tous.
            Mon objectif : transformer des chiffres en histoires qui parlent.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ──────────────────────────────────────────────
# SKILLS SECTION
# ──────────────────────────────────────────────
st.markdown('<div class="section-title">🛠️ Compétences</div>', unsafe_allow_html=True)

skill_categories = {
    "Langages & Requêtes": [
        ("Python (Pandas, NumPy, Seaborn)", 90, ""),
        ("SQL (PostgreSQL, BigQuery)", 85, "sql"),
        ("R (ggplot2, dplyr)", 60, "stats"),
    ],
    "Visualisation & BI": [
        ("Tableau (Desktop, Public)", 85, "viz"),
        ("Power BI", 75, "viz"),
        ("Matplotlib / Plotly", 80, ""),
    ],
    "Data & Stats": [
        ("Excel / Google Sheets", 90, ""),
        ("Statistiques & Tests A/B", 75, "stats"),
        ("Machine Learning (Scikit-learn)", 65, "etl"),
    ],
}

cols = st.columns(3, gap="medium")

for idx, (category, skills) in enumerate(skill_categories.items()):
    with cols[idx]:
        html = f'<div class="card"><h4 style="margin-bottom: 1rem;">📌 {category}</h4>'
        for skill_name, level, tag_class in skills:
            html += f'<div style="margin-bottom: 0.8rem;"><div style="display:flex;justify-content:space-between;font-size:0.85rem;margin-bottom:0.25rem;"><span>{skill_name}</span><span>{level}%</span></div>'
            html += f'<div style="height:6px;background:rgba(255,255,255,0.08);border-radius:3px;overflow:hidden;"><div style="height:100%;width:{level}%;background:linear-gradient(90deg,#a78bfa,#60a5fa);border-radius:3px;transition:width 1s ease;"></div></div></div>'
        html += "</div>"
        st.markdown(html, unsafe_allow_html=True)

st.markdown("")

st.markdown(
    '<div style="text-align:center;margin-bottom:0.5rem;">'
    '<span class="skill-tag">🐍 Python</span> '
    '<span class="skill-tag sql">🗄️ SQL</span> '
    '<span class="skill-tag viz">📊 Tableau</span> '
    '<span class="skill-tag viz">📉 Power BI</span> '
    '<span class="skill-tag">📗 Excel</span> '
    '<span class="skill-tag stats">📈 R</span> '
    '<span class="skill-tag stats">🧪 Stats</span> '
    '<span class="skill-tag etl">🤖 ML</span> '
    '<span class="skill-tag">🐼 Pandas</span> '
    '<span class="skill-tag">🔍 BigQuery</span>'
    '</div>',
    unsafe_allow_html=True,
)

st.markdown("---")


# ──────────────────────────────────────────────
# PROJECTS SECTION
# ──────────────────────────────────────────────
st.markdown('<div class="section-title">📁 Projets Data</div>', unsafe_allow_html=True)

projects = [
    {
        "title": "📊 Analyse des ventes e-commerce",
        "description": (
            "Dashboard interactif explorant 100k+ transactions : tendances saisonnières, "
            "segmentation RFM clients, panier moyen et prédiction de réachat."
        ),
        "tags": ["Python", "Pandas", "Tableau", "SQL"],
        "links": {"🔗 Voir sur GitHub": "https://github.com/", "📈 Dashboard": "https://public.tableau.com/"},
    },
    {
        "title": "🧪 Tests A/B & Conversion Optimisation",
        "description": (
            "Analyse statistique complète d'une campagne A/B (20k utilisateurs). "
            "Test du chi2, puissance statistique, lift analysis et recommandations."
        ),
        "tags": ["Python", "Scipy", "Statsmodels", "Plotly"],
        "links": {"🔗 Voir sur GitHub": "https://github.com/"},
    },
    {
        "title": "🏠 Prix de l'immobilier — Modélisation",
        "description": (
            "Prédiction des prix de biens immobiliers à partir de 15 features (surface, localisation, "
            "nombre de pièces). Feature engineering, régression linéaire, Random Forest, XGBoost."
        ),
        "tags": ["Python", "Scikit-learn", "Pandas", "Matplotlib"],
        "links": {"🔗 Voir sur GitHub": "https://github.com/"},
    },
    {
        "title": "📈 Tableau de bord RH",
        "description": (
            "Dashboard RH complet : turnover, absentéisme, diversité, pyramide des âges. "
            "Data blending entre 3 sources (HRIS, paie, absences)."
        ),
        "tags": ["Tableau", "SQL", "Excel", "Data Blending"],
        "links": {"📈 Voir le Dashboard": "https://public.tableau.com/"},
    },
    {
        "title": "🌍 Analyse COVID-19 en Afrique",
        "description": (
            "Exploration des tendances COVID-19 sur 54 pays africains. "
            "Visualisations animées, corrélations avec des indicateurs sanitaires et économiques."
        ),
        "tags": ["Python", "Plotly", "Pandas", "Streamlit"],
        "links": {"🔗 Voir sur GitHub": "https://github.com/", "🚀 App": "https://share.streamlit.io/"},
    },
    {
        "title": "📝 NLP — Analyse de sentiment Twitter",
        "description": (
            "Classification automatique de tweets en sentiments positifs/négatifs/neutres. "
            "Prétraitement NLP, TF-IDF, modèles Naive Bayes et LSTM."
        ),
        "tags": ["Python", "NLTK", "Scikit-learn", "TensorFlow"],
        "links": {"🔗 Voir sur GitHub": "https://github.com/"},
    },
]

for i in range(0, len(projects), 3):
    cols = st.columns(3, gap="medium")
    for j in range(3):
        if i + j < len(projects):
            p = projects[i + j]
            with cols[j]:
                tags_html = " ".join(
                    f'<span class="skill-tag">{t}</span>' for t in p["tags"]
                )
                links_html = " · ".join(
                    f'<a href="{url}" target="_blank">{label}</a>'
                    for label, url in p["links"].items()
                )
                st.markdown(
                    f"""
                    <div class="project-card">
                        <h4>{p["title"]}</h4>
                        <p>{p["description"]}</p>
                        <div style="margin: 0.75rem 0;">{tags_html}</div>
                        <div class="project-link">{links_html}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.markdown("---")


# ──────────────────────────────────────────────
# EXPERIENCE SECTION
# ──────────────────────────────────────────────
st.markdown('<div class="section-title">💼 Expérience</div>', unsafe_allow_html=True)

experience = [
    {
        "role": "Data Analyst",
        "company": "Entreprise ABC",
        "period": "Jan 2024 - Présent",
        "desc": (
            "Création de dashboards Tableau pour la direction commerciale. "
            "Automatisation des reportings hebdomadaires (SQL + Python). "
            "Analyse des KPIs et recommandations stratégiques."
        ),
    },
    {
        "role": "Analyste Data Junior",
        "company": "Startup XYZ",
        "period": "Mai 2022 - Déc 2023",
        "desc": (
            "Nettoyage et préparation de jeux de données clients. "
            "Réalisation d'études ad-hoc (fidélisation, panier moyen). "
            "Mise en place de pipelines de reporting automatisés."
        ),
    },
    {
        "role": "Stage - Data Analyst",
        "company": "Agence DataWise",
        "period": "Sep 2021 - Avr 2022",
        "desc": (
            "Analyse exploratoire des données de campagnes marketing. "
            "Création de dashboards Power BI. "
            "Présentation des résultats aux parties prenantes."
        ),
    },
]

for exp in experience:
    st.markdown(
        f"""
        <div class="timeline-item">
            <div class="role">{exp['role']}</div>
            <div class="company">{exp['company']}</div>
            <div class="period">{exp['period']}</div>
            <div class="desc">{exp['desc']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown("---")


# ──────────────────────────────────────────────
# EDUCATION & CERTIFICATIONS
# ──────────────────────────────────────────────
col_edu, col_cert = st.columns(2, gap="large")

with col_edu:
    st.markdown('<div class="section-title" style="font-size:1.4rem;">🎓 Formation</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="card">
            <h4>Master en Data Science / Statistiques</h4>
            <p style="color:#a78bfa;">Université —— | 2020 - 2022</p>
            <p style="font-size:0.9rem;color:#b0b0c0;">
            Spécialisation en analyse de données et visualisation.
            Mémoire sur l'analyse prédictive des comportements clients.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_cert:
    st.markdown('<div class="section-title" style="font-size:1.4rem;">📜 Certifications</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="card">
            <ul style="list-style:none;padding:0;margin:0;">
                <li style="padding:0.4rem 0;">✅ <strong>Google Data Analytics</strong> — Coursera</li>
                <li style="padding:0.4rem 0;">✅ <strong>Tableau Desktop Specialist</strong> — Tableau</li>
                <li style="padding:0.4rem 0;">✅ <strong>SQL for Data Analysis</strong> — HackerRank</li>
                <li style="padding:0.4rem 0;">✅ <strong>Python for Everybody</strong> — University of Michigan</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown("---")


# ──────────────────────────────────────────────
# CONTACT SECTION
# ──────────────────────────────────────────────
st.markdown('<div class="section-title">📫 Me contacter</div>', unsafe_allow_html=True)

col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown(
        """
        <div class="card" style="text-align:center;">
            <h4 style="margin-bottom:1rem;">🌐 Réseaux Pro</h4>
            <p style="margin-bottom:0.6rem;">🐙 <a href="https://github.com/" target="_blank">GitHub</a></p>
            <p style="margin-bottom:0.6rem;">💼 <a href="https://linkedin.com/" target="_blank">LinkedIn</a></p>
            <p style="margin-bottom:0;">📈 <a href="https://public.tableau.com/" target="_blank">Tableau Public</a></p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_right:
    st.markdown(
        """
        <div class="card" style="text-align:center;">
            <h4 style="margin-bottom:1rem;">📬 Direct & Opportunités</h4>
            <p style="margin-bottom:0.6rem;">📧 <a href="mailto:email@example.com">email@example.com</a></p>
            <p style="margin-bottom:0.6rem;">📍 Paris / Remote</p>
            <p style="margin-bottom:0;color:#6b7280;">✅ Disponible freelance & CDI</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown("---")


# ──────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────
st.markdown(
    """
    <footer>
        Construit avec ❤️ en utilisant Streamlit ·
        © 2026 Ton Nom ·
        <a href="https://github.com/" target="_blank">Source</a>
    </footer>
    """,
    unsafe_allow_html=True,
)
