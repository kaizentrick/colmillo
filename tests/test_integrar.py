"""Pruebas sin tráfico de red ni credenciales para el integrador de Colmillo."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch, call

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/colmillo/skills/auditar/scripts"))
import integrar


BASE, HEAD, MERGE, OTRO = (c * 40 for c in "abcd")


def listado(*items):
    return {"totalCount": len(items), "nodes": list(items)}


def escenario():
    d = dict(repo="ejemplo/tienda", pr=34, id_pr="PR_34", inicio="2026-02-02T11:00:00Z", rama="colmillo/etiqueta", base=BASE, head=HEAD,
             corrector="hilo-1", verificador="hilo-2", autorizado=True, riesgo="bajo",
             probado=HEAD, revisado=HEAD, archivos=["src/etiqueta.css"])
    controles = listado({"__typename": "CheckRun", "status": "COMPLETED", "conclusion": "SUCCESS"},
                        {"__typename": "StatusContext", "state": "SUCCESS"})
    commit = dict(oid=HEAD, tree={"oid": OTRO}, parents=listado({"oid": BASE}),
                  statusCheckRollup={"state": "SUCCESS", "contexts": controles})
    pr = dict(id="PR_34", createdAt="2026-02-02T11:03:00Z", number=34, baseRefName="main", headRefName=d["rama"], baseRefOid=BASE, headRefOid=HEAD,
              state="OPEN", isDraft=False, isCrossRepository=False, author={"login": "autor"},
              isInMergeQueue=False, autoMergeRequest=None, mergeable="MERGEABLE", mergeStateStatus="CLEAN",
              reviewDecision=None, reviewRequests=listado(), comments=listado(), latestReviews=listado(), reviewThreads=listado(),
              closingIssuesReferences={"totalCount": 0}, commits=listado({"commit": commit}),
              files=listado({"path": d["archivos"][0], "changeType": "MODIFIED"}))
    repo = dict(nameWithOwner=d["repo"], ref={"target": {"oid": BASE}}, pullRequest=pr,
                squashMergeAllowed=True, mergeCommitAllowed=True, rebaseMergeAllowed=True)
    datos = {"data": {"viewer": {"login": "autor"}, "repository": repo}}
    cerrado = copy.deepcopy(datos)
    fusion = cerrado["data"]["repository"]
    fusion["pullRequest"].update(state="MERGED", mergeCommit=dict(oid=MERGE, tree={"oid": OTRO}, parents=listado({"oid": BASE})))
    fusion["ref"]["target"]["oid"] = MERGE
    return d, datos, cerrado


class Integracion(unittest.TestCase):
    def setUp(self):
        self.d, self.datos, self.cerrado = escenario()
        self.repo = self.datos["data"]["repository"]
        self.pr = self.repo["pullRequest"]
        self.commit = self.pr["commits"]["nodes"][0]["commit"]
        api = patch.object(integrar, "api", return_value=self.datos)
        self.api = api.start()
        self.addCleanup(api.stop)

    def escrituras(self):
        return [c for c in self.api.call_args_list if c.args[0] != "POST" or c.args[1] != "graphql"]

    def bloqueado(self):
        with self.assertRaises(integrar.Pendiente):
            integrar.ejecutar(self.d, integrar=True)
        self.assertEqual(self.escrituras(), [])

    def test_cli_ignora_abreviaturas_y_rechaza_duplicados(self):
        for args, cuerpo, esperado in [
            (["--i"], "{}", 2), (["--inte"], "{}", 2),
            (["--integrar", "--verificar"], "{}", 2),
            (["--integrar"], '{"autorizado": false, "autorizado": true}', 1),
        ]:
            with self.subTest(args=args):
                proceso = subprocess.run([sys.executable, integrar.__file__, *args],
                                         input=cuerpo, capture_output=True, text=True,
                                         env={"PATH": "", "PYTHONDONTWRITEBYTECODE": "1"})
                self.assertEqual(proceso.returncode, esperado)
                if esperado == 1:
                    self.assertIn("duplicados", json.loads(proceso.stdout)["motivo"])

    def test_sin_bandera_es_consulta(self):
        self.assertEqual(integrar.ejecutar(self.d)["estado"], "apto, sin fusionar")
        self.assertEqual(self.escrituras(), [])

    def test_un_solo_put_con_sha_y_verificacion(self):
        self.api.side_effect = [self.datos, {"merged": True, "sha": MERGE}, self.cerrado]
        salida = integrar.ejecutar(self.d, integrar=True)
        self.assertEqual(salida["commit"], MERGE)
        self.assertTrue(salida["enlace"].endswith("/commit/" + MERGE))
        self.assertEqual(self.escrituras(), [call("PUT", "repos/ejemplo/tienda/pulls/34/merge",
                                                 {"sha": HEAD, "merge_method": "squash"})])

    def test_fusion_sin_respuesta_no_se_repite(self):
        self.api.side_effect = [self.datos, integrar.Pendiente("timeout"), self.cerrado]
        self.assertEqual(integrar.ejecutar(self.d, integrar=True)["commit"], MERGE)
        self.assertEqual(len(self.escrituras()), 1)

    def test_no_basta_un_put_exitoso(self):
        self.api.side_effect = [self.datos, {"merged": True}, self.datos]
        with self.assertRaises(integrar.Pendiente):
            integrar.ejecutar(self.d, integrar=True)
        self.assertEqual(len(self.escrituras()), 1)

    def test_relectura_sin_escribir(self):
        self.api.return_value = self.cerrado
        self.assertEqual(integrar.ejecutar(self.d, verificar=True)["commit"], MERGE)
        self.cerrado["data"]["repository"]["ref"]["target"]["oid"] = OTRO
        with self.assertRaises(integrar.Pendiente):
            integrar.ejecutar(self.d, verificar=True)
        self.assertEqual(self.escrituras(), [])

    def test_sin_permiso_sin_pruebas_o_riesgo_dudoso(self):
        for campo, valor in [("autorizado", False), ("autorizado", "sí"), ("riesgo", "medio"),
                             ("riesgo", "alto"), ("riesgo", "desconocido"), ("verificador", "hilo-1"),
                             ("revisado", OTRO), ("probado", OTRO), ("rama", "otra"),
                             ("repo", "../otro"), ("pr", True), ("base", HEAD), ("head", "abc")]:
            with self.subTest(campo=campo, valor=valor), patch.dict(self.d, {campo: valor}):
                self.bloqueado()
        self.api.assert_not_called()

    def test_rutas_sensibles(self):
        for archivo in ("go.mod", "scripts/release.sh", "src/PrivacyPreferences.tsx", "src/pricing.ts",
                        "jest.setup.js", ".env", ".github/workflows/ci.yml", "src/AuthService.ts", "db/schema.sql",
                        "src/facturación/index.js", "lib/payments/client.js", "package.json",
                        "tests/../.env", "migrations/123.sql", "config.yaml", "infra/dockerfile"):
            with self.subTest(archivo=archivo), patch.dict(self.d, archivos=[archivo]):
                self.bloqueado()
        self.api.assert_not_called()

    def test_cambio_de_pr_origen_base_o_alcance(self):
        for campo, valor in [("id", "PR_anterior"), ("createdAt", "2026-02-02T10:59:59Z"),
                             ("comments", listado(dict(id="C_1", updatedAt="hoy"))),
                             ("reviewRequests", listado({})), ("latestReviews", listado({"state": "PENDING"})),
                             ("number", 4), ("baseRefName", "develop"), ("headRefName", "ajeno"),
                             ("headRefOid", OTRO), ("baseRefOid", OTRO), ("isCrossRepository", True),
                             ("author", {"login": "otro"}), ("isDraft", True), ("state", "CLOSED"),
                             ("isInMergeQueue", True), ("autoMergeRequest", {"enabledAt": "ayer"}),
                             ("closingIssuesReferences", {"totalCount": 1}), ("mergeable", "UNKNOWN"),
                             ("mergeStateStatus", "BLOCKED"), ("reviewDecision", "REVIEW_REQUIRED"),
                             ("reviewThreads", listado({"isResolved": False})),
                             ("latestReviews", listado({"state": "CHANGES_REQUESTED"})),
                             ("files", listado({"path": "otro.css", "changeType": "MODIFIED"})),
                             ("files", listado({"path": "src/etiqueta.css", "changeType": "DELETED"})),
                             ("files", {"totalCount": 2, "nodes": []}),
                             ("commits", listado({"commit": self.commit}, {"commit": self.commit}))]:
            with self.subTest(campo=campo, valor=valor), patch.dict(self.pr, {campo: valor}):
                self.bloqueado()
        with patch.dict(self.repo, nameWithOwner="ajeno/tienda"):
            self.bloqueado()
        with patch.dict(self.repo, ref={"target": {"oid": OTRO}}):
            self.bloqueado()
        with patch.dict(self.commit, parents=listado({"oid": OTRO})):
            self.bloqueado()

    def test_comentario_editado_invalida_visto_bueno(self):
        self.d["comentarios_revisados"] = {"C_1": "2026-02-02T12:00:00Z"}
        self.pr["comments"] = listado(dict(id="C_1", updatedAt="2026-02-02T12:00:00Z"))
        self.assertEqual(integrar.ejecutar(self.d)["estado"], "apto, sin fusionar")
        self.pr["comments"]["nodes"][0]["updatedAt"] = "2026-02-02T12:02:00Z"
        self.bloqueado()

    def test_arbol_distinto_despues_de_fusion(self):
        self.cerrado["data"]["repository"]["pullRequest"]["mergeCommit"]["tree"]["oid"] = BASE
        self.api.side_effect = [self.datos, {"merged": True}, self.cerrado]
        with self.assertRaisesRegex(integrar.Pendiente, "contenido integrado difiere"):
            integrar.ejecutar(self.d, integrar=True)
        self.assertEqual(len(self.escrituras()), 1)

    def test_controles_no_confirmados(self):
        for estado in ("FAILURE", "SKIPPED", "NEUTRAL", "CANCELLED", "TIMED_OUT", "STALE"):
            with self.subTest(estado=estado), patch.dict(
                self.commit["statusCheckRollup"]["contexts"]["nodes"][0], conclusion=estado
            ):
                self.bloqueado()
        with patch.dict(self.commit["statusCheckRollup"], state="PENDING"):
            self.bloqueado()
        with patch.dict(self.commit["statusCheckRollup"], contexts=listado()):
            self.bloqueado()
        with patch.dict(self.commit, statusCheckRollup=None):
            self.bloqueado()
            with patch.dict(self.d, sin_ci=True):
                self.assertEqual(integrar.ejecutar(self.d)["estado"], "apto, sin fusionar")
        self.assertEqual(self.escrituras(), [])

    def test_api_no_ejecuta_shell_ni_pasa_credenciales(self):
        with patch("subprocess.run") as ejecutar:
            ejecutar.return_value.stdout = '{"merged":true}'
            API_REAL("PUT", "repos/ejemplo/tienda/pulls/34/merge", {"sha": HEAD})
            args, kw = ejecutar.call_args
            self.assertEqual(args[0][:4], ["gh", "api", "--hostname", "github.com"])
            self.assertFalse(kw.get("shell"))
            self.assertEqual(json.loads(kw["input"]), {"sha": HEAD})


API_REAL = integrar.api
if __name__ == "__main__":
    unittest.main()
