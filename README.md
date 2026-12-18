# gomezleonardo.github.io

Sitio personal generado con [Pelican](https://getpelican.com) y publicado con GitHub Pages.

## Uso local

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pelican content -o output -s pelicanconf.py --autoreload --listen
```

Abrir http://localhost:8000.

## Publicación

Cada `push` a `main` ejecuta `.github/workflows/pages.yml`, que genera el sitio con `publishconf.py` y lo publica en la rama `gh-pages`.

En GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `gh-pages` / `/ (root)`**.

## Contenido

- Artículos: `content/articles/`
- Páginas: `content/pages/`
