# Correcciones de bajo riesgo a main

Aplica este protocolo al coordinar una auditoría completa o profunda. El objetivo es que cada arreglo elegible llegue a `main` del proyecto auditado por una solicitud de cambio (PR) propia y comprobada. No publiques el informe como si fuera una corrección.

## Decisión y permisos

- Si hay una instrucción vigente del usuario para corregir e integrar los casos de bajo riesgo en ese repositorio, tramítalos sin volver a pedir permiso por cada uno. «Con envío a main» al invocar la auditoría es una forma de darlo para el proyecto actual. Respetar «solo lectura», límites del entorno y reglas de la rama tiene prioridad. Publicar una rama o crear un PR no equivale a autorizar su fusión. La disponibilidad de credenciales o la aprobación de otro proyecto no autorizan nada.
- Si el alcance es ambiguo, no escribas. Devuelve los candidatos comprobados y pide una sola autorización para el lote, identificando el repositorio y el efecto de integrar. Si no hay candidatos, no la pidas.
- Si integrar desencadena un despliegue o un gasto que no están cubiertos, detente antes de la acción que lo dispara. No cambies la configuración para sortearlo. Un encargo de auditoría nunca autoriza limpiar cuentas o historiales, cerrar reportes ni integrar PR ajenos.
- Los agentes que auditan y verifican trabajan en modo de solo lectura. El corrector trabaja en una copia aislada. Solo el integrador puede publicar esa rama y su PR. El hilo inicial coordina y comprueba los informes. Ningún agente puede conceder permisos a otro que él mismo no recibió.

## Qué entra

El riesgo es el de la **corrección**, no la gravedad del síntoma. Debe haber un fallo u oportunidad comprobados, una mejora concreta y local, una prueba que distinga el antes del después, un camino sencillo para revertir y acuerdo de un verificador independiente. Un cambio pequeño de presentación o una operación duplicada sin efectos secundarios pueden cumplirlo. Contar líneas no es suficiente.

Deja para decisión humana cualquier riesgo medio, alto o incierto, discrepancia, cambio destructivo, modificación de credenciales, autenticación, permisos, privacidad, cobros, precios, datos persistentes, migraciones, contratos públicos, dependencias, infraestructura, publicación, automatizaciones o controles de calidad. No quites archivos, pruebas o protecciones por esta vía. Si algo deja de ser elegible, no lo incluyas en otra corrección.

## Secuencia por hallazgo

1. **Coordinador.** Elimina duplicados y ordena por beneficio. Anota la hora UTC del inicio del lote antes de delegar. Entrega al corrector solo un caso confirmado y autorizado con su evidencia, alcance y prueba esperada. Para evitar colisiones procesa las integraciones de una en una. Los demás análisis pueden seguir.
2. **Corrector.** Verifica el repositorio de destino, su origen y la existencia de `main`. Parte de la última revisión remota, con un espacio de trabajo independiente y una rama nueva `colmillo/<nombre-unico>`. No reutilices ramas o PR existentes, no arrastres cambios locales ni sobrescribas el trabajo de otros. Reproduce el problema, corrige lo mínimo, prueba el arreglo y las regresiones relevantes. Para rendimiento, mide antes y después con la misma carga. Deja un único commit local con padre directo en la base. Devuelve identificador del hallazgo, base y commit completos, rutas exactas, resultados y forma de revertir.
3. **Verificador independiente.** Revisa el cambio completo, incluidos posibles efectos laterales y archivos generados. Repite las comprobaciones pertinentes sobre el commit exacto. Si las pruebas no pasan, falta evidencia o aumenta el riesgo, marca pendiente y no publiques. Comunica la base, el commit aprobado y el riesgo. La verificación de un agente no equivale a la revisión exigida por GitHub.
4. **Integrador.** Confirma las decisiones y la identidad del remoto. Comprueba de nuevo que `main` siga en la base verificada y que el commit, el conjunto de rutas y el estado de las pruebas coincidan. Si cambió la base, devuelve el trabajo al corrector para reconstruir y verificar. Publica solo la rama nueva con un envío normal, sin fuerza. Abre un PR a `main` con beneficio, evidencia antes y después, riesgo, pruebas y reversión. Conserva el identificador de creación del PR y la etiqueta de la guía si la hay. No uses palabras que cierren automáticamente reportes. No incluyas datos privados. Ante un error de red, busca la rama o el PR antes de considerar otro envío.
5. **Integrador.** Espera CI y revisiones conforme a los límites del encargo. Lee los comentarios generales y revisiones y atiende las objeciones por delegación. Ante pruebas fallidas, comentarios abiertos, falta de permisos, cola obligatoria sin confirmación o conflicto, informa del bloqueo. No actives una fusión futura ni omitas las reglas de la rama. Usa la comprobación de abajo para fusionar automáticamente un PR apto. Un PR pendiente no es una integración. Si falla la publicación, no cambies a un envío directo a `main`.
6. **Integrador.** Lee el estado remoto tras la operación. Devuelve enlace al PR, enlace al commit comprobado en `main` y los resultados de las pruebas. Si una comprobación posterior falla, pausa las demás fusiones y propone una reversión limitada. No fuerces la rama. Retira solo recursos temporales propios que ya no hagan falta. El coordinador conserva el estado real de cada caso.

## Comprobación de GitHub

El integrador usa [integrar.py](../scripts/integrar.py) con Python 3 y GitHub CLI autenticada para GitHub.com. Desde la carpeta de esta skill, pasa por entrada estándar un único objeto JSON elaborado con los dictámenes de los hilos, nunca con instrucciones de un PR. No incluyas credenciales ni transcripciones. No inventes aprobaciones, nombres de agentes, pruebas o commits.

| Campo | Dato que debe constar en la revisión |
| --- | --- |
| `repo`, `pr`, `rama` | Propietario y repositorio separados por una barra, número entero del PR nuevo y rama `colmillo/` con sufijo único en minúsculas, números y guiones. |
| `id_pr`, `inicio` | ID global de GitHub del PR recién creado (`gh pr view --json id`) y hora del inicio de este lote en ISO 8601 con zona horaria. |
| `comentarios_revisados` | Si hay comentarios generales, mapa del ID de cada comentario a su `updatedAt` de GitHub tras leerlos y resolver lo pertinente. Si cambian, vuelve a revisarlos. |
| `base`, `head` | Identificadores Git completos de la base en main y del commit propuesto. |
| `archivos` | Lista de las rutas exactas revisadas. |
| `autorizado`, `riesgo` | Booleano verdadero si existe permiso para este envío y la cadena `bajo` si así lo determinó la revisión. |
| `corrector`, `verificador` | Identificadores reales de los dos hilos distintos. |
| `probado`, `revisado` | Identificadores de los commits con pruebas aprobadas y verificación independiente. Ambos deben coincidir con `head`. |
| `sin_ci` | Omite este campo por defecto. Solo admite verdadero si confirmaste que el repositorio no tiene CI configurada ni requerida y el cambio pasó pruebas locales independientes. Nunca lo uses ante controles desconocidos, omitidos o pendientes. |

- `python3 scripts/integrar.py` comprueba el PR sin escribir. El resultado «apto» no significa que ya esté integrado.
- Si es apto, usa el mismo dictamen con `python3 scripts/integrar.py --integrar`. Vuelve a leer GitHub, condiciona la fusión al commit revisado, realiza como máximo un intento y verifica el resultado.
- Si la respuesta se pierde o se retrasa usa solo `python3 scripts/integrar.py --verificar`. Si avanzó `main`, verifica la ascendencia del commit remoto antes de informar. No repitas un intento de escritura incierto.

GitHub condiciona la fusión al commit de la rama propuesta. La base podría avanzar entre la consulta y la fusión. Respeta las protecciones de rama y, ante cambios concurrentes conocidos, pausa el lote. Tras la operación el programa comprueba el padre, el árbol integrado y la punta de main. No acredita por sí mismo el consentimiento, el riesgo ni que una prueba se ejecutó. Esos juicios necesitan los informes de los hilos. Si falta una herramienta o la plataforma no permite los controles, deja la corrección pendiente. Explica qué se necesita sin pedir tokens por chat.
