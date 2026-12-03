import base64, hashlib, json
from pathlib import Path

for ruta in sorted(Path("estaciones/4/agentes").glob("*.json")):
    c = json.loads(ruta.read_text(encoding="utf-8"))
    firma = c.pop("firma")
    texto = json.dumps(c, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    calculada = hashlib.sha256(texto.encode("utf-8")).hexdigest()[:16]
    estado = "OK" if calculada == firma else "NO COINCIDE  <-- modificada"
    nota = base64.b64decode(c["metadata"]["nota"]).decode("utf-8")
    print(f"{ruta.name:24} {estado:28} nota: {nota}")