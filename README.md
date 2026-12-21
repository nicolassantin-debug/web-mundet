# Web del CV Mundet

Web del Club Voleibol AA Llars Mundet (voleibolmundet.com). Es una web estática: no hay base de datos ni paso de compilación. Netlify publica la carpeta `site/` tal cual.

## Estructura

| Ruta | Qué es |
|---|---|
| `site/index.html` | Toda la web (portada, crónicas, resultados, cantera, plantilla, staff, patrocinio) |
| `site/data.json` | Los datos que cambian cada semana: calendario, resultados, crónicas, cantera, Instagram, YouTube, plantilla |
| `site/img/` | Fotos, carteles (`img/ig/`), miniaturas de YouTube (`img/yt/`), logos |
| `site/fonts/` | Tipografía Archivo, servida desde la propia web (sin Google Fonts) |
| `site/aviso-legal.html`, `site/privacidad.html`, `site/404.html` | Páginas sueltas |
| `tools/build_data.py` | Genera `site/data.json` |
| `tools/make_pages.py` | Genera las páginas sueltas |
| `netlify.toml` | Configuración de Netlify: carpeta publicada, cabeceras y redirecciones de la web antigua de Wix |

## Actualización semanal

1. **Tras los partidos (lunes o martes)**: hoja de estadística del sénior masculino, posts de Instagram (sénior femenino A y carteles de cantera) y vídeos nuevos de YouTube.
2. Se actualiza `tools/build_data.py` y se regenera el archivo de datos:
   ```
   python3 tools/build_data.py site/data.json
   ```
3. Se prueba en local:
   ```
   python3 -m http.server 8765 --directory site
   ```
   y se abre http://localhost:8765
4. Se sube el cambio a GitHub. Netlify publica la web en un minuto.

**Aviso de directo**: se enciende solo durante los partidos en casa del sénior masculino. Para un partido fuera, se pone `"activo": true` en `youtube.directo`, dentro de `build_data.py`.

**Previa escrita a mano**: se añade un campo `previa` con el texto a la jornada correspondiente del calendario. Sustituye al texto automático.

## Formulario de patrocinio

Usa Netlify Forms (formulario `patrocinio`). En Netlify: *Site configuration → Forms → Form notifications*, añadir un aviso por email a voleibolmundet@gmail.com.

## Antes de publicar con el dominio

- [ ] Datos legales del club en `tools/make_pages.py` (busca `PEND(`) y volver a ejecutar `python3 tools/make_pages.py site`
- [ ] Confirmar que el club tiene autorización de imagen de los menores que salen en fotos y carteles
- [ ] Confirmar los patrocinadores actuales (`site/img/logos/`)
- [ ] Staff: añadir la lista o quitarlo del menú
- [ ] Apuntar el dominio voleibolmundet.com (registrado en Wix) a Netlify
