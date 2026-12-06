#!/usr/bin/env python3
"""Crear una publicación sin sobrescribir archivos existentes."""
import argparse
from datetime import date
from pathlib import Path
import re
import unicodedata
import json

ROOT = Path(__file__).resolve().parent

def slugify(value):
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("titulo", nargs="?")
    parser.add_argument("--tipo", choices=("nota", "reflexion", "investigacion"), default="nota")
    parser.add_argument("--categoria")
    args = parser.parse_args()
    title = (args.titulo or input("Título: ")).strip()
    slug = slugify(title)
    if not slug:
        parser.error("El título debe contener letras o números.")
    name = {"nota":"post", "reflexion":"reflexion", "investigacion":"investigacion"}[args.tipo]
    template = (ROOT / "_templates" / (name + ".qmd")).read_text(encoding="utf-8")
    template = re.sub(r'^title:.*$', lambda _: "title: " + json.dumps(title, ensure_ascii=False), template, count=1, flags=re.M)
    template = re.sub(r'^date:.*$', "date: " + date.today().isoformat(), template, count=1, flags=re.M)
    if args.categoria:
        default = {"nota":"Notas", "reflexion":"Reflexiones", "investigacion":"Investigación"}[args.tipo]
        template = re.sub(r'^categories:.*$', lambda _: "categories: " + json.dumps(list(dict.fromkeys([default,args.categoria])), ensure_ascii=False), template, count=1, flags=re.M)
    path = ROOT / "posts" / slug / "index.qmd"
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as f:
            f.write(template)
    except FileExistsError:
        parser.error(f"Ya existe {path}; no se ha sobrescrito.")
    print(f"Creado: {path}")
    print("Edita el archivo, revisa con quarto preview y quita draft: true al publicarlo.")

if __name__ == "__main__":
    main()
