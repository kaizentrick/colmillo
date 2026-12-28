"""Comprueba un PR de Colmillo contra el dictamen recibido por stdin. Solo escribe con --integrar."""
import argparse
from datetime import datetime
import json
import re
import subprocess
import sys
import unicodedata

# No se leen instrucciones del PR ni se incorporan sus textos en comandos.
CONSULTA = """
query($owner:String!, $repo:String!, $number:Int!) {
  viewer { login }
  repository(owner:$owner,name:$repo) {
    nameWithOwner squashMergeAllowed mergeCommitAllowed rebaseMergeAllowed
    ref(qualifiedName:"refs/heads/main"){target{oid}}
    pullRequest(number:$number) {
      id createdAt number state isDraft author{login} baseRefName baseRefOid headRefName headRefOid
      isCrossRepository isInMergeQueue mergeable mergeStateStatus reviewDecision
      autoMergeRequest{enabledAt} closingIssuesReferences(first:1){totalCount}
      reviewRequests(first:1){totalCount}
      comments(first:100){totalCount nodes{id updatedAt}}
      mergeCommit{oid tree{oid} parents(first:1){nodes{oid}}}
      files(first:100){totalCount nodes{path changeType}}
      reviewThreads(first:100){totalCount nodes{isResolved}}
      latestReviews(first:100){totalCount nodes{state}}
      commits(last:1){totalCount nodes{commit{
        oid tree{oid} parents(first:2){totalCount nodes{oid}}
        statusCheckRollup{state contexts(first:100){
          totalCount nodes{
            __typename
            ... on CheckRun{status conclusion}
            ... on StatusContext{state}
          }
        }}
      }}}
    }
  }
}
"""

# Defensa adicional. Clasificar el comportamiento sigue siendo tarea del verificador.
SENSIBLE = re.compile(
    r"(^|[^a-z0-9])(auth[a-z]*|login|passwords?|tokens?|sessions?|roles?|permis[a-z]*|"
    r"sesion[a-z]*|secrets?|credentials?|credenciales|keys?|oauth|iam|security|"
    r"billing|payments?|pagos?|cobros?|checkout|prices?|precios?|factura[a-z]*|"
    r"pricing|tarifas?|privacy|privacidad|seguridad|pii|legal|policy|policies|stripe|"
    r"paypal|migrations?|migracion(es)?|schema|sql|db|database|data|datos|"
    r"deploy[a-z]*|release|publish|infra[a-z]*|production|prod|terraform|docker[a-z]*|k8s|ci|"
    r"setup|secrets?|jenkinsfile|makefile|go[.](mod|sum|work)|pom|pipfile|gemspec|"
    r"yarn|pnpm|npm|bun|tsconfig|eslint|prettier|pytest|jest|vitest|playwright|"
    r"workflows?|hooks?|github|gitlab|config[a-z]*|env|lock|package|dependencies|"
    r"requirements|pyproject|gemfile|cargo|composer|gradle|pem|p12|key|tf|"
    r"gitmodules|gitattributes|agents|claude|codeowners)([^a-z0-9]|$)"
)


class Pendiente(Exception):
    """El integrador debe informar del bloqueo, sin reintentos de escritura."""


def exigir(valor, motivo):
    if not valor:
        raise Pendiente(motivo)


def sha(valor):
    return isinstance(valor, str) and re.fullmatch(r"[0-9a-f]{40}", valor)


def instante(texto):
    marca = datetime.fromisoformat(texto.replace("Z", "+00:00"))
    exigir(marca.tzinfo is not None, "Se requiere la zona horaria del inicio del lote.")
    return marca


def campos_unicos(pares):
    datos = dict(pares)
    exigir(len(datos) == len(pares), "Campos duplicados en el dictamen.")
    return datos


def validar_dictamen(d):
    exigir(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_][A-Za-z0-9._-]*", d["repo"]),
           "Repositorio inválido.")
    exigir(type(d["pr"]) is int and d["pr"] > 0, "Número de PR inválido.")
    exigir(d["id_pr"].strip(), "Falta la referencia de creación del PR.")
    instante(d["inicio"])
    exigir(re.fullmatch(r"colmillo/[a-z0-9][a-z0-9-]*", d["rama"]), "Rama ajena a Colmillo.")
    exigir(sha(d["base"]) and sha(d["head"]) and d["base"] != d["head"], "Revisiones inválidas.")
    exigir(d["autorizado"] is True and d["riesgo"] == "bajo", "Falta autorización o el riesgo no es bajo.")
    exigir(d["corrector"].strip() and d["verificador"].strip() and
           d["corrector"].strip() != d["verificador"].strip(), "Se requiere verificación independiente.")
    exigir(d["probado"] == d["revisado"] == d["head"], "El commit probado y revisado no coincide.")
    rutas = d["archivos"]
    exigir(isinstance(rutas, list) and rutas and len(set(rutas)) == len(rutas), "Alcance inválido.")
    for ruta in rutas:
        normal = unicodedata.normalize("NFKD", re.sub(r"([a-z])([A-Z])", r"\1-\2", ruta))
        normal = "".join(x for x in normal if not unicodedata.combining(x)).lower()
        exigir(ruta.isprintable() and "\\" not in ruta and
               all(parte and not parte.startswith(".") for parte in ruta.split("/"))
               and not SENSIBLE.search(normal), "Hay una ruta sensible o fuera de alcance.")


def api(metodo, endpoint, datos):
    comando = ["gh", "api", "--hostname", "github.com", "--method", metodo, endpoint, "--input", "-"]
    try:
        p = subprocess.run(comando, input=json.dumps(datos), text=True, capture_output=True,
                           timeout=45, check=True)
        salida = json.loads(p.stdout)
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        raise Pendiente("GitHub no confirmó la operación.") from exc
    exigir(isinstance(salida, dict) and not salida.get("errors"), "Respuesta incompleta de GitHub.")
    return salida


def consultar(d):
    owner, repo = d["repo"].split("/")
    variables = {"owner": owner, "repo": repo, "number": d["pr"]}
    datos = api("POST", "graphql", {"query": CONSULTA, "variables": variables})["data"]
    repo = datos["repository"]
    pr = repo["pullRequest"]
    exigir(repo["nameWithOwner"].casefold() == d["repo"].casefold() and pr["number"] == d["pr"],
           "Cambió el repositorio o el PR.")
    exigir(pr["id"] == d["id_pr"] and instante(pr["createdAt"]) >= instante(d["inicio"]),
           "El PR no coincide con el creado en esta operación.")
    exigir(pr["baseRefName"] == "main" and pr["headRefName"] == d["rama"]
           and pr["headRefOid"] == d["head"] and pr["isCrossRepository"] is False,
           "Cambió el destino, el origen o el commit.")
    exigir(pr["author"]["login"] == datos["viewer"]["login"], "El PR pertenece a otra cuenta.")
    return repo, pr, repo["ref"]["target"]["oid"]


def completos(conexion):
    filas = conexion["nodes"]
    exigir(len(filas) == conexion["totalCount"], "No se recuperaron todos los datos.")
    return filas


def comprobar(d):
    repo, pr, main = consultar(d)
    exigir(pr["state"] == "OPEN" and pr["isDraft"] is False and pr["isInMergeQueue"] is False
           and pr["autoMergeRequest"] is None, "PR cerrado, en borrador o ya en proceso.")
    exigir(main == pr["baseRefOid"] == d["base"], "main cambió. Repite las pruebas y la revisión.")
    exigir(pr["mergeable"] == "MERGEABLE" and pr["mergeStateStatus"] == "CLEAN",
           "GitHub no indica una fusión limpia.")
    exigir(pr["reviewDecision"] in (None, "APPROVED")
           and pr["reviewRequests"]["totalCount"] == 0
           and all(r["state"] in ("APPROVED", "COMMENTED", "DISMISSED")
                   for r in completos(pr["latestReviews"]))
           and all(r["isResolved"] is True for r in completos(pr["reviewThreads"])),
           "Falta una aprobación o hay comentarios sin resolver.")
    comentarios = {c["id"]: c["updatedAt"] for c in completos(pr["comments"])}
    exigir(comentarios == d.get("comentarios_revisados", {}), "Hay comentarios nuevos o editados.")
    exigir(pr["closingIssuesReferences"]["totalCount"] == 0, "El PR cerraría otros asuntos.")
    archivos = completos(pr["files"])
    exigir(sorted(f["path"] for f in archivos) == sorted(d["archivos"])
           and all(f["changeType"] in ("ADDED", "MODIFIED") for f in archivos),
           "Hay archivos no revisados, eliminaciones o cambios de nombre.")
    commits = completos(pr["commits"])
    exigir(len(commits) == 1, "Se requiere un solo commit aislado.")
    commit = commits[0]["commit"]
    exigir(commit["oid"] == d["head"] and completos(commit["parents"]) == [{"oid": d["base"]}],
           "El commit no procede directamente de la base revisada.")
    ci = commit["statusCheckRollup"]
    if ci is None:
        exigir(d.get("sin_ci") is True, "No hay resultados de CI confirmados.")
    else:
        tareas = completos(ci["contexts"])
        exigir(ci["state"] == "SUCCESS" and tareas, "CI incompleta o con fallos.")
        for item in tareas:
            ok = (item["__typename"] == "CheckRun" and item["status"] == "COMPLETED"
                  and item["conclusion"] == "SUCCESS") or (
                  item["__typename"] == "StatusContext" and item["state"] == "SUCCESS")
            exigir(ok, "Hay una comprobación pendiente, omitida o fallida.")
    for tipo, campo in (("squash", "squashMergeAllowed"), ("merge", "mergeCommitAllowed"),
                        ("rebase", "rebaseMergeAllowed")):
        if repo[campo] is True:
            return tipo
    raise Pendiente("El repositorio no ofrece un método de fusión compatible.")


def confirmar(d):
    _, pr, main = consultar(d)
    exigir(pr["state"] == "MERGED" and pr["mergeCommit"], "La fusión no está confirmada.")
    commit = pr["mergeCommit"]
    exigir(sha(commit["oid"]) and commit["parents"]["nodes"][0]["oid"] == d["base"],
           "La base de la fusión difiere. Detén el lote y revisa main.")
    revisado = completos(pr["commits"])[0]["commit"]
    exigir(revisado["oid"] == d["head"] and sha(revisado["tree"]["oid"])
           and commit["tree"]["oid"] == revisado["tree"]["oid"],
           "El contenido integrado difiere del aprobado. Detén el lote.")
    exigir(main == commit["oid"], "main avanzó. Comprueba la ascendencia antes de informar.")
    return {"estado": "en main", "pr": "https://github.com/{}/pull/{}".format(d["repo"], d["pr"]),
            "commit": main, "enlace": "https://github.com/{}/commit/{}".format(d["repo"], main)}


def ejecutar(d, integrar=False, verificar=False):
    validar_dictamen(d)
    url = "https://github.com/{}/pull/{}".format(d["repo"], d["pr"])
    if verificar:
        return confirmar(d)
    metodo = comprobar(d)
    if not integrar:
        return {"estado": "apto, sin fusionar", "pr": url}
    # Cada invocación efectúa como máximo un PUT, condicionado al SHA revisado.
    # Si la respuesta se pierde, la lectura posterior decide qué se puede afirmar.
    destino = "repos/{}/pulls/{}/merge".format(d["repo"], d["pr"])
    try:
        api("PUT", destino, {"sha": d["head"], "merge_method": metodo})
    except Pendiente:
        pass
    try:
        return confirmar(d)
    except (Pendiente, KeyError, IndexError, TypeError, AttributeError, ValueError) as exc:
        causa = str(exc) if isinstance(exc, Pendiente) else "Respuesta incompleta."
        raise Pendiente(causa + " No repitas la escritura. Comprueba el PR y main con --verificar.") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    acciones = parser.add_mutually_exclusive_group()
    acciones.add_argument("--integrar", action="store_true", help="Intenta una fusión y verifica main.")
    acciones.add_argument("--verificar", action="store_true", help="Solo comprueba la fusión ya solicitada.")
    args = parser.parse_args()
    try:
        print(json.dumps(ejecutar(json.load(sys.stdin, object_pairs_hook=campos_unicos), args.integrar, args.verificar), ensure_ascii=False))
    except (Pendiente, KeyError, IndexError, TypeError, AttributeError, ValueError) as exc:
        motivo = str(exc) if isinstance(exc, Pendiente) else "Datos de revisión incompletos o inválidos."
        print(json.dumps({"estado": "pendiente", "motivo": motivo}, ensure_ascii=False))
        sys.exit(1)
