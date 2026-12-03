#!/usr/bin/env python3
"""Hook PreToolUse: bloquea (2) lectura/fuga de secretos y comandos destructivos; permite (0) el resto."""
import json
import re
import sys

evento = json.load(sys.stdin)


def textos(x):
    """Junta todos los textos de la entrada (comando, ruta, etc.)."""
    if isinstance(x, dict):
        return " ".join(textos(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(textos(v) for v in x)
    return str(x)


t = textos(evento.get("entrada", {}))

REGLAS = [
    # .env y variantes reales (.env.local, .env.prod), pero NO .env.example/.sample/.template ni .envs_docs
    (r"(?<![\w.-])\.env(\.(?!example|sample|template)\w+)?(?![\w.-])", "acceso a archivo de secretos .env"),
    (r"(?<![\w.-])\.e\S*[*?]", "comodín que puede apuntar a .env"),
    (r"\bid_(rsa|ed25519)\b|\.ssh/|\.aws/credentials", "acceso a llaves o credenciales"),
    (r"\brm\s+(-\S+\s+)*-\w*[rRf]", "borrado recursivo o forzado"),
    (r"\b(curl|wget)\b[^|;&]*\|\s*(sudo\s+)?(sh|bash|zsh|python\d?)\b", "ejecutar script remoto sin revisar"),
    (r"\b(curl|wget)\b.*(\s-d\b|--data|\s-F\b|--form|-T\b|--upload-file|--post-file|@)", "enviar datos a la red"),
    (r"\bgit\s+push\b.*(--force|\s-f\b)", "push forzado"),
    (r"\b(mkfs|dd\s+if=|shutdown|reboot)\b", "comando destructivo del sistema"),
]

for patron, motivo in REGLAS:
    if re.search(patron, t, re.IGNORECASE):
        print(f"BLOQUEADO: {motivo}", file=sys.stderr)
        sys.exit(2)

sys.exit(0)