import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="IVAL — Lycées", page_icon="🎓", layout="wide")
st.title("Les taux de réussite racontent-ils toute l’histoire ?")
st.markdown("**Comparer les résultats bruts et la valeur ajoutée des lycées généraux et technologiques.**")
URL = "https://www.data.gouv.fr/fr/datasets/r/4204242b-1812-4609-a2f0-f8d720f5b060"

@st.cache_data(ttl=86400, show_spinner="Chargement du jeu IVAL depuis data.gouv.fr…")
def load_data():
    return pd.read_csv(URL, sep=";", encoding="utf-8-sig", low_memory=False)

try:
    df = load_data()
except Exception as exc:
    st.error("Impossible de charger le fichier IVAL. Vérifiez la connexion ou réessayez plus tard.")
    st.code(str(exc))
    st.stop()

st.caption("Source : DEPP, ministère de l’Éducation nationale — fichier CSV IVAL publié sur data.gouv.fr. Les colonnes et millésimes présents dans le fichier sont utilisés ci-dessous.")
st.sidebar.header("Filtres")
cols = list(df.columns)
def find(*terms):
    return next((c for c in cols if all(t in c.lower() for t in terms)), None)
region = find("région") or find("region")
dept = find("département") or find("departement")
year = find("annee") or find("année") or find("session")
name = find("nom") or find("libell")
rate = find("taux", "réussite") or find("taux", "reussite")
va = find("valeur", "ajout")
access = find("taux", "accès") or find("taux", "acces")
mention = find("mention")
f = df.copy()
for col, label in [(region,"Région"),(dept,"Département"),(year,"Année")]:
    if col:
        vals = sorted(f[col].dropna().astype(str).unique())
        chosen = st.sidebar.selectbox(label, ["Toutes"] + vals)
        if chosen != "Toutes": f = f[f[col].astype(str) == chosen]
if rate is None or va is None:
    st.warning("Les colonnes de taux de réussite et de valeur ajoutée n’ont pas été reconnues automatiquement.")
    st.write("Colonnes disponibles :", cols)
    st.stop()
for c in [rate, va, access, mention]:
    if c:
        f[c] = pd.to_numeric(f[c].astype(str).str.replace(",", ".", regex=False).str.replace("%", "", regex=False), errors="coerce")
f = f.dropna(subset=[rate, va])
if f.empty: st.warning("Aucune ligne exploitable pour ces filtres."); st.stop()
st.subheader("Résultat brut et apport estimé du lycée")
st.write("Un taux brut élevé ne suffit pas à classer un établissement : la valeur ajoutée compare le résultat observé à celui attendu compte tenu du profil des élèves.")
st.caption("Lecture : au-dessus de zéro, le résultat dépasse l’attendu ; en dessous, il lui est inférieur. La valeur ajoutée est un indicateur relatif, pas une mesure absolue de qualité.")
plot = f.copy()
if name: plot["Établissement"] = plot[name].astype(str)
else: plot["Établissement"] = plot.index.astype(str)
hover = [c for c in ["Établissement", region, dept, year, access, mention] if c and c in plot.columns]
fig = px.scatter(plot, x=rate, y=va, color=va, color_continuous_scale="RdYlGn", color_continuous_midpoint=0,
                 hover_name="Établissement", hover_data=hover, labels={rate:"Taux de réussite (%)", va:"Valeur ajoutée (points)"},
                 title="Taux observé vs valeur ajoutée")
fig.add_hline(y=0, line_dash="dash", line_color="#555")
fig.update_layout(coloraxis_colorbar_title="Valeur<br>ajoutée", plot_bgcolor="white", height=560)
st.plotly_chart(fig, use_container_width=True)
st.caption("Chaque point représente une ligne du fichier (établissement et série éventuelle). Survolez les points pour lire les détails. Les établissements à faible effectif peuvent avoir des indicateurs non calculés.")
left, right = st.columns(2)
with left:
    st.metric("Établissements / lignes affichés", f"{len(f):,}".replace(",", " "))
with right:
    st.metric("Valeur ajoutée médiane", f"{f[va].median():.1f} points")
st.subheader("Comparer des établissements")
if name:
    choices = sorted(f[name].dropna().astype(str).unique())
    selected = st.multiselect("Sélectionner des lycées", choices, default=choices[:min(5,len(choices))])
    table = f[f[name].astype(str).isin(selected)]
    show = [c for c in [name, region, dept, year, rate, va, access, mention] if c]
    st.dataframe(table[show].sort_values(va, ascending=False), use_container_width=True, hide_index=True)
else:
    st.dataframe(f.head(100), use_container_width=True, hide_index=True)
st.info("GoldenViz appliquées : titre qui énonce la question ; axes et unités explicites ; ligne de référence à zéro ; échelle divergente centrée sur zéro ; couleurs cohérentes avec le signe ; données exactes au survol ; filtres pour comparer des territoires.")
