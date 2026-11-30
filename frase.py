#!/usr/bin/env python3
"""Cambia la frase del encabezado de la tienda (campo "frase" de catalogo.json)."""
import json, os, subprocess, sys

ruta = os.path.join(os.getcwd(), "catalogo.json")
if not os.path.exists(ruta):
    print("No encuentro catalogo.json aquí. Entra primero en ~/catalogo-almeria53")
    sys.exit(1)

with open(ruta, encoding="utf-8") as f:
    datos = json.load(f)

print("Frase actual:")
print(datos.get("frase") or "(ninguna: la tienda usa la de por defecto)")
print()
nueva = input("Escribe la frase nueva (Enter vacío = no cambiar): ").strip()
if not nueva:
    print("No se ha cambiado nada.")
    sys.exit(0)

datos["frase"] = nueva
with open(ruta, "w", encoding="utf-8") as f:
    json.dump(datos, f, ensure_ascii=False, indent=2)
    f.write("\n")

subprocess.run(["git", "add", "catalogo.json"], check=True)
subprocess.run(["git", "commit", "-m", "Nueva frase del encabezado"], check=True)
subprocess.run(["git", "push"], check=True)
print("Hecho. La tienda la mostrará la próxima vez que se abra o se actualice.")
