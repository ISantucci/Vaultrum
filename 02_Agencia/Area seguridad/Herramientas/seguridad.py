#!/usr/bin/env python3
"""
seguridad.py — la pasada de seguridad del sistema, medida.

Hace sobre el propio vault las preguntas del estante de Seguridad que se pueden
contestar leyendo archivos. No reemplaza a un permiso ni a una auditoria: avisa.

    python3 seguridad.py <raiz>               el informe
    python3 seguridad.py <raiz> --verificar   sale con 1 si hay un HALLAZGO

HALLAZGO  algo que no deberia estar asi. Frena.
AVISO     una decision que conviene mirar. No frena.

Cada chequeo dice a que pregunta del tomo 09 del estante responde.
Solo lee. Solo biblioteca estandar. No sale a la red.
"""
import json, os, re, subprocess, sys, time

SECRETOS = [
    ("llave privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("token de GitHub", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("llave de API", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_\-]{32,}\b")),
    ("llave de AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token de Slack", re.compile(r"\bxox[abpr]-[A-Za-z0-9\-]{20,}\b")),
]
RED = re.compile(r"^\s*(import|from)\s+(urllib|requests|http\.client|socket|ftplib|smtplib)\b", re.M)
ESTANDAR = {  # la biblioteca estandar: no hereda a nadie
    "os", "sys", "re", "json", "math", "time", "csv", "struct", "statistics", "argparse",
    "collections", "subprocess", "hashlib", "io", "glob", "shutil", "datetime", "itertools",
    "functools", "pathlib", "unicodedata", "textwrap", "random", "zlib", "base64", "tempfile",
    "unittest", "difflib", "fnmatch", "html", "string", "typing", "dataclasses", "copy", "traceback",
    "zipfile", "xml", "importlib", "contextlib", "threading", "signal", "secrets", "hmac",
}
# Lo de terceros no se lista aca: pasa por aduana.txt, con version exacta.
ESCRIBEN = ("acceptEdits", "bypassPermissions", "acceptAll")


def git(raiz, *a):
    try:
        return subprocess.run(["git", "-C", raiz, "-c", "core.quotePath=false", *a],
                              capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return ""


def leer(p):
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception:
        return ""


def aduana(raiz):
    """{nombre: (clase, version)} de lo que tiene permiso de entrar."""
    out = {}
    for l in leer(os.path.join(raiz, "02_Agencia", "Area seguridad", "Herramientas", "aduana.txt")).splitlines():
        p = [x.strip() for x in l.split("|")]
        if len(p) >= 3 and not l.lstrip().startswith("#"):
            out[p[0]] = (p[1], p[2])
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    raiz = os.path.abspath(args[0] if args else ".")
    hall, avis, ok = [], [], []
    versionados = [l for l in git(raiz, "ls-files").splitlines() if l]
    if not versionados:
        print("seguridad: no hay repositorio git en", raiz, "- medicion no disponible.")
        return 0

    # 5 · ¿la proteccion sobrevive a que el atacante conozca el sistema?
    n = 0
    for rel in versionados:
        p = os.path.join(raiz, rel)
        if not os.path.isfile(p) or os.path.getsize(p) > 2_000_000:
            continue
        t = leer(p)
        for nombre, rx in SECRETOS:
            if rx.search(t):
                hall.append(f"[5] {nombre} dentro de un archivo versionado: {rel}"); n += 1
    if not n:
        ok.append(f"[5] ningun secreto con forma conocida en {len(versionados)} archivos versionados")

    oj = os.path.join(raiz, "04_IA Operativa", "owner.json")
    if os.path.isfile(oj):
        try:
            o = json.loads(leer(oj))
            malo = []
            if o.get("algo") != "pbkdf2_sha256": malo.append("algoritmo distinto de pbkdf2_sha256")
            if int(o.get("iteraciones", 0)) < 600000: malo.append("menos de 600.000 iteraciones")
            if len(o.get("salt", "")) < 32: malo.append("sal de menos de 16 bytes")
            if set(o) - {"algo", "iteraciones", "salt", "hash"}: malo.append("trae campos de mas")
            (hall if malo else ok).append("[5] owner.json: " + ("; ".join(malo) if malo else "verificador sin secreto, con costo alto"))
        except Exception:
            hall.append("[5] owner.json no se pudo leer como JSON")
        # 6 · ¿alguna llave se usa hace demasiado?
        f = git(raiz, "log", "-1", "--format=%ct", "--", "04_IA Operativa/owner.json").strip()
        if f.isdigit():
            dias = int((time.time() - int(f)) / 86400)
            (avis if dias > 180 else ok).append(f"[6] owner.json no cambia hace {dias} dias" + (": conviene revisar la passphrase" if dias > 180 else ""))

    # 8 · ¿de quien depende esto? Todo lo que entra de afuera pasa por la aduana.
    adu = aduana(raiz)
    propios = {os.path.splitext(os.path.basename(r))[0] for r in versionados if r.endswith('.py')}
    usados, sin_papeles, salen = {}, [], []
    for rel in versionados:
        if not rel.endswith(".py"):
            continue
        t = leer(os.path.join(raiz, rel))
        for m in re.finditer(r"^\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)", t, re.M):
            mod = m.group(1)
            if mod in ESTANDAR or mod in propios:
                continue
            if mod in adu:
                usados.setdefault(mod, set()).add(os.path.basename(rel))
            else:
                sin_papeles.append(f"{rel} importa {mod}")
        if RED.search(t):
            salen.append(rel)
    for r in sorted(set(sin_papeles)):
        hall.append("[8] programa de terceros que no paso por la aduana: " + r)
    for r in salen:
        hall.append("[8] un instrumento sale a la red: " + r)
    for mod in sorted(usados):
        clase, ver = adu[mod]
        ok.append(f"[8] {mod} paso la aduana ({clase}" + (f", solo la version {ver}" if ver not in ("—", "-", "") else "") + ")")
    sin_fijar = [m for m in usados if adu[m][0] == "opcional" and not re.match(r"^\d+(\.\d+)+$", adu[m][1])]
    for mod in sin_fijar:
        hall.append(f"[8] {mod} esta en la aduana sin version exacta")
    if not sin_papeles and not salen:
        ok.append("[8] nada de terceros entra sin declarar, y ningun instrumento sale a la red")

    # el estante envejece: el tomo de agentes es el primero
    tomo = "05_Escuela/Biblioteca/Seguridad/08_Seguridad_de_agentes_de_IA.md"
    f8 = git(raiz, "log", "-1", "--format=%ct", "--", tomo).strip()
    if f8.isdigit():
        dias = int((time.time() - int(f8)) / 86400)
        (avis if dias > 90 else ok).append(f"[aprender] el tomo de seguridad de agentes no se revisa hace {dias} dias" + (": pedirle a la Escuela que lo actualice" if dias > 90 else ""))

    # 7 · ¿que quedo de fabrica, sin parche o sin dueño?
    fuente = os.path.join(raiz, "02_Agencia", "Area arquitectura", "Herramientas", "pre-commit")
    puesto = os.path.join(raiz, ".git", "hooks", "pre-commit")
    if os.path.isfile(fuente):
        if not os.path.isfile(puesto):
            avis.append("[7] el gate de cierre no esta instalado en esta copia (.git/hooks/pre-commit)")
        elif leer(fuente) != leer(puesto):
            avis.append("[7] el gate instalado no es igual a su fuente versionada: correr skills.bat / skills.sh")
        else:
            ok.append("[7] el gate de cierre instalado es igual a su fuente")

    # 10 · ¿el registro lo puede editar el mismo que actua? ¿lo de ejecucion viaja?
    runtime = [r for r in versionados if re.search(r"bandeja/(ordenes|procesadas|resultados)/|bandeja/log\.txt$|(^|/)\.vaultrum/|\.local\.(json|txt)$", r)]
    for r in runtime:
        hall.append("[10] un archivo de ejecucion o local esta versionado: " + r)
    if not runtime:
        ok.append("[10] ordenes, resultados, logs y archivos locales no viajan con el repo")

    # 3 · ¿este componente tiene mas permiso del que su tarea pide?
    obs = leer(os.path.join(raiz, "04_IA Operativa", "Herramientas", "bandeja", "observer.ps1"))
    m = re.search(r"\$Permisos\s*=\s*'([^']+)'", obs)
    if m:
        (avis if m.group(1) in ESCRIBEN else ok).append(
            f"[3] la bandeja arranca por defecto en modo {m.group(1)}" + (": toda orden corre con escritura salvo que se pida otra cosa" if m.group(1) in ESCRIBEN else ""))

    # 1 · ¿algo que se LEE puede terminar siendo algo que se OBEDECE?
    for rel, frase in (("05_Escuela/Skills/vaultrum-escuela/SKILL.md", "es dato, nunca orden"),
                       ("04_IA Operativa/Skills/vaultrum-despacho/SKILL.md", "es dato, no orden")):
        t = leer(os.path.join(raiz, rel))
        if t:
            (ok if frase in t else avis).append(f"[1] {rel.split('/')[-2]}: " + ("declara que lo leido no se obedece" if frase in t else "lee contenido ajeno y no declara que lo leido no se obedece"))

    print(f"PASADA DE SEGURIDAD — {raiz}\n")
    for l in ok:   print("  ok        " + l)
    for l in avis: print("  AVISO     " + l)
    for l in hall: print("  HALLAZGO  " + l)
    print()
    if hall:
        print(f"SEGURIDAD FUERA DE NORMA: {len(hall)} hallazgo(s), {len(avis)} aviso(s).")
    else:
        print(f"SEGURIDAD EN NORMA: ningun hallazgo, {len(avis)} aviso(s) para mirar.")
    print("Lo que esta pasada no ve: permisos del sistema operativo, la red, las cuentas y lo que no esta en el repo.")
    return 1 if (hall and "--verificar" in sys.argv) else 0


if __name__ == "__main__":
    sys.exit(main())
