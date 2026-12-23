"""Sortea las oraciones de oraciones_para_validar.csv con probabilidad conocida."""
import re

import numpy as np
import pandas as pd

df = pd.read_csv("comunicados.csv")
filas = [(f, o.strip()) for f, t in zip(df.fecha, df.texto)
         for o in re.split(r"(?<=[a-záéíóú%)])\.\s+", t.replace("\n", " "))
         if re.search(r"inflaci|precio", o, re.I) and 60 < len(o) < 450]
marco = pd.DataFrame(filas, columns=["fecha", "oracion"])
rng = np.random.default_rng(2027)
elegidas = np.sort(rng.choice(len(marco), 120, replace=False))
m = marco.iloc[elegidas].copy()
m.insert(0, "id", range(1, 121))
m["pi"] = round(120 / len(marco), 5)
m["persona_1"] = m["persona_2"] = m["modelo"] = ""
m.to_csv("oraciones_para_validar.csv", index=False)
print(f"{len(marco)} oraciones en el marco; pi = {120 / len(marco):.4f}")
