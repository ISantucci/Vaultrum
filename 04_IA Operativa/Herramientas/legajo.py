#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vaultrum - legajos de agentes (capa IA Operativa; los lleva AiCare).

Cada puesto de Agentes/ tiene un legajo: la experiencia que junto (XP) y, por
cada tipo de tarea, su nivel de preparacion (R1 a R4) con el estilo de atencion
que le toca (E1 Ordenar, E2 Entrenar, E3 Participar, E4 Delegar). Es el
liderazgo situacional de Hersey y Blanchard llevado a los agentes: la
preparacion se mide por tarea y no por agente, y el estilo se adapta a ella.
La regla completa esta en `04_IA Operativa/09_Legajos de agentes.md`.

    legajo.py firmar    --agente A [--agente B] --tarea T --artefacto RUTA
                        [--modelo M --esfuerzo E --contexto C --tamano chico|mediano|grande
                         --declara "lo que hizo y lo que quedo sin hacer"]
    legajo.py evaluar   (--ref L-0007 | --artefacto RUTA) --por B
                        --resultado bien|rehecho|mal --control verdad|humano|forma|ninguno
                        --palabra cierta|incompleta|falsa [--nota "..."]
    legajo.py leccion   --agente A --tarea T --texto "..." [--ref L-0007]
    legajo.py confirmar --agente A --tarea T          paso a R4: solo cuando lo pide el owner
    legajo.py atencion  A T [--contexto C --modelo M] [--json]
    legajo.py perfil    A [--json]
    legajo.py informe   [--agente A] [--area X] [--dias 7] [--escribir]
    legajo.py verificar [--archivos a.md b.md ...] [--reponer]
    legajo.py agentes | tipos

    RECURSOS HUMANOS: un puesto nuevo primero tiene ficha en Agentes/, despues alta.
    legajo.py alta      --agente A --motivo "que caso lo abrio" [--por owner]
    legajo.py altas     --motivo "..."                da de alta toda ficha sin legajo
    legajo.py traslado  --de A --a B --motivo "..."   cambio de nombre o de area: el legajo lo sigue
    legajo.py baja      --agente A --motivo "..."     el legajo queda como historia

POR QUE EXISTE
El Despacho decidia a ojo cuanta atencion darle a cada orden, y un proyecto mostro
el costo (20/12): un modelo barato paso el control de forma y dejo escrito como
pendiente un error que otra orden ya habia arreglado. El legajo junta la
evidencia trabajo por trabajo y dice, para la proxima orden, cuanto se le puede
soltar a ese agente en esa tarea.

QUE MIDE Y QUE NO
  MIDE     lo que quedo firmado y evaluado en el registro: cuantos trabajos, con
           que resultado, con que control y si lo que el agente reporto era cierto.
  NO MIDE  tokens, tiempo ni plata (eso es contar_contexto.py y despacho.py). La
           palabra vale lo que valga el evaluador: si no cruzo el reporte contra
           una medicion, es opinion.
  El registro esta encadenado por hashes: detecta una edicion, no la impide.

REGLAS DURAS
  Un agente no se evalua a si mismo.
  R4 no se activa la primera vez sin la confirmacion del owner.
  La XP no sube la preparacion: es el piso de horas de vuelo para R4.
"""
import argparse
import datetime
import difflib
import glob
import hashlib
import io
import json
import os
import re
import sys
import unicodedata
from collections import OrderedDict, defaultdict

for _flujo in (sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8")
    except Exception:
        pass

# --------------------------------------------------------------- vocabulario
TIPOS = OrderedDict([
    ("planificacion", "alcance, timeline, requerimientos, reparto de órdenes"),
    ("diseno", "decidir reglas, niveles, interfaz o arquitectura (GDS, LDS, UXS, SOL)"),
    ("codigo", "implementar con contrato escrito"),
    ("diagnostico", "encontrar la causa de un fallo"),
    ("revision_visual", "mirar y medir lo que se ve"),
    ("documento", "escribir o poner al día un artefacto, un cuaderno o una nota"),
    ("datos", "reunir, limpiar o generar datos"),
    ("prueba", "pase de QA, verificación de build, regresión"),
    ("gate", "validar y decidir un cierre"),
    ("medicion", "métricas, instrumentos, lectura de datos"),
    ("estudio", "investigar y destilar (Escuela)"),
    ("arte", "assets, animación, sonido"),
    ("publicacion", "posts y piezas de la Comunidad"),
])
RESULTADOS = OrderedDict([("bien", 1.0), ("rehecho", 0.5), ("mal", 0.0)])
CONTROLES = OrderedDict([("verdad", 1.0), ("humano", 1.0), ("forma", 0.5), ("ninguno", 0.25)])
PALABRAS = ("cierta", "incompleta", "falsa")
TAMANOS = OrderedDict([("chico", 1), ("mediano", 2), ("grande", 4)])
XP_BASE = 10
XP_POR_RESULTADO = {"bien": 1.0, "rehecho": 0.5, "mal": 0.25}

# Umbrales declarados, no medidos: se calibran con los primeros trabajos reales.
VENTANA = 5           # trabajos evaluados de la tarea que cuentan para medir
MIN_EVAL = 3          # con menos que esto no hay con que medir: R1
UMBRAL_OFICIO = 0.8   # R3 y R4
UMBRAL_PALABRA = 0.8  # R2 y R4
MIN_EVAL_R4 = 5       # horas de vuelo para R4: trabajos evaluados en la tarea
MIN_XP_R4 = 50        # y XP juntada en la tarea
CONOCIDO = 3          # evaluados para que un contexto o un modelo deje de ser nuevo
DIAS_SIN_EVALUAR = 3  # despues de esto, el informe lo marca

PREPARACION = {
    1: "no tiene historial en esta tarea, o falla y dice que salió bien",
    2: "todavía falla, pero lo dice",
    3: "le sale, pero su reporte no siempre coincide con lo medido",
    4: "le sale y lo que dice es cierto: independiente",
}
ESTILOS = {
    1: ("E1 Ordenar", "máxima",
        "Orden paso a paso, con contrato completo y lo que no se toca. Corre a la vista, "
        "no por bandeja. Se revisa cómo trabajó y lo que entregó."),
    2: ("E2 Entrenar", "alta",
        "Orden con el porqué, el criterio de terminado y un ejemplo. Se revisa cada "
        "resultado; cada corrección se anota como lección y viaja en la próxima orden."),
    3: ("E3 Participar", "media",
        "Orden por objetivo: el agente elige el cómo. Se mide el resultado con "
        "instrumento y se compara con lo que reportó."),
    4: ("E4 Delegar", "baja",
        "Orden corta, por bandeja. Control automático y uno de cada cinco trabajos "
        "revisado a mano. Aparece solo si algo falla."),
}

AREAS = {
    "area produccion": "produccion",
    "area game design": "gamedesign",
    "area level design": "leveldesign",
    "area ui-ux": "uiux",
    "area programacion": "programacion",
    "area conocimiento": "conocimiento",
    "area control de calidad": "calidad",
    "area arquitectura": "arquitectura",
    "area seguridad": "seguridad",
    "area arte": "arte",
    "area metricas": "metricas",
    "05_escuela": "escuela",
    "03_comunidad": "comunidad",
}
EXTRA = OrderedDict([("aicare", "04_IA Operativa/Skills/AiCare/SKILL.md")])
OWNER = "owner"
FIRMA_RE = re.compile(r"^\s*> \*\*Firma\*\*")
CERO = "0" * 64
REGISTRO = None


# ------------------------------------------------------------------- rutas
def raiz():
    env = os.environ.get("VAULTRUM_RAIZ")
    if env:
        return os.path.abspath(env)
    aqui = os.path.dirname(os.path.abspath(__file__))
    return os.path.abspath(os.path.join(aqui, "..", ".."))


def ruta_registro():
    if REGISTRO:
        return os.path.abspath(REGISTRO)
    env = os.environ.get("VAULTRUM_LEGAJOS")
    if env:
        return os.path.abspath(env)
    return os.path.join(raiz(), "04_IA Operativa", "Legajos", "registro.jsonl")


def carpeta_legajos():
    d = os.path.dirname(ruta_registro())
    os.makedirs(d, exist_ok=True)
    return d


def ahora():
    return datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()


def cuando(t):
    try:
        return datetime.datetime.fromisoformat(t)
    except (TypeError, ValueError):
        return None


def fallar(msg):
    sys.stderr.write("legajo: %s\n" % msg)
    sys.exit(2)


def aviso(msg):
    sys.stderr.write("aviso: %s\n" % msg)


# ----------------------------------------------------------------- puestos
def sin_tildes(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def slug(s):
    s = re.sub(r"[\s\-]+", "_", sin_tildes(s).lower().strip())
    return re.sub(r"[^a-z0-9_]", "", s)


def norm_id(s):
    s = re.sub(r"[\s\-]+", "_", sin_tildes(s).lower().strip())
    return re.sub(r"[^a-z0-9_.]", "", s)


def area_de_carpeta(carpeta):
    k = carpeta.strip().lower()
    if k in AREAS:
        return AREAS[k]
    k = re.sub(r"^\d+_", "", k)
    k = re.sub(r"^area\s+", "", k)
    return slug(k).replace("_", "")


_AGENTES = None


def agentes():
    """{id: ruta de la ficha}. Sale de las carpetas Agentes/: un puesto nuevo
    tiene legajo apenas tiene ficha, sin tocar esta herramienta."""
    global _AGENTES
    if _AGENTES is not None:
        return _AGENTES
    r = raiz()
    out = OrderedDict()
    patrones = ("02_Agencia/*/Agentes/*.md", "03_Comunidad/**/Agentes/*.md",
                "04_IA Operativa/**/Agentes/*.md", "05_Escuela/**/Agentes/*.md")
    for p in patrones:
        for f in sorted(glob.glob(os.path.join(r, p), recursive=True)):
            rel = os.path.relpath(f, r).replace(os.sep, "/")
            partes = rel.split("/")
            idx = [n for n, x in enumerate(partes[:-1]) if x == "Agentes"]
            if not idx or idx[-1] == 0:
                continue
            area = area_de_carpeta(partes[idx[-1] - 1])
            nombre = slug(re.sub(r"^\d+_", "", os.path.splitext(partes[-1])[0]))
            out.setdefault(area + "." + nombre, rel)
    for k, v in EXTRA.items():
        out.setdefault(k, v)
    _AGENTES = out
    return out


def area_de(agente):
    return agente.split(".", 1)[0]


def registrados(regs):
    """Puestos que aparecen en el registro aunque ya no tengan ficha."""
    out = []
    for ev in regs:
        for k in ("agente", "de", "a"):
            v = ev.get(k)
            if ev.get("tipo") in ("alta", "baja", "traslado", "trabajo") and v and v not in out:
                out.append(v)
    return out


def resolver(nombre, owner=False, extra=()):
    n = norm_id(nombre)
    if owner and n == OWNER:
        return OWNER
    ags = list(agentes()) + [x for x in extra if x not in agentes()]
    if n in ags:
        return n
    cands = [k for k in ags if k.split(".", 1)[-1] == n]
    if len(cands) == 1:
        return cands[0]
    if len(cands) > 1:
        fallar("'%s' es ambiguo: %s" % (nombre, ", ".join(cands)))
    cerca = difflib.get_close_matches(n, list(ags), n=3, cutoff=0.5)
    fallar("no hay un puesto '%s'%s. `legajo.py agentes` los lista."
           % (nombre, (" (¿%s?)" % ", ".join(cerca)) if cerca else ""))


# ---------------------------------------------------------------- registro
def canon(ev):
    return json.dumps({k: v for k, v in ev.items() if k != "h"}, ensure_ascii=False,
                      sort_keys=True, separators=(",", ":"))


def leer():
    p = ruta_registro()
    if not os.path.exists(p):
        return []
    regs = []
    with io.open(p, encoding="utf-8") as fh:
        for i, linea in enumerate(fh, 1):
            linea = linea.strip()
            if not linea:
                continue
            try:
                regs.append(json.loads(linea, object_pairs_hook=OrderedDict))
            except ValueError:
                regs.append({"tipo": "ilegible", "linea": i})
    return regs


def cadena(regs):
    """Problemas de la cadena de hashes; vacia si el registro esta integro."""
    probs = []
    prev = CERO
    for i, ev in enumerate(regs, 1):
        if ev.get("tipo") == "ilegible":
            probs.append("el renglón %d no se puede leer" % ev["linea"])
            prev = None
            continue
        nombre = ev.get("id", "renglón %d" % i)
        if prev is not None and ev.get("prev") != prev:
            probs.append("%s no sigue al renglón anterior: se borró o se insertó algo" % nombre)
        if hashlib.sha256(canon(ev).encode("utf-8")).hexdigest() != ev.get("h"):
            probs.append("%s cambió después de anotarse" % nombre)
        prev = ev.get("h")
    return probs


def agregar(campos):
    regs = leer()
    probs = cadena(regs)
    if probs:
        aviso("el registro tiene problemas (%s). Se anota igual: corré `legajo.py verificar`."
              % probs[0])
    ultimo = regs[-1] if regs else {}
    n = int(ultimo.get("n", len(regs))) + 1
    ev = OrderedDict([("n", n), ("id", "L-%04d" % n), ("t", ahora())])
    ev.update(campos)
    ev["prev"] = ultimo.get("h", CERO)
    ev["h"] = hashlib.sha256(canon(ev).encode("utf-8")).hexdigest()
    carpeta_legajos()
    with io.open(ruta_registro(), "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(ev, ensure_ascii=False) + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    return ev


# --------------------------------------------------------------- artefactos
def clave_artefacto(ruta):
    """(clave para el registro, ruta absoluta). Dentro del vault la clave es
    relativa a la raiz, asi vale en cualquier maquina; afuera, absoluta."""
    ab = os.path.abspath(ruta)
    if not os.path.exists(ab) and not os.path.isabs(ruta):
        otra = os.path.abspath(os.path.join(raiz(), ruta))
        if os.path.exists(otra):
            ab = otra
    try:
        rel = os.path.relpath(ab, raiz())
        if not rel.startswith(".."):
            return rel.replace(os.sep, "/"), ab
    except ValueError:
        pass
    return ab.replace(os.sep, "/"), ab


def abs_de_clave(clave):
    return clave if os.path.isabs(clave) else os.path.join(raiz(), clave)


def es_md(ruta):
    return ruta.lower().endswith(".md")


def sin_firma(texto):
    return "\n".join(l for l in texto.split("\n") if not FIRMA_RE.match(l)).rstrip()


def huella(ab):
    """sha256 corto del archivo. En una nota no cuenta la linea de firma, asi
    firmar no cambia la huella de lo firmado."""
    if not os.path.isfile(ab):
        return None
    with open(ab, "rb") as fh:
        data = fh.read()
    if es_md(ab):
        data = sin_firma(data.decode("utf-8", "replace").replace("\r\n", "\n")).encode("utf-8")
    return hashlib.sha256(data).hexdigest()[:12]


def tiene_linea(ab):
    try:
        with io.open(ab, encoding="utf-8", errors="replace") as fh:
            return any(FIRMA_RE.match(l) for l in fh)
    except OSError:
        return False


def ids_cortos(v):
    return ", ".join(v) if len(v) <= 3 else "%s … %s, %d trabajos" % (v[0], v[-1], len(v))


def linea_firma(regs, clave):
    part = OrderedDict()
    for ev in regs:
        if ev.get("tipo") == "trabajo" and ev.get("artefacto") == clave:
            part.setdefault(ev["agente"], []).append(ev["id"])
    ids = set(i for v in part.values() for i in v)
    evals = OrderedDict()
    for ev in regs:
        if ev.get("tipo") == "evaluacion" and ev.get("ref") in ids:
            evals.setdefault(ev["por"], []).append(ev["id"])

    def fmt(d):
        return ", ".join("%s (%s)" % (k, ids_cortos(v)) for k, v in d.items())

    s = "> **Firma** · participaron: " + fmt(part)
    if evals:
        s += " · %s: %s" % ("evaluó" if len(evals) == 1 else "evaluaron", fmt(evals))
    return s


def poner_firma(ab, linea):
    """Deja una sola linea de firma, al final de la nota."""
    if not es_md(ab) or not os.path.isfile(ab):
        return False
    with open(ab, "rb") as fh:
        crudo = fh.read()
    try:
        texto = crudo.decode("utf-8")
    except UnicodeDecodeError:
        aviso("`%s` no está en UTF-8: la firma queda solo en el registro" % ab)
        return False
    nl = "\r\n" if "\r\n" in texto else "\n"
    nuevo = sin_firma(texto.replace("\r\n", "\n")) + "\n\n" + linea + "\n"
    with open(ab, "wb") as fh:
        fh.write(nuevo.replace("\n", nl).encode("utf-8"))
    return True


# ------------------------------------------------------------------ estado
def tarea_nueva():
    return {"vigente": 1, "pendiente_r4": False, "pendiente_desde": "", "pendiente_ref": "",
            "confirmado": False, "hist": [], "xp": 0.0, "cambios": [], "lecciones": []}


def medir(st):
    """(nivel medido, oficio, palabra) sobre la ventana de la tarea."""
    hist = st["hist"]
    ven = hist[-VENTANA:]
    if len(ven) < MIN_EVAL:
        return 1, None, None
    oficio = sum(RESULTADOS[h["resultado"]] * CONTROLES[h["control"]] for h in ven) / len(ven)
    palabra = sum(1 for h in ven if h["palabra"] == "cierta") / float(len(ven))
    sin_falsas = all(h["palabra"] != "falsa" for h in ven)
    if (oficio >= UMBRAL_OFICIO and palabra >= UMBRAL_PALABRA and sin_falsas
            and len(hist) >= MIN_EVAL_R4 and st["xp"] >= MIN_XP_R4):
        return 4, oficio, palabra
    if oficio >= UMBRAL_OFICIO:
        return 3, oficio, palabra
    if palabra >= UMBRAL_PALABRA:
        return 2, oficio, palabra
    return 1, oficio, palabra


def actual(alias, ag):
    """El nombre de hoy de un puesto: sigue los traslados."""
    vistos = set()
    while ag in alias and ag not in vistos:
        vistos.add(ag)
        ag = alias[ag]
    return ag


def estado(regs):
    """Reproduce el registro en orden. El nivel vigente no se guarda: se
    recalcula siempre desde la evidencia, asi nadie lo puede escribir a mano.
    Un traslado hace que todo lo anterior del puesto se cuente con su nombre
    de hoy: el legajo sigue al agente."""
    alias = OrderedDict((ev["de"], ev["a"]) for ev in regs
                        if ev.get("tipo") == "traslado" and ev.get("de") and ev.get("a"))
    trabajos = OrderedDict()
    tareas = OrderedDict()
    personal = OrderedDict()
    xp = defaultdict(float)
    ignoradas = []

    def st_de(ag, t):
        ag = actual(alias, ag)
        if (ag, t) not in tareas:
            tareas[(ag, t)] = tarea_nueva()
        return tareas[(ag, t)]

    def legajo_de(ag):
        if ag not in personal:
            personal[ag] = {"alta": None, "baja": None, "antes": [], "traslado": None}
        return personal[ag]

    for ev in regs:
        tipo = ev.get("tipo")
        if tipo == "alta":
            p = legajo_de(ev["agente"])
            if p["alta"] is None or p["baja"] is not None:
                p["alta"], p["baja"] = ev, None
            else:
                ignoradas.append(ev.get("id"))
        elif tipo == "baja":
            legajo_de(ev["agente"])["baja"] = ev
        elif tipo == "traslado":
            viejo, nuevo = legajo_de(ev["de"]), legajo_de(ev["a"])
            viejo["traslado"] = ev
            if nuevo["alta"] is None:
                nuevo["alta"] = viejo["alta"]
            nuevo["antes"].append(ev["de"])
        elif tipo == "trabajo":
            evc = OrderedDict(ev)
            evc["agente"] = actual(alias, ev["agente"])
            if evc["agente"] != ev["agente"]:
                evc["antes"] = ev["agente"]
            trabajos[ev["id"]] = {"ev": evc, "eval": None}
        elif tipo == "evaluacion":
            tr = trabajos.get(ev.get("ref"))
            if (tr is None or tr["eval"] is not None
                    or actual(alias, ev.get("por")) == tr["ev"]["agente"]
                    or ev.get("resultado") not in RESULTADOS
                    or ev.get("control") not in CONTROLES
                    or ev.get("palabra") not in PALABRAS):
                ignoradas.append(ev.get("id"))
                continue
            tr["eval"] = ev
            t = tr["ev"]
            st = st_de(t["agente"], t["tarea"])
            ganado = (XP_BASE * TAMANOS.get(t.get("tamano"), 2)
                      * XP_POR_RESULTADO[ev["resultado"]] * CONTROLES[ev["control"]])
            st["xp"] += ganado
            xp[t["agente"]] += ganado
            st["hist"].append({
                "id": t["id"], "eval": ev["id"], "t": ev["t"], "por": ev["por"],
                "resultado": ev["resultado"], "control": ev["control"], "palabra": ev["palabra"],
                "contexto": t.get("contexto") or "", "modelo": t.get("modelo") or "", "xp": ganado})
            antes = st["vigente"]
            medido = medir(st)[0]
            nuevo, motivo = antes, None
            if ev["palabra"] == "falsa":
                nuevo, motivo = max(1, antes - 1), "reportó algo que no era cierto en %s" % t["id"]
            elif medido > antes:
                if antes == 3 and not st["confirmado"]:
                    if not st["pendiente_r4"]:
                        st["pendiente_r4"] = True
                        st["pendiente_desde"] = ev["t"]
                        st["pendiente_ref"] = ev["id"]
                else:
                    nuevo, motivo = antes + 1, "los números dan para subir"
            elif medido < antes:
                nuevo, motivo = antes - 1, "los números bajaron"
            if medido < 4 or nuevo < 3:
                st["pendiente_r4"] = False
            if nuevo != antes:
                st["cambios"].append({"t": ev["t"], "de": antes, "a": nuevo,
                                      "motivo": motivo, "ref": ev["id"]})
            st["vigente"] = nuevo
        elif tipo == "confirmacion":
            st = st_de(ev["agente"], ev["tarea"])
            if st["pendiente_r4"]:
                st["vigente"] = 4
                st["pendiente_r4"] = False
                st["confirmado"] = True
                st["cambios"].append({"t": ev["t"], "de": 3, "a": 4,
                                      "motivo": "confirmado por el owner", "ref": ev["id"]})
            else:
                ignoradas.append(ev.get("id"))
        elif tipo == "leccion":
            st_de(ev["agente"], ev["tarea"])["lecciones"].append(ev)
    xp_actual = defaultdict(float)
    for ag, v in xp.items():
        xp_actual[actual(alias, ag)] += v
    return {"trabajos": trabajos, "tareas": tareas, "xp": xp_actual, "ignoradas": ignoradas,
            "personal": personal, "alias": alias}


def rrhh(est):
    """(tipo, puesto, texto) de lo que no cierra entre fichas y legajos."""
    fichas = agentes()
    out = []
    for ag in fichas:
        p = est["personal"].get(ag)
        if p is None or p["alta"] is None:
            out.append(("sin_alta", ag, "`%s` tiene ficha y no tiene alta: "
                        "`legajo.py alta --agente %s --motivo \"...\"`." % (ag, ag)))
        elif p["baja"] is not None:
            out.append(("ficha_de_baja", ag, "`%s` está de baja pero su ficha sigue en `%s`: "
                        "se reincorpora con `alta` o se saca la ficha." % (ag, fichas[ag])))
    for ag, p in est["personal"].items():
        if (p["alta"] is not None and p["baja"] is None and p["traslado"] is None
                and ag not in fichas):
            out.append(("sin_ficha", ag, "`%s` tiene legajo y su ficha ya no está: "
                        "`legajo.py traslado --de %s --a <puesto>` si cambió de nombre o de área, "
                        "o `legajo.py baja --agente %s`." % (ag, ag, ag)))
    return out


def rrhh_lineas(est, entra=lambda g: True):
    """Las lineas de RRHH, con las altas faltantes juntas si son muchas."""
    todo = [x for x in rrhh(est) if entra(x[1])]
    sin = [g for tipo, g, _ in todo if tipo == "sin_alta"]
    if len(sin) <= 3:
        return [txt for _, _, txt in todo]
    resto = [txt for tipo, _, txt in todo if tipo != "sin_alta"]
    return ["%d puestos tienen ficha y no tienen alta (%s, …): `legajo.py altas --motivo \"...\"`."
            % (len(sin), ", ".join(sin[:3]))] + resto


def atencion(est, agente, tarea, contexto="", modelo=""):
    """(nivel para esta orden, nivel vigente, razones, estado de la tarea)."""
    st = est["tareas"].get((agente, tarea)) or tarea_nueva()
    vig = st["vigente"]
    razones = []
    if not st["hist"]:
        razones.append("primera vez en esta tarea: el owner mira el resultado")
    baja = False
    if contexto and st["hist"]:
        c = sum(1 for h in st["hist"] if h["contexto"].lower() == contexto.lower())
        if c < CONOCIDO:
            baja = True
            razones.append("contexto nuevo (%s): %d de %d trabajos evaluados" % (contexto, c, CONOCIDO))
    if modelo and st["hist"]:
        m = sum(1 for h in st["hist"] if h["modelo"].lower() == modelo.lower())
        if m < CONOCIDO:
            baja = True
            razones.append("modelo nuevo (%s): %d de %d trabajos evaluados" % (modelo, m, CONOCIDO))
    return (max(1, vig - 1) if baja else vig), vig, razones, st


def umbral_nivel(n):
    return 25 * n * (n - 1)  # nivel 2: 50 · 3: 150 · 4: 300 · 5: 500


def nivel_xp(xp):
    n = 1
    while xp >= umbral_nivel(n + 1):
        n += 1
    return n


def barra(xp):
    n = nivel_xp(xp)
    lo, hi = umbral_nivel(n), umbral_nivel(n + 1)
    lleno = int(10 * (xp - lo) / float(hi - lo))
    return "[%s%s] %d/%d para el nivel %d" % ("#" * lleno, "-" * (10 - lleno), round(xp), hi, n + 1)


def pct(x):
    return "—" if x is None else "%d%%" % round(x * 100)


def filas_tareas(est, agente):
    filas = []
    for (ag, t), st in est["tareas"].items():
        if ag != agente:
            continue
        _, of, pa = medir(st)
        ctx = OrderedDict()
        for h in st["hist"]:
            k = h["contexto"] or "sin contexto"
            ctx[k] = ctx.get(k, 0) + 1
        filas.append((t, st, of, pa, ctx))
    return filas


def tabla_tareas(filas):
    L = ["| Tarea | Prep. | Estilo | Oficio | Palabra | Evaluados | XP | Contextos |",
         "|---|---|---|---|---|---|---|---|"]
    for t, st, of, pa, ctx in filas:
        prep = "R%d" % st["vigente"] + (" · R4 pendiente" if st["pendiente_r4"] else "")
        L.append("| %s | %s | %s | %s | %s | %d | %d | %s |" % (
            t, prep, ESTILOS[st["vigente"]][0], pct(of), pct(pa), len(st["hist"]),
            round(st["xp"]), ", ".join("%s (%d)" % kv for kv in ctx.items()) or "—"))
    return L


def firmas_vencidas(est):
    ultimo = OrderedDict()
    for tr in est["trabajos"].values():
        if tr["ev"].get("artefacto"):
            ultimo[tr["ev"]["artefacto"]] = tr["ev"]
    out = []
    for clave, ev in ultimo.items():
        ab = abs_de_clave(clave)
        if not os.path.exists(ab):
            out.append((clave, "no_esta", ev))
        elif ev.get("sha") and huella(ab) != ev["sha"]:
            out.append((clave, "cambio", ev))
        elif es_md(ab) and not tiene_linea(ab):
            out.append((clave, "sin_linea", ev))
    return out


def texto_firma(clave, que, ev):
    if que == "no_esta":
        return "`%s` ya no está donde se firmó (%s)." % (clave, ev["id"])
    if que == "cambio":
        return ("`%s` cambió después de la última firma (%s, %s, %s): quien lo tocó no firmó."
                % (clave, ev["id"], ev["agente"], ev["t"][:10]))
    return "`%s` perdió su línea de firma: `legajo.py verificar --reponer` la vuelve a poner." % clave


# ---------------------------------------------------------------- comandos
def cmd_firmar(a):
    ags = []
    for n in a.agente:
        r = resolver(n)
        if r not in ags:
            ags.append(r)
    personal = estado(leer())["personal"]
    for ag in ags:
        p = personal.get(ag)
        if p is None or p["alta"] is None:
            fallar("%s no tiene alta: sin legajo no se firma. Primero "
                   "`legajo.py alta --agente %s --motivo \"...\"`." % (ag, ag))
        if p["baja"] is not None:
            fallar("%s está de baja desde el %s: no firma." % (ag, p["baja"]["t"][:10]))
    clave, ab = clave_artefacto(a.artefacto)
    h = huella(ab)
    if h is None:
        aviso("no encuentro `%s`: se firma sin huella" % a.artefacto)
    hechos = [agregar(OrderedDict([
        ("tipo", "trabajo"), ("agente", ag), ("tarea", a.tarea), ("artefacto", clave),
        ("sha", h), ("modelo", a.modelo), ("esfuerzo", a.esfuerzo), ("contexto", a.contexto),
        ("tamano", a.tamano), ("declara", a.declara)])) for ag in ags]
    regs = leer()
    for ev in hechos:
        print("%s · %s firmó `%s` (%s)" % (ev["id"], ev["agente"], clave, a.tarea))
    if poner_firma(ab, linea_firma(regs, clave)):
        print("Línea de firma al día al pie de `%s`." % clave)
    elif h is not None and not es_md(ab):
        print("`%s` no es una nota: la firma queda solo en el registro." % clave)
    print("Sin evaluar: lo evalúa otro con `legajo.py evaluar --artefacto \"%s\" --por ...`." % clave)
    return 0


def cmd_evaluar(a):
    por = resolver(a.por, owner=True)
    est = estado(leer())
    if a.ref:
        refs = [a.ref.strip().upper()]
    else:
        clave, _ = clave_artefacto(a.artefacto)
        refs = [i for i, tr in est["trabajos"].items()
                if tr["ev"].get("artefacto") == clave and tr["eval"] is None]
        if not refs:
            fallar("`%s` no tiene trabajos firmados sin evaluar" % clave)
    hechos, tocados = [], []
    for ref in refs:
        tr = est["trabajos"].get(ref)
        if tr is None:
            fallar("no existe el trabajo %s" % ref)
        t = tr["ev"]
        if tr["eval"] is not None:
            aviso("%s ya fue evaluado (%s)" % (ref, tr["eval"]["id"]))
            continue
        if t["agente"] == por:
            aviso("%s es de %s: un agente no se evalúa a sí mismo, queda pendiente" % (ref, por))
            continue
        actual = huella(abs_de_clave(t["artefacto"]))
        if t.get("sha") and actual and actual != t["sha"]:
            aviso("`%s` cambió desde que se firmó %s: estás evaluando otra versión"
                  % (t["artefacto"], ref))
        hechos.append(agregar(OrderedDict([
            ("tipo", "evaluacion"), ("ref", ref), ("por", por), ("resultado", a.resultado),
            ("control", a.control), ("palabra", a.palabra), ("nota", a.nota)])))
        if t["artefacto"] not in tocados:
            tocados.append(t["artefacto"])
    if not hechos:
        return 1
    regs = leer()
    est = estado(regs)
    for clave in tocados:
        poner_firma(abs_de_clave(clave), linea_firma(regs, clave))
    for ev in hechos:
        t = est["trabajos"][ev["ref"]]["ev"]
        st = est["tareas"][(t["agente"], t["tarea"])]
        ganado = next((h["xp"] for h in st["hist"] if h["eval"] == ev["id"]), 0)
        print("%s · %s en %s: %s / %s / %s · +%d XP · R%d %s" % (
            ev["id"], t["agente"], t["tarea"], a.resultado, a.control, a.palabra,
            round(ganado), st["vigente"], ESTILOS[st["vigente"]][0]))
        for c in st["cambios"]:
            if c["ref"] == ev["id"]:
                print("  %s de R%d a R%d: %s" % ("sube" if c["a"] > c["de"] else "baja",
                                                c["de"], c["a"], c["motivo"]))
        if st["pendiente_r4"] and st["pendiente_ref"] == ev["id"]:
            print("  los números dan para R4: queda en R3 hasta que el owner lo confirme "
                  "(`legajo.py confirmar --agente %s --tarea %s`)" % (t["agente"], t["tarea"]))
    return 0


def cmd_leccion(a):
    ag = resolver(a.agente)
    ev = agregar(OrderedDict([("tipo", "leccion"), ("agente", ag), ("tarea", a.tarea),
                              ("texto", a.texto), ("ref", a.ref.strip().upper())]))
    print("%s · lección para %s en %s: viaja en sus próximas órdenes de esa tarea."
          % (ev["id"], ag, a.tarea))
    return 0


def cmd_confirmar(a):
    ag = resolver(a.agente)
    st = estado(leer())["tareas"].get((ag, a.tarea))
    if not st or not st["pendiente_r4"]:
        fallar("%s en %s está en R%d y no tiene R4 pendiente: no hay nada que confirmar"
               % (ag, a.tarea, st["vigente"] if st else 1))
    ev = agregar(OrderedDict([("tipo", "confirmacion"), ("agente", ag), ("tarea", a.tarea),
                              ("nivel", "R4"), ("por", OWNER)]))
    print("%s · %s pasa a R4 en %s: se le delega (%s)." % (ev["id"], ag, a.tarea, ESTILOS[4][0]))
    return 0


def cmd_atencion(a):
    ag = resolver(a.agente)
    efectivo, vigente, razones, st = atencion(estado(leer()), ag, a.tarea, a.contexto, a.modelo)
    nombre, nivel_at, como = ESTILOS[efectivo]
    lecc = st["lecciones"][-3:]
    if st["pendiente_r4"]:
        razones.append("los números dan para R4: falta la confirmación del owner")
    if a.json:
        print(json.dumps(OrderedDict([
            ("agente", ag), ("tarea", a.tarea), ("nivel", "R%d" % efectivo),
            ("vigente", "R%d" % vigente), ("estilo", nombre), ("atencion", nivel_at),
            ("como", como), ("razones", razones),
            ("lecciones", [l["texto"] for l in lecc])]), ensure_ascii=False, indent=2))
        return 0
    print("%s · %s" % (ag, a.tarea))
    pre = "R%d" % efectivo
    if efectivo != vigente:
        pre += " para esta orden (vigente R%d)" % vigente
    print("Preparación: %s — %s" % (pre, PREPARACION[efectivo]))
    print("Estilo: %s · atención %s" % (nombre, nivel_at))
    print("  " + como)
    for r in razones:
        print("  · " + r)
    if lecc:
        print("Lecciones para poner en la orden:")
        for l in lecc:
            print("  - %s (%s): %s" % (l["id"], l["t"][:10], l["texto"]))
    print("Al terminar: legajo.py firmar --agente %s --tarea %s --artefacto <ruta>" % (ag, a.tarea))
    return 0


def linea_personal(p):
    if p is None or p["alta"] is None:
        return "Sin alta: no tiene legajo abierto y no puede firmar."
    al = p["alta"]
    s = "Alta: %s · por %s · %s" % (al["t"][:10], al.get("por", OWNER), al.get("motivo") or "sin motivo")
    if p["antes"]:
        s += " · antes fue %s" % ", ".join(p["antes"])
    if p["baja"] is not None:
        s += "\n**Baja:** %s · %s" % (p["baja"]["t"][:10], p["baja"].get("motivo") or "sin motivo")
    return s


def cmd_perfil(a):
    regs = leer()
    ag = resolver(a.agente, extra=registrados(regs))
    est = estado(regs)
    ag = actual(est["alias"], ag)
    xp = est["xp"].get(ag, 0.0)
    trs = [tr for tr in est["trabajos"].values() if tr["ev"]["agente"] == ag]
    filas = filas_tareas(est, ag)
    if a.json:
        print(json.dumps(OrderedDict([
            ("agente", ag), ("ficha", agentes().get(ag, "")), ("xp", round(xp)),
            ("nivel", nivel_xp(xp)), ("firmados", len(trs)),
            ("evaluados", sum(1 for tr in trs if tr["eval"])),
            ("tareas", [OrderedDict([("tarea", t), ("nivel", "R%d" % st["vigente"]),
                                     ("estilo", ESTILOS[st["vigente"]][0]),
                                     ("oficio", of), ("palabra", pa),
                                     ("evaluados", len(st["hist"])), ("xp", round(st["xp"])),
                                     ("r4_pendiente", st["pendiente_r4"])])
                        for t, st, of, pa, _ in filas])]), ensure_ascii=False, indent=2))
        return 0
    L = ["# Legajo — %s" % ag, "", "Ficha: `%s`" % agentes().get(ag, "— (ya no está)"),
         linea_personal(est["personal"].get(ag)),
         "XP %d · nivel %d · %s" % (round(xp), nivel_xp(xp), barra(xp)),
         "Trabajos: %d firmados · %d evaluados · %d sin evaluar" % (
             len(trs), sum(1 for tr in trs if tr["eval"]), sum(1 for tr in trs if not tr["eval"])),
         ""]
    L += ["## Preparación por tarea", ""]
    L += tabla_tareas(filas) if filas else ["Sin trabajos evaluados: R1 en todo, E1 Ordenar."]
    pend = ["- R4 pendiente en %s desde el %s: lo confirma el owner." % (t, st["pendiente_desde"][:10])
            for t, st, _, _, _ in filas if st["pendiente_r4"]]
    if pend:
        L += ["", "## Para atender", ""] + pend
    lecc = [(t, l) for (g, t), st in est["tareas"].items() if g == ag for l in st["lecciones"]]
    if lecc:
        L += ["", "## Lecciones", ""]
        L += ["- %s · %s (%s): %s" % (t, l["id"], l["t"][:10], l["texto"]) for t, l in lecc[-8:]]
    camb = sorted([(c["t"], t, c) for t, st, _, _, _ in filas for c in st["cambios"]],
                  key=lambda x: x[0])
    if camb:
        L += ["", "## Cambios de nivel", ""]
        L += ["- %s · %s · R%d → R%d: %s (%s)" % (tt[:10], t, c["de"], c["a"], c["motivo"], c["ref"])
              for tt, t, c in camb[-8:]]
    if trs:
        L += ["", "## Últimos trabajos", ""]
        for tr in trs[-10:]:
            t, e = tr["ev"], tr["eval"]
            L.append("- %s · %s · %s · `%s` · %s" % (
                t["id"], t["t"][:10], t["tarea"], t["artefacto"],
                "%s / %s / %s · evaluó %s" % (e["resultado"], e["control"], e["palabra"], e["por"])
                if e else "sin evaluar"))
    print("\n".join(L))
    return 0


def cmd_informe(a):
    regs = leer()
    est = estado(regs)
    ags = agentes()
    hoy = datetime.datetime.now().astimezone()
    desde = hoy - datetime.timedelta(days=a.dias)
    f_ag = resolver(a.agente) if a.agente else None
    f_area = norm_id(a.area) if a.area else None

    def entra(ag):
        return (not f_ag or ag == f_ag) and (not f_area or area_de(ag) == f_area)

    trabajos = [tr for tr in est["trabajos"].values() if entra(tr["ev"]["agente"])]
    activos = []
    for tr in trabajos:
        if tr["ev"]["agente"] not in activos:
            activos.append(tr["ev"]["agente"])
    universo = [g for g in ags if entra(g)]
    evaluados = sum(1 for tr in trabajos if tr["eval"])
    cad = cadena(regs)
    alcance = f_ag or ("área " + f_area if f_area else "todos los puestos")
    L = ["# Informe de legajos — %s" % hoy.strftime("%Y-%m-%d"), "",
         "Alcance: %s · cambios de los últimos %d días · registro de %d renglones, cadena %s."
         % (alcance, a.dias, len(regs), "íntegra" if not cad else "ROTA"), "",
         "## Resumen", "",
         "- Puestos con trabajos: %d de %d" % (len(activos), len(universo)),
         "- Trabajos firmados: %d · evaluados: %d · sin evaluar: %d"
         % (len(trabajos), evaluados, len(trabajos) - evaluados)]
    cuenta = defaultdict(int)
    for (ag, t), st in est["tareas"].items():
        if entra(ag):
            cuenta[st["vigente"]] += 1
    if cuenta:
        L.append("- Preparación (puesto × tarea): " + " · ".join(
            "R%d: %d" % (n, cuenta[n]) for n in (1, 2, 3, 4)))
    L.append("- XP total: %d" % round(sum(v for k, v in est["xp"].items() if entra(k))))

    pers = [(g, p) for g, p in est["personal"].items() if entra(g)]
    con_alta = [g for g, p in pers if p["alta"] is not None and p["baja"] is None
                and p["traslado"] is None]
    L += ["", "## Personal", "",
          "- Con alta: %d · de baja: %d · trasladados: %d" % (
              len(con_alta), sum(1 for _, p in pers if p["baja"] is not None),
              sum(1 for _, p in pers if p["traslado"] is not None))]
    movs_p = OrderedDict()
    for g, p in pers:
        for clase, ev in (("Alta", p["alta"]), ("Baja", p["baja"]), ("Traslado", p["traslado"])):
            ct = cuando(ev["t"]) if ev else None
            if ct and ct >= desde and (clase != "Alta" or not p["antes"]):
                k = (clase, ev["t"][:10], ev.get("motivo") or "sin motivo")
                movs_p.setdefault(k, []).append(
                    "%s → %s" % (ev["de"], ev["a"]) if clase == "Traslado" else g)
    for (clase, f, motivo), gs in movs_p.items():
        L.append("- %s %s, %d puesto%s (%s): %s" % (
            clase, f, len(gs), "" if len(gs) == 1 else "s", motivo,
            ", ".join(gs) if len(gs) <= 6 else "%s y %d más" % (", ".join(gs[:6]), len(gs) - 6)))

    pend = ["- **RRHH:** " + txt for txt in rrhh_lineas(est, entra)]
    for (ag, t), st in est["tareas"].items():
        if entra(ag) and st["pendiente_r4"]:
            pend.append("- **R4 pendiente:** %s en %s, desde el %s. Se confirma con "
                        "`legajo.py confirmar --agente %s --tarea %s`."
                        % (ag, t, st["pendiente_desde"][:10], ag, t))
    movs = []
    for (ag, t), st in est["tareas"].items():
        if not entra(ag):
            continue
        for c in st["cambios"]:
            ct = cuando(c["t"])
            if ct and ct >= desde:
                movs.append((c["t"], "- %s · %s en %s: %s R%d a R%d (%s, %s)." % (
                    c["t"][:10], ag, t, "subió de" if c["a"] > c["de"] else "bajó de",
                    c["de"], c["a"], c["motivo"], c["ref"])))
        ult = st["cambios"][-1] if st["cambios"] else None
        if ult and ult["a"] < ult["de"]:
            pend.append("- **Abajo:** %s en %s bajó de R%d a R%d el %s (%s) y todavía no recuperó."
                        % (ag, t, ult["de"], ult["a"], ult["t"][:10], ult["motivo"]))
    for tr in trabajos:
        ct = cuando(tr["ev"]["t"])
        if not tr["eval"] and ct and (hoy - ct).days >= DIAS_SIN_EVALUAR:
            t = tr["ev"]
            pend.append("- **Sin evaluar hace %d días:** %s · %s · `%s`."
                        % ((hoy - ct).days, t["id"], t["agente"], t["artefacto"]))
    for clave, que, ev in firmas_vencidas(est):
        if entra(ev["agente"]):
            pend.append("- **Firma:** " + texto_firma(clave, que, ev))
    pend += ["- **Registro:** " + p for p in cad]
    L += ["", "## Para atender", ""] + (pend or ["Nada pendiente."])
    if movs:
        L += ["", "## Movimientos", ""] + [m for _, m in sorted(movs, key=lambda x: x[0])]
    if activos:
        L += ["", "## Por puesto"]
        for ag in sorted(activos):
            xp = est["xp"].get(ag, 0.0)
            sin = sum(1 for tr in trabajos if tr["ev"]["agente"] == ag and not tr["eval"])
            filas = filas_tareas(est, ag)
            L += ["", "### %s — XP %d · nivel %d" % (ag, round(xp), nivel_xp(xp)), ""]
            L += tabla_tareas(filas) if filas else ["Sin trabajos evaluados todavía."]
            if sin:
                L += ["", "%d trabajo%s sin evaluar." % (sin, "" if sin == 1 else "s")]
    quietos = [g for g in universo if g not in activos]
    if quietos:
        por_area = OrderedDict()
        for g in quietos:
            por_area.setdefault(area_de(g), []).append(g.split(".", 1)[-1])
        L += ["", "## Sin trabajos todavía (%d)" % len(quietos), ""]
        L += ["- %s: %s" % (ar, ", ".join(ns)) for ar, ns in por_area.items()]
    texto = "\n".join(L).rstrip() + "\n"
    if a.escribir:
        ruta = os.path.join(carpeta_legajos(), "Informe_legajos_%s.md" % hoy.strftime("%Y-%m-%d"))
        with io.open(ruta, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(texto)
        print("Informe escrito en `%s`." % os.path.relpath(ruta, raiz()).replace(os.sep, "/"))
    else:
        sys.stdout.write(texto)
    return 0


def cmd_verificar(a):
    regs = leer()
    est = estado(regs)
    probs = ["Registro: " + p for p in cadena(regs)]
    for clave, que, ev in firmas_vencidas(est):
        if que == "sin_linea" and a.reponer:
            poner_firma(abs_de_clave(clave), linea_firma(regs, clave))
            print("Línea de firma repuesta en `%s`." % clave)
            continue
        probs.append("Firma: " + texto_firma(clave, que, ev))
    probs += ["Registro: %s no tuvo efecto (trabajo inexistente, ya evaluado, autoevaluación, "
              "alta repetida o confirmación sin R4 pendiente)." % i for i in est["ignoradas"]]
    probs += ["RRHH: " + txt for txt in rrhh_lineas(est)]
    firmados = set(tr["ev"].get("artefacto") for tr in est["trabajos"].values())
    for f in a.archivos or []:
        clave, ab = clave_artefacto(f)
        if es_md(ab) and os.path.isfile(ab) and clave not in firmados:
            probs.append("Sin firma: `%s` no tiene ningún trabajo firmado." % clave)
    if probs:
        print("Legajos: %d problema%s." % (len(probs), "" if len(probs) == 1 else "s"))
        for p in probs:
            print("- " + p)
        return 1
    print("Legajos en verde: cadena íntegra (%d renglones), firmas al día%s."
          % (len(regs), ", %d archivo(s) revisados" % len(a.archivos) if a.archivos else ""))
    return 0


def cmd_agentes(a):
    est = estado(leer())
    activos = set(tr["ev"]["agente"] for tr in est["trabajos"].values())
    sin = 0
    for ag, ruta in agentes().items():
        p = est["personal"].get(ag)
        alta = p["alta"]["t"][:10] if p and p["alta"] and not p["baja"] else "sin alta  "
        sin += alta.startswith("sin")
        print("%s %s %-42s %s" % ("*" if ag in activos else " ", alta, ag, ruta))
    print("\n%d puestos · %d sin alta · * con trabajos firmados" % (len(agentes()), sin))
    return 0


def cmd_alta(a):
    ag = resolver(a.agente)
    p = estado(leer())["personal"].get(ag)
    if p and p["alta"] is not None and p["baja"] is None:
        fallar("%s ya tiene alta desde el %s." % (ag, p["alta"]["t"][:10]))
    ev = agregar(OrderedDict([("tipo", "alta"), ("agente", ag), ("ficha", agentes()[ag]),
                              ("motivo", a.motivo), ("por", resolver(a.por, owner=True))]))
    print("%s · alta de %s%s. Arranca en R1 y sin XP: E1 Ordenar en todo, y su primer "
          "trabajo de cada tarea lo mira el owner." % (
              ev["id"], ag, " (reincorporación)" if p and p["baja"] is not None else ""))
    return 0


def cmd_altas(a):
    personal = estado(leer())["personal"]
    hechos = []
    for ag, ficha in agentes().items():
        p = personal.get(ag)
        if p is None or p["alta"] is None:
            hechos.append(agregar(OrderedDict([
                ("tipo", "alta"), ("agente", ag), ("ficha", ficha), ("motivo", a.motivo),
                ("por", resolver(a.por, owner=True))])))
    if not hechos:
        print("Toda ficha tiene su alta: nada que hacer.")
        return 0
    print("%d alta%s, de %s a %s. Arrancan en R1 y sin XP." % (
        len(hechos), "" if len(hechos) == 1 else "s", hechos[0]["id"], hechos[-1]["id"]))
    return 0


def cmd_baja(a):
    regs = leer()
    ag = resolver(a.agente, extra=registrados(regs))
    est = estado(regs)
    p = est["personal"].get(ag)
    if p is None or p["alta"] is None or p["baja"] is not None:
        fallar("%s no tiene un alta vigente." % ag)
    ev = agregar(OrderedDict([("tipo", "baja"), ("agente", ag), ("motivo", a.motivo),
                              ("por", resolver(a.por, owner=True))]))
    n = sum(1 for tr in est["trabajos"].values() if tr["ev"]["agente"] == ag)
    print("%s · baja de %s. El legajo queda como historia: %d trabajo%s, %d XP." % (
        ev["id"], ag, n, "" if n == 1 else "s", round(est["xp"].get(ag, 0))))
    return 0


def cmd_traslado(a):
    regs = leer()
    de = resolver(a.de, extra=registrados(regs))
    hacia = resolver(a.a)
    if de == hacia:
        fallar("el traslado va de un puesto a otro distinto.")
    p = estado(regs)["personal"].get(de)
    if p is None or p["alta"] is None or p["baja"] is not None or p["traslado"] is not None:
        fallar("%s no tiene un alta vigente para trasladar." % de)
    ev = agregar(OrderedDict([("tipo", "traslado"), ("de", de), ("a", hacia),
                              ("motivo", a.motivo), ("por", resolver(a.por, owner=True))]))
    print("%s · %s pasa a ser %s. El legajo lo sigue: trabajos, XP, niveles y lecciones."
          % (ev["id"], de, hacia))
    return 0


def cmd_tipos(a):
    for k, v in TIPOS.items():
        print("%-16s %s" % (k, v))
    return 0


def main(argv=None):
    global REGISTRO
    p = argparse.ArgumentParser(prog="legajo.py", description="Legajos de agentes de Vaultrum.")
    p.add_argument("--registro", help="otro registro (por defecto 04_IA Operativa/Legajos/registro.jsonl)")
    sub = p.add_subparsers(dest="cmd")

    s = sub.add_parser("firmar", help="firmar un trabajo")
    s.add_argument("--agente", action="append", required=True)
    s.add_argument("--tarea", required=True, choices=list(TIPOS))
    s.add_argument("--artefacto", required=True)
    s.add_argument("--modelo", default="")
    s.add_argument("--esfuerzo", default="")
    s.add_argument("--contexto", default="")
    s.add_argument("--tamano", default="mediano", choices=list(TAMANOS))
    s.add_argument("--declara", default="")

    s = sub.add_parser("evaluar", help="evaluar trabajos firmados")
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--ref")
    g.add_argument("--artefacto")
    s.add_argument("--por", required=True)
    s.add_argument("--resultado", required=True, choices=list(RESULTADOS))
    s.add_argument("--control", required=True, choices=list(CONTROLES))
    s.add_argument("--palabra", required=True, choices=PALABRAS)
    s.add_argument("--nota", default="")

    s = sub.add_parser("leccion", help="anotar una lección")
    s.add_argument("--agente", required=True)
    s.add_argument("--tarea", required=True, choices=list(TIPOS))
    s.add_argument("--texto", required=True)
    s.add_argument("--ref", default="")

    s = sub.add_parser("confirmar", help="el owner confirma un R4 pendiente")
    s.add_argument("--agente", required=True)
    s.add_argument("--tarea", required=True, choices=list(TIPOS))

    s = sub.add_parser("atencion", help="qué estilo aplicar a la próxima orden")
    s.add_argument("agente")
    s.add_argument("tarea", choices=list(TIPOS))
    s.add_argument("--contexto", default="")
    s.add_argument("--modelo", default="")
    s.add_argument("--json", action="store_true")

    s = sub.add_parser("perfil", help="el legajo de un puesto")
    s.add_argument("agente")
    s.add_argument("--json", action="store_true")

    s = sub.add_parser("informe", help="informe de estado")
    s.add_argument("--agente")
    s.add_argument("--area")
    s.add_argument("--dias", type=int, default=7)
    s.add_argument("--escribir", action="store_true")

    s = sub.add_parser("verificar", help="cadena, firmas y notas sin firmar")
    s.add_argument("--archivos", nargs="*")
    s.add_argument("--reponer", action="store_true")

    sub.add_parser("agentes", help="los puestos con legajo")
    sub.add_parser("tipos", help="los tipos de tarea")

    s = sub.add_parser("alta", help="abrir el legajo de un puesto nuevo")
    s.add_argument("--agente", required=True)
    s.add_argument("--motivo", required=True)
    s.add_argument("--por", default=OWNER)

    s = sub.add_parser("altas", help="dar de alta toda ficha sin legajo")
    s.add_argument("--motivo", required=True)
    s.add_argument("--por", default=OWNER)

    s = sub.add_parser("baja", help="cerrar un legajo; queda como historia")
    s.add_argument("--agente", required=True)
    s.add_argument("--motivo", required=True)
    s.add_argument("--por", default=OWNER)

    s = sub.add_parser("traslado", help="el puesto cambia de nombre o de área")
    s.add_argument("--de", required=True)
    s.add_argument("--a", required=True)
    s.add_argument("--motivo", required=True)
    s.add_argument("--por", default=OWNER)

    a = p.parse_args(argv)
    REGISTRO = a.registro
    if not a.cmd:
        p.print_help()
        return 0
    return {"firmar": cmd_firmar, "evaluar": cmd_evaluar, "leccion": cmd_leccion,
            "confirmar": cmd_confirmar, "atencion": cmd_atencion, "perfil": cmd_perfil,
            "informe": cmd_informe, "verificar": cmd_verificar, "agentes": cmd_agentes,
            "tipos": cmd_tipos, "alta": cmd_alta, "altas": cmd_altas, "baja": cmd_baja,
            "traslado": cmd_traslado}[a.cmd](a) or 0


if __name__ == "__main__":
    sys.exit(main())
