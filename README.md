<img src="plugins/colmillo/assets/icon.png" width="96" alt="Tigre dientes de sable de Colmillo">

# Colmillo

**Revisa tu app y descubre qué conviene arreglar primero.** Abre tu proyecto en Claude Code o Codex y escribe un solo comando. Puedes empezar aunque nunca hayas programado y no sepas si hay algo mal.

| En el chat de… | Escribe esto después de instalar |
| --- | --- |
| Claude Code | `/colmillo:auditar` |
| Codex | `$colmillo:auditar` |

Se inicia una **auditoría completa**. El primer hilo coordina a los demás y te entrega un resumen en español, un informe por área y las pruebas de cada hallazgo. Los especialistas pueden abrir otros hilos cuando necesitan una segunda opinión.

Con tu permiso, Colmillo puede hacer [correcciones de bajo riesgo](#correcciones-de-bajo-riesgo) en tu proyecto. Para que lo revise sin hacer cambios, agrega `solo lectura` al comando.

**[Instalar en Claude Code](#claude-code) · [Instalar en Codex](#codex) · [Elegir el modo](#modos-de-auditoría) · [Ver las 10 revisiones](#las-10-revisiones) · [Actualizar](#actualizar-colmillo)**

## Cómo empezar

Necesitas una versión de Claude Code o Codex que permita usar subagentes. Un subagente es otro asistente que se encarga de una parte del trabajo en su propio hilo.

### Claude Code

Pega este comando en el chat de Claude Code.

```text
/plugin install colmillo --marketplace kaizentrick/colmillo
```

Cuando termine, escribe `/reload-plugins` o inicia una sesión nueva. Después, abre tu proyecto y pega esto.

```text
/colmillo:auditar
```

### Codex

Si usas la app de Codex, copia este mensaje en el chat para instalar Colmillo.

```text
Instala el plugin Colmillo de https://github.com/kaizentrick/colmillo para mi usuario. Usa la CLI de Codex para agregar kaizentrick/colmillo como marketplace e instalar colmillo@kaizentrick-es. Verifica que esté disponible colmillo:auditar. No modifiques mi proyecto.
```

<details>
<summary>Si usas la terminal, ejecuta estos dos comandos</summary>

```sh
codex plugin marketplace add kaizentrick/colmillo
codex plugin add colmillo@kaizentrick-es
```

</details>

Abre una conversación en tu proyecto y pega esto. Si todavía no aparece la skill, reinicia Codex.

```text
$colmillo:auditar
```

### Claude en la web

Puedes [descargar el plugin](https://github.com/kaizentrick/colmillo/releases/download/v2.0.0/colmillo.zip) o [solo la guía de auditoría](https://github.com/kaizentrick/colmillo/releases/download/v2.0.0/auditar.zip). Sube el ZIP correspondiente sin descomprimir desde [Plugins de Claude](https://claude.ai/plugins). Si tu cuenta solo admite skills individuales, elige la segunda opción.

La disponibilidad de hilos independientes depende de la herramienta. Si el chat no puede crearlos, Colmillo te lo dirá. Para usar la revisión coordinada, abre el proyecto en Claude Code o Codex con subagentes habilitados. Las guías especializadas también se pueden usar por separado.

## Modos de auditoría

| Modo | Cómo trabaja | Cuándo elegirlo |
| --- | --- | --- |
| **Rápida** | Un auditor revisa el recorrido principal sin modificar nada. | Quieres una primera impresión con menor consumo. |
| **Completa** · predeterminada | Un auditor general, un especialista por área aplicable y verificación independiente de los puntos prioritarios. | Quieres saber cómo está tu proyecto y por dónde empezar. |
| **Profunda** | Además de la completa, otros hilos intentan reproducir o descartar cada hallazgo y repiten los recorridos críticos. | Quieres comprobar a fondo las conclusiones y puedes dedicar más tiempo y uso de tu plan. |

Para cambiar de modo, escribe `rápida` o `profunda` después del comando. Por ejemplo, `/colmillo:auditar rápida` o `$colmillo:auditar profunda solo lectura`. Si omites el modo, se usa la completa.

### Qué te entrega

- **Por dónde empezar.** Hasta tres prioridades, qué efecto tienen en quienes usan tu app y cómo comprobar si se resolvieron.
- **Un informe por área.** Qué se revisó, qué funcionó, qué falló, dónde se vio y qué queda por comprobar. Si un área no aplica o falta información, verás el motivo.
- **El estado de los cambios.** Qué se corrigió, qué llegó a la rama principal de tu proyecto y qué sigue pendiente de una decisión.

Las revisiones se reparten en tandas. Si un especialista necesita ayuda y no puede abrir otro hilo directamente, el coordinador puede abrirlo por él. El primer hilo solo reparte el trabajo, reúne las respuestas y te las explica. Una captura puede servir para revisar lo visible. Medir tiempos o estimar dinero requiere más datos. Evita compartir claves, conversaciones privadas o información de clientes.

## Correcciones de bajo riesgo

En las modalidades completa y profunda, Colmillo puede corregir e integrar automáticamente mejoras de bajo riesgo en `main`, la rama principal del repositorio. Si ya diste permiso para ese proyecto y esa operación, no vuelve a pedirlo por cada cambio. Si falta, te pide una sola decisión sobre los candidatos encontrados. Instalar el plugin no autoriza publicaciones.

Para dar permiso desde el inicio, usa el comando que corresponda al proyecto abierto.

```text
/colmillo:auditar corrige e integra en main los cambios de bajo riesgo
```

```text
$colmillo:auditar corrige e integra en main los cambios de bajo riesgo
```

El corrector prepara un cambio aislado. Otro agente revisa el resultado y repite las pruebas. El integrador abre una solicitud de cambio (PR) por arreglo y la fusiona solo si pasan las comprobaciones. Recibes el enlace al PR y al cambio verificado en `main`.

Cuando el riesgo es incierto, las pruebas fallan, hay objeciones o faltan permisos, la integración queda pendiente. Los cambios de acceso, pagos, datos, infraestructura o despliegues requieren otra decisión. La integración automática necesita un repositorio de GitHub.com con rama `main`, permisos de escritura, Python 3 y GitHub CLI configurada. La auditoría funciona sin esas herramientas de publicación.

**Si quieres únicamente el diagnóstico**, usa `/colmillo:auditar solo lectura` o `$colmillo:auditar solo lectura`. Esa indicación prevalece aunque antes hayas dado permiso para integrar.

## Las 10 revisiones

Una **skill** es una guía que Claude Code o Codex sigue para hacer una tarea. [`auditar`](plugins/colmillo/skills/auditar/SKILL.md) es el punto de partida. Estas diez guías sirven para profundizar en un tema. Cada nombre abre las instrucciones completas.

| Skill | Para qué sirve | Qué puede hacer |
| --- | --- | --- |
| [`acelerar-app`](plugins/colmillo/skills/acelerar-app/SKILL.md) | Mejorar la velocidad de la app. | Medir tiempos de carga, localizar el paso que retrasa una acción y comparar el resultado antes y después de un cambio. |
| [`reducir-costos`](plugins/colmillo/skills/reducir-costos/SKILL.md) | Encontrar gastos que se pueden evitar. | Detectar consultas repetidas, transferencias de datos y tareas innecesarias. Estimar el ahorro cuando hay datos de consumo y tarifas. |
| [`detectar-codigo-sobrante`](plugins/colmillo/skills/detectar-codigo-sobrante/SKILL.md) | Simplificar el proyecto sin perder funciones. | Encontrar duplicados, rastrear usos indirectos y explicar qué podría dejar de funcionar si se quita una parte. |
| [`depurar-pruebas`](plugins/colmillo/skills/depurar-pruebas/SKILL.md) | Mejorar las pruebas que detectan errores. | Identificar pruebas que fallan de forma intermitente, distinguir las repetidas y comprobar cuáles protegen funciones importantes. |
| [`acelerar-ci`](plugins/colmillo/skills/acelerar-ci/SKILL.md) | Reducir la espera al validar cambios. | Revisar las comprobaciones automáticas, identificar tareas que pueden correr al mismo tiempo y estimar el ahorro mensual. |
| [`ordenar-github`](plugins/colmillo/skills/ordenar-github/SKILL.md) | Priorizar el trabajo pendiente en GitHub. | Revisar reportes y propuestas de cambio, agrupar duplicados y detectar asuntos resueltos. Solicita aprobación antes de comentar o cerrar. |
| [`medir-recursos`](plugins/colmillo/skills/medir-recursos/SKILL.md) | Evitar que la computadora se sature. | Comparar el uso de procesador y memoria, localizar procesos duplicados y calcular cuántas tareas conviene ejecutar a la vez. |
| [`medir-esperas`](plugins/colmillo/skills/medir-esperas/SKILL.md) | Reducir el tiempo que el asistente pasa esperando. | Medir cuánto tardan sus herramientas, identificar pasos repetidos y distinguir qué esperas realmente retrasan el trabajo. |
| [`evaluar-agentes`](plugins/colmillo/skills/evaluar-agentes/SKILL.md) | Evitar que el asistente repita los mismos errores. | Convertir fallos anteriores en pruebas con datos ficticios, reproducirlos y comparar cambios en las instrucciones o herramientas. |
| [`conservar-historial`](plugins/colmillo/skills/conservar-historial/SKILL.md) | Saber cuánto tiempo se conserva el historial de trabajo. | Revisar las reglas de cada herramienta, contrastarlas con las fechas disponibles y señalar qué conviene ajustar para conservar las sesiones. |

### Cómo pedir una revisión específica

Escribe el nombre de la skill después de `/colmillo:` en Claude Code o de `$colmillo:` en Codex. Puedes agregar qué parte de tu proyecto te interesa.

**En Claude Code**

```text
/colmillo:acelerar-app Revisa cuánto tarda en abrir la pantalla principal. Antes de tocar el código, dime qué pudiste medir.
```

**En Codex**

```text
$colmillo:acelerar-app Revisa cuánto tarda en abrir la pantalla principal. Antes de tocar el código, dime qué pudiste medir.
```

<details>
<summary>Ver una petición por cada skill para copiar en el chat</summary>

Sustituye el nombre de la skill en los comandos anteriores y agrega la petición de tu elección.

- `conservar-historial` · ¿Qué historial de mis agentes se conserva en este equipo? Revisa solo fechas y configuración. No cambies nada.
- `medir-recursos` · Cuando corro dos tareas a la vez, mi computadora se traba. ¿Cómo compruebo si falta memoria o se satura el procesador?
- `medir-esperas` · Revisa los tiempos disponibles de este proyecto. ¿Qué herramienta me hizo esperar más esta semana?
- `acelerar-app` · Al abrir el catálogo, los productos tardan en aparecer. ¿Qué parte del recorrido debería medir primero?
- `evaluar-agentes` · El asistente edita el archivo generado y pierdo el cambio al compilar. Diseña una prueba que detecte ese error.
- `detectar-codigo-sobrante` · Revisa si los dos cálculos del descuento hacen lo mismo. Busca un caso donde den resultados distintos.
- `reducir-costos` · Cada pedido dispara varias consultas. ¿Cuáles se podrían evitar y qué datos faltan para calcular el ahorro?
- `ordenar-github` · Revisa los reportes y las propuestas de cambio abiertas. ¿Cuáles están resueltos y cuáles bloquean a usuarios? No cierres ni comentes nada.
- `depurar-pruebas` · La prueba de fechas falla algunos lunes. ¿Qué comportamiento protege y cómo puedo reproducir el fallo?
- `acelerar-ci` · Revisa las validaciones que corren al subir un cambio. ¿Qué paso tarda más y cuánto ahorraríamos si lo aceleramos?

</details>

## Actualizar Colmillo

Pega este mensaje en el chat de Claude Code o Codex.

```text
Actualiza el plugin Colmillo para mi usuario desde el marketplace kaizentrick-es. Usa los comandos de esta app (Claude Code o Codex). Confirma la versión instalada y verifica que la skill colmillo:auditar esté disponible. No modifiques mi proyecto.
```

Cuando termine la actualización, abre una sesión nueva.

<details>
<summary>Ya uso Claude Code</summary>

Ejecuta estos comandos en la terminal. Después abre una sesión nueva.

```sh
claude plugin marketplace update kaizentrick-es
claude plugin update colmillo@kaizentrick-es
```

</details>

<details>
<summary>Ya uso Codex</summary>

Para actualizar la instalación desde GitHub, ejecuta estos comandos en la terminal y abre una nueva conversación.

```sh
codex plugin marketplace upgrade kaizentrick-es
codex plugin add colmillo@kaizentrick-es
```

Si instalaste la primera versión llamada `revisa`, quítala con `codex plugin remove revisa@kaizentrick-es` antes de seguir esos pasos.

</details>

<details>
<summary>Quiero instalar una sola skill en mi proyecto</summary>

[Descarga el repositorio](https://github.com/kaizentrick/colmillo/archive/refs/heads/main.zip) y descomprímelo. Copia la carpeta completa que te interese de `plugins/colmillo/skills/` a `.claude/skills/` para Claude Code o `.agents/skills/` para Codex, dentro del proyecto. Evita sobrescribir una carpeta existente.

Una skill suelta se usa sin el prefijo del plugin. Por ejemplo, `/auditar` o `$auditar`. Si solo copias `auditar`, conserva las subcarpetas `references` y `scripts`. La auditoría individual usa instrucciones resumidas para las áreas que no tengan instalada su propia guía.

</details>

<details>
<summary>Quiero revisar cómo funciona antes de instalarlo</summary>

Puedes leer las [instrucciones del coordinador](plugins/colmillo/skills/auditar/SKILL.md), los [encargos a especialistas](plugins/colmillo/skills/auditar/references/equipo.md), el [protocolo de integración](plugins/colmillo/skills/auditar/references/integracion.md) y el [programa que valida y fusiona el PR](plugins/colmillo/skills/auditar/scripts/integrar.py). El programa solo intenta una fusión con la opción explícita `--integrar`. Puedes probar sus controles localmente con `python3 -B -m unittest discover -s tests`.

</details>

## De dónde salió Colmillo

KaizenTrick adaptó al español las diez ideas del [hilo de Theo](https://x.com/theo/status/2136193752117252340) y añadió la auditoría coordinada para quienes prefieren empezar sin elegir una revisión. Theo atribuye la idea de rendimiento a [@tobi](https://x.com/theo/status/2136193758953976207).

<details>
<summary>Las diez publicaciones originales</summary>

- [conservar-historial](https://x.com/theo/status/2136193754206015597)
- [medir-recursos](https://x.com/theo/status/2136193755938222190)
- [medir-esperas](https://x.com/theo/status/2136193757372686745)
- [acelerar-app](https://x.com/theo/status/2136193758953976207)
- [evaluar-agentes](https://x.com/theo/status/2136193760891724100)
- [detectar-codigo-sobrante](https://x.com/theo/status/2136193762397438207)
- [reducir-costos](https://x.com/theo/status/2136193763924226372)
- [ordenar-github](https://x.com/theo/status/2136193765660610755)
- [depurar-pruebas](https://x.com/theo/status/2136193767246094538)
- [acelerar-ci](https://x.com/theo/status/2136193768747589704)

</details>

[Licencia MIT](LICENSE) · [Guía de Codex](https://learn.chatgpt.com/docs/build-skills) · [Guía de Claude Code](https://code.claude.com/docs/en/plugins/install) · [Guía de Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
