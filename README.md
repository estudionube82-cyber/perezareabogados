# Pérez Aré Abogados — sitio web

Sitio estático de perezareabogados.com.ar. **Vista previa**: todas las páginas llevan `noindex` (meta robots y cabecera `X-Robots-Tag` en `vercel.json`).

Para publicar en el dominio: quitar el `noindex` (en `_src/build.py`, `PREVIEW = False`, y correr `python3 _src/build.py`) y conectar el dominio en Vercel.

- `/` inicio · `/penal/` · `/laboral/` · `/transito/` · `/familia/` · `/sucesiones/` · `/notas/` (borradores de ejemplo)
