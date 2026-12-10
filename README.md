# Appartement Spacieux · Lourdes

Site vitrine de l'appartement de 120 m² pour groupes et familles à Aspin-en-Lavedan, aux portes de Lourdes.

- `site/` : le site publié par Netlify (pages FR, EN, ES, IT, photos, actualités).
- `site/news.json` : les articles de la rubrique « Actualités », ajoutés chaque semaine.
- `outils/build.py` : génère `en.html`, `es.html` et `it.html` à partir de `index.html` (`python3 outils/build.py site/index.html site`).
- `netlify.toml` : indique à Netlify de publier le dossier `site/`.
