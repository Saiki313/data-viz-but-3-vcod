from __future__ import annotations

import io
import re
import unicodedata
import zipfile
from typing import Iterable

import pandas as pd
import plotly.express as px
import requests
import streamlit as st


# Fichier national INSEE, diffusion de juillet 2026 : naissances de 1900 à 2025.
DATA_URL = "https://www.insee.fr/fr/statistiques/fichier/8595130/prenoms-2025-nat_csv.zip"
INSEE_PAGE = "https://www.insee.fr/fr/statistiques/8595130"

st.set_page_config(
    page_title="Prénoms en France – évolutions et générations",
    page_icon="📊",
    layout="wide",
)


def _simplify(value: object) -> str:
    """Normalise un nom de colonne pour accepter plusieurs versions du fichier INSEE."""
    value = unicodedata.normalize("NFKD", str(value))
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]", "", value.lower())


def _read_table(raw_bytes: bytes) -> pd.DataFrame:
    """Lit un CSV ou le CSV contenu dans l'archive ZIP de l'INSEE."""
    if zipfile.is_zipfile(io.BytesIO(raw_bytes)):
        with zipfile.ZipFile(io.BytesIO(raw_bytes)) as archive:
            csv_members = [name for name in archive.namelist() if name.lower().endswith(".csv")]
            if not csv_members:
                raise ValueError("Aucun fichier CSV n'a été trouvé dans l'archive ZIP.")
            # Le fichier national est l'archive attendue ; le premier CSV suffit.
            csv_bytes = archive.read(csv_members[0])
    else:
        csv_bytes = raw_bytes

    # Le séparateur officiel est généralement ';'. Le second essai couvre les variantes CSV.
    frame = pd.read_csv(io.BytesIO(csv_bytes), sep=";", encoding="utf-8-sig", low_memory=False)
    if len(frame.columns) == 1:
        frame = pd.read_csv(io.BytesIO(csv_bytes), sep=None, engine="python", encoding="utf-8-sig")

    aliases = {
        "sexe": "SEXE",
        "prenom": "PRENOM",
        "preusuel": "PRENOM",
        "periode": "ANNEE",
        "annais": "ANNEE",
        "annee": "ANNEE",
        "year": "ANNEE",
        "valeur": "EFFECTIF",
        "nombre": "EFFECTIF",
        "effectif": "EFFECTIF",
        "count": "EFFECTIF",
        "rang": "RANG",
    }
    rename_map = {}
    for column in frame.columns:
        canonical = aliases.get(_simplify(column))
        if canonical:
            rename_map[column] = canonical
    frame = frame.rename(columns=rename_map)

    required = {"SEXE", "PRENOM", "ANNEE", "EFFECTIF"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(
            "Colonnes manquantes : " + ", ".join(sorted(missing))
            + ". Vérifie que le fichier est bien le fichier national des prénoms de l'INSEE."
        )

    frame["SEXE"] = frame["SEXE"].astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    sex_mapping = {
        "1": "Garçons", "2": "Filles",
        "M": "Garçons", "F": "Filles",
        "Masculin": "Garçons", "Féminin": "Filles",
        "masculin": "Garçons", "féminin": "Filles",
    }
    frame["SEXE"] = frame["SEXE"].replace(sex_mapping)

    frame["PRENOM"] = frame["PRENOM"].astype(str).str.strip().str.title()
    frame["ANNEE"] = pd.to_numeric(frame["ANNEE"], errors="coerce")
    frame["EFFECTIF"] = pd.to_numeric(
        frame["EFFECTIF"].astype(str).str.replace(r"\s+", "", regex=True),
        errors="coerce",
    )
    frame = frame.dropna(subset=["SEXE", "PRENOM", "ANNEE", "EFFECTIF"]).copy()
    frame["ANNEE"] = frame["ANNEE"].astype(int)
    frame = frame[(frame["ANNEE"].between(1900, 2025)) & (frame["EFFECTIF"] >= 0)]

    # Certaines anciennes diffusions regroupent les prénoms rares dans une ligne dédiée.
    # On la conserve pour le dénominateur, mais on ne l'affiche pas comme un prénom.
    normalized_names = frame["PRENOM"].map(_simplify)
    rare_labels = {"prenomsrares", "prenomrare"}
    frame["EST_RARE"] = normalized_names.isin(rare_labels)

    group_cols = ["SEXE", "PRENOM", "ANNEE", "EST_RARE"]
    aggregations = {"EFFECTIF": "sum"}
    if "RANG" in frame.columns:
        frame["RANG"] = pd.to_numeric(frame["RANG"], errors="coerce")
        aggregations["RANG"] = "min"
    frame = frame.groupby(group_cols, as_index=False).agg(aggregations)
    return frame


@st.cache_data(ttl=24 * 60 * 60, show_spinner=False)
def load_remote_data() -> pd.DataFrame:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; PrenomsDataviz/1.0)"}
    response = requests.get(DATA_URL, headers=headers, timeout=90)
    response.raise_for_status()
    return _read_table(response.content)


def format_integer(value: float | int) -> str:
    return f"{int(round(value)):,}".replace(",", " ")


def main() -> None:
    st.title("Les prénoms en France : ce que les générations choisissent")
    st.markdown(
        "Explorer l'évolution des prénoms attribués à la naissance en France, "
        "de 1900 à 2025, et comparer leurs trajectoires selon les générations."
    )
    st.caption(
        "Question d'analyse : comment la popularité des prénoms a-t-elle évolué au fil des générations ?"
    )
    st.info(
        "Repère historique publié par l'INSEE en septembre 2026 : le nombre de prénoms différents "
        "est passé de 8 007 en 1946 à 65 940 en 2025. En parallèle, la part des cinq prénoms "
        "les plus donnés a nettement diminué : de 32,5 % à 5,5 % chez les garçons et de 21,3 % "
        "à 4,3 % chez les filles. Cela illustre une diversification des choix et une moindre "
        "concentration de la popularité."
    )

    st.sidebar.header("Données")
    uploaded = st.sidebar.file_uploader(
        "Importer le fichier national INSEE (ZIP ou CSV)",
        type=["zip", "csv"],
        help="Facultatif : sans import, l'application télécharge automatiquement le fichier national INSEE.",
    )

    try:
        if uploaded is not None:
            with st.spinner("Lecture du fichier importé…"):
                data = _read_table(uploaded.getvalue())
            source_label = uploaded.name
        else:
            with st.spinner("Téléchargement des données nationales de l'INSEE…"):
                data = load_remote_data()
            source_label = "Fichier national INSEE – diffusion juillet 2026"
    except Exception as error:  # noqa: BLE001 - message utile pour l'utilisateur dans l'application
        st.error(
            "Impossible de charger automatiquement les données. Vérifie ta connexion ou importe "
            "le fichier ZIP/CSV national téléchargé depuis le site de l'INSEE."
        )
        st.caption(f"Détail technique : {error}")
        st.markdown(f"[Télécharger les données sur le site de l'INSEE]({INSEE_PAGE})")
        st.stop()

    if data.empty:
        st.error("Le fichier ne contient aucune ligne exploitable.")
        st.stop()

    all_years = sorted(data["ANNEE"].unique())
    min_year, max_year = int(min(all_years)), int(max(all_years))
    sexes = [value for value in ["Filles", "Garçons"] if value in set(data["SEXE"].unique())]
    if not sexes:
        sexes = sorted(data["SEXE"].dropna().unique().tolist())

    st.sidebar.header("Filtres d'analyse")
    selected_sex = st.sidebar.selectbox("Prénoms", options=sexes, index=0)
    default_start = min(max(min_year, 1946), max_year)
    year_range = st.sidebar.slider(
        "Années de naissance",
        min_value=min_year,
        max_value=max_year,
        value=(default_start, max_year),
        step=1,
    )
    top_n = st.sidebar.slider("Nombre de prénoms dans le classement", 5, 15, 10)
    show_relative = st.sidebar.toggle(
        "Afficher la fréquence relative plutôt que l'effectif",
        value=True,
        help="Fréquence pour 10 000 prénoms enregistrés du même sexe et de la même année.",
    )

    selected = data[
        (data["SEXE"] == selected_sex)
        & (data["ANNEE"].between(year_range[0], year_range[1]))
    ].copy()
    if selected.empty:
        st.warning("Aucune donnée ne correspond à ces filtres.")
        st.stop()

    names_data = selected[~selected["EST_RARE"]].copy()
    available_names = sorted(names_data["PRENOM"].dropna().unique().tolist())
    name_lookup = {name.casefold(): name for name in available_names}

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Comparer des prénoms**")
    raw_names = st.sidebar.text_input(
        "Saisir jusqu'à 5 prénoms séparés par des virgules",
        value="Emma, Louise, Jade" if selected_sex == "Filles" else "Gabriel, Louis, Arthur",
        help="Les prénoms sont comparés dans la catégorie de sexe sélectionnée.",
    )
    requested_names = [part.strip() for part in raw_names.split(",") if part.strip()]
    chosen_names: list[str] = []
    for name in requested_names:
        canonical = name_lookup.get(name.casefold())
        if canonical and canonical not in chosen_names:
            chosen_names.append(canonical)
        if len(chosen_names) == 5:
            break
    missing_names = [name for name in requested_names if name.casefold() not in name_lookup]

    # Les effectifs de la catégorie rare, lorsqu'elle existe, restent dans les dénominateurs.
    year_totals = selected.groupby("ANNEE")["EFFECTIF"].sum()
    year_denominator = year_totals.to_dict()
    decade_values = sorted(((selected["ANNEE"] // 10) * 10).unique().astype(int).tolist())
    decade_labels = {
        decade: (
            f"{decade}–{min(decade + 9, year_range[1])}"
            + (" (partielle)" if decade < year_range[0] or decade + 9 > year_range[1] else "")
        )
        for decade in decade_values
    }
    selected_decade = st.sidebar.selectbox(
        "Décennie à examiner",
        options=decade_values,
        format_func=lambda value: decade_labels[value],
        index=len(decade_values) - 1,
    )

    st.caption(f"Source chargée : {source_label} · Période disponible : {min_year}–{max_year}")
    if year_range[0] < 1946:
        st.info(
            "Attention : l'INSEE signale que les données antérieures à 1946 sont moins exhaustives. "
            "Les comparaisons sur cette période doivent donc être interprétées avec prudence."
        )
    if year_range[0] < 2012:
        st.caption(
            "Périmètre géographique : les données antérieures à 2012 ne comprennent pas Mayotte. "
            "À partir de 2012, le fichier national inclut la France y compris Mayotte."
        )
    st.caption(
        "Les effectifs de la diffusion INSEE 2026 sont arrondis au multiple de 5 le plus proche. "
        "Les fréquences relatives affichées sont donc des estimations calculées à partir de ces effectifs. "
        "Les effectifs inférieurs à 3 ne sont pas diffusés pour un croisement sexe–prénom–année."
    )

    decade_data = selected[
        (selected["ANNEE"] >= selected_decade)
        & (selected["ANNEE"] <= selected_decade + 9)
    ]
    decade_names = decade_data[~decade_data["EST_RARE"]]
    top_names = (
        decade_names.groupby("PRENOM", as_index=False)["EFFECTIF"]
        .sum()
        .sort_values("EFFECTIF", ascending=False)
        .head(top_n)
    )

    if top_names.empty:
        st.warning("Aucun prénom distinct n'est disponible pour cette décennie.")
        st.stop()

    leading_name = str(top_names.iloc[0]["PRENOM"])
    leading_count = float(top_names.iloc[0]["EFFECTIF"])
    total_in_decade = float(decade_data["EFFECTIF"].sum())
    unique_names_count = int(decade_names["PRENOM"].nunique())

    st.subheader(f"La génération {decade_labels[selected_decade]} en quelques chiffres")
    metric_cols = st.columns(3)
    metric_cols[0].metric("Effectifs dans le fichier", format_integer(total_in_decade))
    metric_cols[1].metric("Prénoms distincts diffusés", format_integer(unique_names_count))
    metric_cols[2].metric("Prénom le plus attribué", leading_name, format_integer(leading_count) + " occurrences")

    st.markdown("---")
    st.subheader("1. Comment les prénoms choisis évoluent-ils ?")
    if missing_names:
        st.warning("Prénom(s) non trouvé(s) dans les données filtrées : " + ", ".join(missing_names[:5]))
    if not chosen_names:
        st.info("Saisis un ou plusieurs prénoms présents dans le fichier pour afficher leur évolution.")
    else:
        annual_names = (
            names_data[names_data["PRENOM"].isin(chosen_names)]
            .groupby(["ANNEE", "PRENOM"], as_index=False)["EFFECTIF"]
            .sum()
        )
        years = list(range(int(year_range[0]), int(year_range[1]) + 1))
        full_index = pd.MultiIndex.from_product(
            [years, chosen_names], names=["ANNEE", "PRENOM"]
        )
        # Une ligne absente peut correspondre à un effectif inférieur au seuil de diffusion (3),
        # et ne doit donc pas être transformée artificiellement en zéro.
        annual_names = (
            annual_names.set_index(["ANNEE", "PRENOM"])
            .reindex(full_index)
            .reset_index()
        )
        annual_names["TOTAL_ANNEE"] = annual_names["ANNEE"].map(year_denominator)
        annual_names["FREQ_10000"] = (
            annual_names["EFFECTIF"]
            / annual_names["TOTAL_ANNEE"].replace(0, pd.NA)
            * 10000
        )

        metric_column = "FREQ_10000" if show_relative else "EFFECTIF"
        metric_label = "Fréquence pour 10 000 prénoms enregistrés" if show_relative else "Effectif enregistré"
        palette = px.colors.qualitative.Safe
        stable_names = sorted(chosen_names)
        color_map = {name: palette[index % len(palette)] for index, name in enumerate(stable_names)}
        line_figure = px.line(
            annual_names,
            x="ANNEE",
            y=metric_column,
            color="PRENOM",
            markers=True,
            color_discrete_map=color_map,
            labels={
                "ANNEE": "Année de naissance",
                metric_column: metric_label,
                "PRENOM": "Prénom",
            },
            hover_data={"EFFECTIF": ":,.0f", "FREQ_10000": ":.2f"},
        )
        line_figure.update_traces(connectgaps=False)
        line_figure.update_layout(
            height=430,
            margin=dict(l=20, r=20, t=30, b=20),
            legend_title_text="Prénom",
            hovermode="x unified",
            plot_bgcolor="white",
            paper_bgcolor="white",
        )
        line_figure.update_xaxes(dtick=5, showgrid=False)
        line_figure.update_yaxes(rangemode="tozero", gridcolor="#E9EDF2")
        st.plotly_chart(line_figure, use_container_width=True)
        st.caption(
            "Un trou dans une courbe signifie qu'aucun effectif n'est diffusé pour ce prénom et cette année ; "
            "il peut s'agir d'un effectif inférieur au seuil de 3, et non nécessairement de zéro naissance."
        )

        # Interprétation générée à partir des valeurs filtrées : aucun chiffre n'est inventé.
        summary_lines = []
        for name in chosen_names:
            one_name = annual_names[annual_names["PRENOM"] == name].copy()
            usable = one_name.dropna(subset=[metric_column])
            if usable.empty or float(usable[metric_column].max()) <= 0:
                summary_lines.append(f"**{name} :** aucune occurrence exploitable sur la période sélectionnée.")
                continue
            peak = usable.loc[usable[metric_column].idxmax()]
            unit = " pour 10 000 prénoms enregistrés" if show_relative else " occurrences"
            summary_lines.append(
                f"**{name} :** son niveau le plus élevé sur la période sélectionnée est atteint en "
                f"**{int(peak['ANNEE'])}**, avec **{float(peak[metric_column]):.2f}{unit}**."
            )
        st.markdown("\n\n".join(summary_lines))

    st.markdown("---")
    st.subheader(f"2. Quels prénoms dominent la décennie {decade_labels[selected_decade]} ?")
    bar_data = top_names.sort_values("EFFECTIF", ascending=True)
    bar_figure = px.bar(
        bar_data,
        x="EFFECTIF",
        y="PRENOM",
        orientation="h",
        text="EFFECTIF",
        labels={"EFFECTIF": "Occurrences enregistrées sur la décennie", "PRENOM": "Prénom"},
        color_discrete_sequence=["#426B8A"],
    )
    bar_figure.update_traces(texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
    bar_figure.update_layout(
        height=max(360, 32 * len(bar_data) + 100),
        margin=dict(l=20, r=65, t=25, b=20),
        showlegend=False,
        plot_bgcolor="white",
        paper_bgcolor="white",
    )
    bar_figure.update_xaxes(rangemode="tozero", gridcolor="#E9EDF2")
    bar_figure.update_yaxes(title=None, showgrid=False)
    st.plotly_chart(bar_figure, use_container_width=True)
    st.markdown(
        f"Sur la période sélectionnée, **{leading_name}** arrive en tête avec "
        f"**{format_integer(leading_count)} occurrences** dans le fichier. "
        "Le classement porte sur les effectifs cumulés de la décennie, et non sur les personnes vivantes aujourd'hui."
    )

    st.markdown("---")
    st.subheader("3. Les prénoms les plus fréquents traversent-ils les générations ?")
    heat_top_names = (
        names_data.groupby("PRENOM")["EFFECTIF"].sum()
        .sort_values(ascending=False)
        .head(8)
        .index.tolist()
    )
    decade_frame = selected.copy()
    decade_frame["DECENNIE"] = (decade_frame["ANNEE"] // 10) * 10
    decade_totals = decade_frame.groupby("DECENNIE")["EFFECTIF"].sum()
    heat_values = (
        decade_frame[
            (~decade_frame["EST_RARE"]) & decade_frame["PRENOM"].isin(heat_top_names)
        ]
        .groupby(["PRENOM", "DECENNIE"], as_index=False)["EFFECTIF"]
        .sum()
    )
    heat_values["TOTAL_DECENNIE"] = heat_values["DECENNIE"].map(decade_totals)
    heat_values["FREQ_10000"] = heat_values["EFFECTIF"] / heat_values["TOTAL_DECENNIE"] * 10000
    heat_matrix = heat_values.pivot(index="PRENOM", columns="DECENNIE", values="FREQ_10000")
    heat_matrix = heat_matrix.reindex(index=heat_top_names)
    heat_matrix = heat_matrix.reindex(sorted(heat_matrix.columns), axis=1)

    if not heat_matrix.empty:
        heat_figure = px.imshow(
            heat_matrix,
            aspect="auto",
            color_continuous_scale="Viridis",
            labels={
                "x": "Décennie de naissance",
                "y": "Prénom",
                "color": "Fréquence\npour 10 000",
            },
        )
        heat_figure.update_layout(
            height=max(350, 45 * len(heat_matrix.index) + 130),
            margin=dict(l=20, r=20, t=25, b=35),
            plot_bgcolor="white",
            paper_bgcolor="white",
        )
        heat_figure.update_xaxes(showgrid=False)
        heat_figure.update_yaxes(showgrid=False)
        st.plotly_chart(heat_figure, use_container_width=True)
        st.caption(
            "La couleur représente la fréquence du prénom pour 10 000 prénoms enregistrés "
            "du même sexe au cours de chaque décennie. Les premières ou dernières décennies "
            "peuvent être partielles selon les filtres choisis."
        )

    st.markdown("---")
    with st.expander("Comprendre les données et leurs limites"):
        st.markdown(
            "- Les données comptent les **prénoms attribués à la naissance** : elles ne décrivent pas "
            "le nombre de personnes portant actuellement un prénom.\n"
            "- Les effectifs de la diffusion de juillet 2026 sont arrondis au multiple de 5 le plus proche.\n"
            "- Les effectifs inférieurs à 3 ne sont pas diffusés pour un croisement sexe–prénom–année : "
            "une absence de valeur ne signifie donc pas nécessairement zéro naissance.\n"
            "- Les données antérieures à 1946 sont moins exhaustives ; avant 2012, Mayotte n'est pas incluse.\n"
            "- Une hausse du nombre d'occurrences ne signifie pas toujours une hausse de popularité : "
            "la taille des générations peut varier. C'est pourquoi l'application propose aussi une "
            "fréquence relative calculée à partir des effectifs du fichier.\n"
            "- Les fréquences relatives restent des estimations, car leur numérateur et leur dénominateur "
            "proviennent d'effectifs arrondis."
        )
        st.markdown(f"Source : [INSEE – Fichier des prénoms]({INSEE_PAGE}).")

    st.caption(
        "Tableau de bord réalisé dans le cadre d'un exercice de datavisualisation. "
        "Les graphiques privilégient des comparaisons lisibles et des échelles honnêtes."
    )


if __name__ == "__main__":
    main()
