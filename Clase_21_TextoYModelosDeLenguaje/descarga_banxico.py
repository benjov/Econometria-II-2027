"""Descarga los comunicados de política monetaria de Banxico y arma comunicados.csv.

No hace falta correrlo: comunicados.csv ya viene incluido. Se conserva para que se
pueda verificar de dónde salen los textos y para actualizarlos.

Fuente: Banco de México, «Anuncios de las decisiones de política monetaria».
Requiere el programa pdftotext (paquete poppler). Uso:  python descarga_banxico.py
"""
import html
import re
import subprocess
import time
import unicodedata
import urllib.request

import pandas as pd

BASE = "https://www.banxico.org.mx"
LISTA = BASE + ("/publicaciones-y-prensa/anuncios-de-las-decisiones-de-politica-monetaria/"
                "anuncios-politica-monetaria-t.html")
MESES = {m: i + 1 for i, m in enumerate(
    "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}
DESDE = "2018-01-01"


def baja(url):
    pet = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (material docente)"})
    with urllib.request.urlopen(pet, timeout=40) as r:
        return r.read()


def limpia(texto):
    texto = unicodedata.normalize("NFKC", texto).replace("\x0c", "\n")
    parrafos = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", texto)]
    return "\n".join(p for p in parrafos if len(p) > 40)


def decision(titulo):
    t = titulo.lower()
    if re.search(r"disminu|reduc", t):
        return "baja"
    if re.search(r"increment|aument", t):
        return "sube"
    if re.search(r"sin cambio|mantien", t):
        return "mantiene"
    return ""


def main():
    pagina = baja(LISTA).decode("latin-1")
    patron = re.compile(r'bmdateview aria-label="(\d+) de (\w+) (\d{4})".*?'
                        r'href="([^"]+\.pdf)" aria-label="Texto completo de ([^"]+)"', re.S | re.I)
    filas = []
    for dia, mes, anio, liga, titulo in patron.findall(pagina):
        fecha = f"{anio}-{MESES[mes.lower()]:02d}-{int(dia):02d}"
        if fecha < DESDE:
            continue
        pdf = baja(BASE + liga.replace("{", "%7B").replace("}", "%7D"))
        texto = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", "-", "-"], input=pdf,
                               capture_output=True, check=True).stdout.decode("utf-8")
        titulo = html.unescape(titulo).strip()
        filas.append((fecha, decision(titulo), titulo, limpia(texto), BASE + liga))
        time.sleep(0.5)          # sin prisa: es un servidor público
    df = pd.DataFrame(filas, columns=["fecha", "decision", "titulo", "texto", "liga"])
    df = df.sort_values("fecha").drop_duplicates("liga")
    df.to_csv("comunicados.csv", index=False)
    print(len(df), "comunicados;", df.decision.value_counts().to_dict())


if __name__ == "__main__":
    main()
