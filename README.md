# Sitio web · Dr. Mauricio Padilla

Sitio estático multipágina del Dr. Mauricio Padilla (cirujano plástico certificado, Polanco, CDMX). Dominio canónico: `https://drmauriciopadilla.com`.

## Estructura
- Páginas HTML reales por ruta (`index.html`, `procedimientos/index.html`, `blefaroplastia-cdmx/index.html`, `blog/...`).
- `css/site.css` y `js/site.js`: estilos y comportamiento compartidos.
- `img/`: retratos, logotipo, casos clínicos y versiones WebP.
- `fonts/`: tipografías locales (`eina01` y `graphik`).
- `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, `favicon.ico` y `vercel.json`.

## Contenido médico
Los placeholders entre corchetes (`[NÚMERO]`, `[Rango orientativo por definir con el doctor]`, `[Tiempos por validar con el doctor]`, `[Días mínimos por validar]`, etc.) se mantienen hasta que el doctor los valide.

## Regenerar páginas
```bash
python3 scripts/build_site.py
```
