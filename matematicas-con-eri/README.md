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

1. Crea un repositorio público vacío `matematicas-con-eri` en `Algebra-Lover-N6` (sin README, licencia ni .gitignore iniciales).
2. Desde esta carpeta:

```bash
git init -b main
git add .
git commit -m "Inicializar Matemáticas con Eri"
git remote add origin https://github.com/Algebra-Lover-N6/matematicas-con-eri.git
git push -u origin main
```

3. En el repositorio abre Settings → Pages → Build and deployment → Source → GitHub Actions. Si no está activado al primer push, vuelve a ejecutar el workflow desde Actions → Publicar Matemáticas con Eri → Run workflow.
4. Comprueba que los trabajos build y deploy terminan correctamente. La dirección esperada es https://algebra-lover-n6.github.io/matematicas-con-eri/.

No se necesita token personalizado para el workflow; utiliza los permisos propios de GitHub Actions. El primer push podría fallar si el repositorio no existe o no se ha configurado la autenticación de Git.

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
- `.github/workflows/publish.yml`: compilación y publicación automática.

Documentación: https://quarto.org/docs/publishing/github-pages.html y https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
