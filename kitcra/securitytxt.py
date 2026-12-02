"""Generador y validador de security.txt según RFC 9116 (https://www.rfc-editor.org/rfc/rfc9116).
Reglas comprobadas: Contact obligatorio (1 o más; URI mailto:, https: o tel:; http: no), Expires obligatorio y único, con
fecha RFC 3339 futura y, recomendado, a menos de un año; Preferred-Languages y Expires como máximo una vez; URIs web en https;
Canonical debe coincidir con la URL donde se sirve (si se da). El archivo se sirve en /.well-known/security.txt por HTTPS."""
from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone

CAMPOS = ("Acknowledgments", "Canonical", "Contact", "Encryption", "Expires", "Hiring", "Policy", "Preferred-Languages", "CSAF")
UNICOS = ("Expires", "Preferred-Languages")
URIS = ("Acknowledgments", "Canonical", "Contact", "Encryption", "Hiring", "Policy", "CSAF")
RFC3339 = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$")


def generar(contactos: list[str], expira: datetime, idiomas: str = "en, es", canonical: str | None = None,
            politica: str | None = None, agradecimientos: str | None = None, cifrado: str | None = None) -> str:
    lineas = ["# security.txt (RFC 9116) generado por kit-cra. Revíselo antes de la fecha Expires."]
    lineas += [f"Contact: {c}" for c in contactos]
    lineas.append(f"Expires: {expira.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    for campo, valor in (("Encryption", cifrado), ("Acknowledgments", agradecimientos), ("Preferred-Languages", idiomas),
                         ("Canonical", canonical), ("Policy", politica)):
        if valor:
            lineas.append(f"{campo}: {valor}")
    return "\n".join(lineas) + "\n"


def validar(texto: str, ahora: datetime | None = None, url: str | None = None) -> dict:
    """Devuelve {'valido': bool, 'errores': [...], 'avisos': [...], 'campos': {campo: [valores]}}."""
    ahora = ahora or datetime.now(timezone.utc)
    errores, avisos, campos = [], [], {}
    firmado = texto.lstrip().startswith("-----BEGIN PGP SIGNED MESSAGE-----")
    for n, linea in enumerate(texto.splitlines(), 1):
        l = linea.strip()
        if not l or l.startswith("#") or l.startswith("-----") or (firmado and l.startswith("Hash:")):
            continue
        m = re.match(r"^([A-Za-z0-9-]+):\s*(.+)$", l)
        if not m:
            errores.append(f"línea {n}: formato inválido (se espera 'Campo: valor')")
            continue
        nombre = next((c for c in CAMPOS if c.lower() == m.group(1).lower()), m.group(1))
        campos.setdefault(nombre, []).append(m.group(2).strip())
    if not campos.get("Contact"):
        errores.append("falta Contact (obligatorio)")
    if len(campos.get("Expires", [])) != 1:
        errores.append("Expires debe aparecer exactamente una vez")
    for u in UNICOS[1:]:
        if len(campos.get(u, [])) > 1:
            errores.append(f"{u} solo puede aparecer una vez")
    for campo in URIS:
        for v in campos.get(campo, []):
            if campo == "Contact":
                if not re.match(r"^(mailto:|https://|tel:)", v):
                    errores.append(f"Contact debe ser mailto:, https:// o tel: ({v})")
            elif not v.startswith("https://") and not (campo == "Encryption" and v.startswith(("openpgp4fpr:", "dns:"))):
                errores.append(f"{campo} debe usar https:// ({v})")
    if campos.get("Expires"):
        v = campos["Expires"][0]
        if not RFC3339.match(v):
            errores.append(f"Expires no es una fecha RFC 3339 ({v})")
        else:
            exp = datetime.fromisoformat(v.replace("Z", "+00:00"))
            if exp <= ahora:
                errores.append("Expires ya pasó: el archivo se considera obsoleto")
            elif exp - ahora > timedelta(days=366):
                avisos.append("Expires a más de un año: el RFC recomienda menos de un año")
    if url and campos.get("Canonical") and url not in campos["Canonical"]:
        errores.append(f"Canonical no incluye la URL donde se sirve ({url})")
    for desconocido in sorted(set(campos) - set(CAMPOS)):
        avisos.append(f"campo no registrado en IANA: {desconocido} (se permite, se ignora)")
    return {"valido": not errores, "errores": errores, "avisos": avisos, "campos": campos}
