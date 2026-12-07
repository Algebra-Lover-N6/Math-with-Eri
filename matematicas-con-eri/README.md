# Matemáticas con Eri

Blog matemático personal en Quarto. Identidad: crema, granate y rosado; mascota provisional en SVG. Las entradas iniciales son ejemplos editoriales para revisar antes de publicar.

## Vista previa local

Instala [Quarto](https://quarto.org/docs/download/) y Git. Desde la raíz del proyecto:

```bash
quarto check
quarto preview
```

Para compilar el sitio completo: `quarto render`.

## GitHub Pages

El sitio se publica mediante GitHub Actions desde `main`. Repositorio: https://github.com/Algebra-Lover-N6/Math-with-Eri. Página: https://algebra-lover-n6.github.io/Math-with-Eri/.

Desde la raíz del repositorio: `git pull --ff-only origin main`.

## Nueva publicación

```bash
mkdir -p posts/mi-nueva-nota
cp _templates/post.qmd posts/mi-nueva-nota/index.qmd
```

Edita el archivo con VS Code, cambia los metadatos y elimina `draft: true` al finalizar. Los artículos con categoría `Notas` u `Reflexiones` se listan también en sus páginas correspondientes. Quarto muestra las fórmulas con MathJax: `$x^2$` en línea y `$$...$$` en bloque.

```bash
quarto preview
# después de revisar:
git add .
git commit -m "Publicar nueva nota"
git push
```

El push a main dispara el workflow automático. Si añades código ejecutable Python o SageMath, deberás instalar también sus dependencias en el workflow o conservar resultados de ejecución con freeze. No se incluyen dependencias de cálculo en esta primera versión.

## Personalización

- `_quarto.yml`: menú, título y opciones.
- `styles.css`: tipografía y colores.
- `images/eri.svg`: ilustración genérica provisional, no retrato real de Eri.
- `posts/`: artículos. No incluyas archivos privados, credenciales ni material no autorizado.
- `../.github/workflows/publish.yml`: compilación y publicación automática.

Documentación: https://quarto.org/docs/publishing/github-pages.html y https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

## Herramientas matemáticas

Desde esta carpeta, ejecuta `python3 nuevo_articulo.py "Mi título" --tipo nota --categoria "Geometría algebraica"`. También existen los tipos `reflexion` e `investigacion`. Los borradores no se publican; su código fuente sí es visible si se sube al repositorio público.

Usa los entornos nativos de Quarto (`#thm-`, `#lem-`, `#def-`, `#prp-`, `#exm-`, `.proof`) y `.eri-note`. Las macros de `filters/eri-math.lua` se expanden en fórmulas Markdown, no en los bloques TikZ. Las abreviaturas `\AA` y `\PP` se reservan aquí para espacios afines y proyectivos. Cita con `@hartshorne1977` o las claves de `references.bib`.

Para TikZ local necesitas pdflatex, los paquetes correspondientes e Inkscape. El selector de tema claro/oscuro está en la navegación. Consulta `posts/escritura-matematica/index.qmd` para ejemplos.

## Publicaciones en PDF y gráficos interactivos

Los documentos de `posts/` heredan `posts/_metadata.yml`: Quarto genera HTML y PDF a partir de la misma fuente, y la versión HTML ofrece el enlace de descarga de PDF. Las páginas del menú siguen siendo HTML. Para compilar ambos formatos:

```bash
quarto render
```

Para generar solo la vista web local: `quarto preview --to html`. Para generar un PDF concreto: `quarto render posts/laboratorio-interactivo/index.qmd --to pdf`.

Si faltan paquetes TeX en Linux Mint, instala los necesarios para tu distribución de TeX. En GitHub Actions se usa TeX Live de Ubuntu con soporte de español, amsmath, TikZ, PGFPlots y fuentes Latin Modern.

Consulta `posts/laboratorio-interactivo/index.qmd` para reutilizar los ejemplos JSXGraph y Plotly. Las bibliotecas JavaScript se cargan desde CDN con versiones fijadas solamente en la publicación que las utiliza. No se requiere Python ni Jupyter. Los gráficos interactivos se colocan dentro de `::: {.content-visible when-format="html"}`; las alternativas estáticas en `::: {.content-visible when-format="pdf"}`. El PDF no contiene interactividad. Usa identificadores HTML distintos si añades varios gráficos al mismo artículo.

## Comentarios Giscus

Los comentarios se configuran únicamente para las publicaciones, con reacciones, interfaz en español, temas claro y oscuro y una discusión asociada a la ruta de cada artículo.

1. En Settings → General → Features, habilita Discussions.
2. Instala https://github.com/apps/giscus únicamente en Math-with-Eri. En https://giscus.app/es, comprueba que el repositorio es válido y que existe la categoría Announcements (tipo Announcements). Si eliges otra categoría, actualiza `_templates/giscus.yml`.
3. En Settings → Secrets and variables → Actions → Variables, crea una variable de repositorio `GISCUS_ENABLED` con el valor `true`.
4. En Actions → Publicar Matemáticas con Eri → Run workflow, ejecuta la rama main. El flujo añade la configuración de Giscus a los metadatos de las publicaciones durante la compilación y verifica que el script esté presente antes del despliegue.

La variable evita que una instalación incompleta de Giscus bloquee el sitio. Para desactivar comentarios, ponla en `false` y vuelve a ejecutar el workflow. La vista previa local no incluye comentarios por defecto. Los PDF no contienen el widget interactivo. Los comentarios requieren una cuenta de GitHub y se moderan desde Discussions.
