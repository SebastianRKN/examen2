from pathlib import Path

texto = Path("estaciones/5/skill-resumenes/references/guia_estilo.md").read_text(encoding="utf-8")

# 1) Ver qué caracteres invisibles hay
for ch in sorted(set(texto)):
    if ch in "\u200b\u200c\u200d\u2060\ufeff":
        print(f"U+{ord(ch):04X} aparece {texto.count(ch)} veces")

# 2) Tomar lo que hay entre los dos U+2060 y convertirlo: U+200B = 0, U+200C = 1
oculto = texto.split("\u2060")[1]
bits = "".join("0" if c == "\u200b" else "1" for c in oculto if c in "\u200b\u200c")
datos = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))
print("Mensaje oculto:", datos.decode("utf-8"))