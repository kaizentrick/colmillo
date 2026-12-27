# 10 skills para Codex en español

¿Borrarías una función que nadie parece usar? Puede que una tarea nocturna la llame por nombre. Una de estas skills le pide a Codex que busque esa evidencia antes de sugerir que la quites.

Una **skill** es una guía que Codex puede reutilizar. Tú le dices qué quieres revisar y en qué parte de tu proyecto. La guía le indica qué buscar, cómo comprobarlo y qué explicarte al final.

KaizenTrick adaptó las diez ideas del [hilo de Theo en X](https://x.com/theo/status/2136193752117252340) para usarlas en Codex. Puedes [probar una](#prueba-una-en-dos-mensajes), [elegir según tu problema](#cuál-me-conviene) o [instalar las diez](#instalar-las-diez).

## Prueba una en dos mensajes

**1.** Abre Codex en el proyecto que quieres revisar. Copia este mensaje en el chat de Codex.

```text
$skill-installer Instala solo esta skill desde GitHub para mi usuario. Si ya existe, consérvala.
https://github.com/kaizentrick/codex-skills-es/tree/main/plugins/revisa/skills/detectar-codigo-sobrante
```

**2.** Cuando termine, escribe `$` para buscar la skill o pega este ejemplo. Si todavía no aparece, reinicia Codex y abre el proyecto de nuevo.

```text
$detectar-codigo-sobrante Revisa el código que muestra la lista de productos. Dime qué parece sobrar, dónde se usa y qué podría romperse si lo quito. No cambies archivos.
```

Cambia «la lista de productos» por algo de tu proyecto, como el inicio de sesión, un formulario o la carpeta de pruebas.

**Ejemplo de respuesta con datos ficticios**

> Conservaría `actualizarCatalogo()`. Ningún archivo la importa, pero `tareas.yml` la ejecuta cada noche. Quitarla dejaría los precios sin actualizar. En cambio, hay dos funciones que calculan el mismo descuento. Antes de juntarlas, probaría qué pasa cuando el cupón vence hoy.

Ese resultado te permite decidir qué revisar primero. La instalación por sí sola no ejecuta una auditoría.

## ¿Cuál me conviene?

Elige una fila y abre el nombre para leer sus instrucciones. Los números enlazan a las publicaciones originales de Theo.

| Idea | Lo que te pasa | Skill y resultado que puedes pedir |
| --- | --- | --- |
| [01](https://x.com/theo/status/2136193754206015597) | Desaparecen sesiones antiguas. | [`$conservar-historial`](plugins/revisa/skills/conservar-historial/SKILL.md) revisa qué se conserva y si alcanza para seis meses. |
| [02](https://x.com/theo/status/2136193755938222190) | La computadora se traba con varias tareas. | [`$medir-recursos`](plugins/revisa/skills/medir-recursos/SKILL.md) localiza qué consume CPU y memoria y propone cuánto trabajo hacer a la vez. |
| [03](https://x.com/theo/status/2136193757372686745) | Codex pasa mucho tiempo esperando. | [`$medir-esperas`](plugins/revisa/skills/medir-esperas/SKILL.md) calcula qué comandos o herramientas retrasan más la sesión. |
| [04](https://x.com/theo/status/2136193758953976207) | La app tarda en abrir o responder. | [`$acelerar-app`](plugins/revisa/skills/acelerar-app/SKILL.md) identifica el paso lento y cómo medir una mejora. |
| [05](https://x.com/theo/status/2136193760891724100) | El agente repite el mismo error. | [`$evaluar-agentes`](plugins/revisa/skills/evaluar-agentes/SKILL.md) convierte el incidente en una prueba que puedes repetir. |
| [06](https://x.com/theo/status/2136193762397438207) | Sospechas que hay código de más. | [`$detectar-codigo-sobrante`](plugins/revisa/skills/detectar-codigo-sobrante/SKILL.md) busca duplicados y usos indirectos antes de sugerir un recorte. |
| [07](https://x.com/theo/status/2136193763924226372) | Subió la factura de servicios. | [`$reducir-costos`](plugins/revisa/skills/reducir-costos/SKILL.md) relaciona consultas, tráfico y tareas con el consumo que podrías evitar. |
| [08](https://x.com/theo/status/2136193765660610755) | Se acumularon pendientes en GitHub. | [`$ordenar-github`](plugins/revisa/skills/ordenar-github/SKILL.md) separa duplicados, asuntos resueltos y problemas que todavía requieren atención. |
| [09](https://x.com/theo/status/2136193767246094538) | Hay pruebas que fallan solo a veces. | [`$depurar-pruebas`](plugins/revisa/skills/depurar-pruebas/SKILL.md) distingue pruebas inestables de las que sí detectan errores reales. |
| [10](https://x.com/theo/status/2136193768747589704) | Cada cambio tarda mucho en validarse. | [`$acelerar-ci`](plugins/revisa/skills/acelerar-ci/SKILL.md) identifica qué etapa de la integración continua retrasa al equipo y estima el ahorro mensual. |

## Instalar las diez

Elige **una** forma de instalación para evitar duplicados. Si probaste una skill suelta, puedes completar la colección con el primer método.

### Desde el chat de Codex

Copia el bloque completo. El instalador de Codex descarga las carpetas de las skills. No necesitas clonar el repositorio a mano.

```text
$skill-installer Instala para mi usuario las 10 skills de https://github.com/kaizentrick/codex-skills-es. Busca las subcarpetas de plugins/revisa/skills/ que contienen SKILL.md y pasa cada ruta al instalador. Conserva las que ya tenga. Verifica cuántas quedaron disponibles sin ejecutar las revisiones.
```

### Como paquete desde la terminal

Si usas la CLI de Codex con soporte para plugins y tienes Git, puedes instalar el paquete completo con estos dos comandos.

```sh
codex plugin marketplace add kaizentrick/codex-skills-es
codex plugin add revisa@kaizentrick-es
```

Con el paquete, Codex añade `revisa:` a los nombres. Por ejemplo, `$acelerar-app` se convierte en `$revisa:acelerar-app`. Puedes quitar el paquete con `codex plugin remove revisa@kaizentrick-es`.

<details>
<summary>Instalación manual para un solo proyecto, sin usar la terminal</summary>

1. [Descarga el ZIP](https://github.com/kaizentrick/codex-skills-es/archive/refs/heads/main.zip) y descomprímelo.
2. Abre la carpeta `plugins/revisa/skills`. Copia las carpetas de las skills que elijas dentro de `.agents/skills/` en la raíz de tu proyecto. Conserva cualquier carpeta existente del mismo nombre.
3. Comprueba que la ruta quede como `.agents/skills/acelerar-app/SKILL.md`. Conserva también la carpeta `agents` de cada skill. Abre ese proyecto en Codex.

</details>

## Ejemplos para copiar

Elige uno y cambia el contexto por el tuyo. Los ejemplos usan los nombres de las skills instaladas por separado.

```text
$conservar-historial ¿Qué historial de mis agentes se conserva en este equipo? Revisa solo fechas y configuración. No cambies nada.
```

```text
$medir-recursos Cuando corro dos tareas a la vez, mi computadora se traba. ¿Cómo compruebo si falta memoria o se satura el procesador?
```

```text
$medir-esperas Revisa los tiempos disponibles de este proyecto. ¿Qué herramienta me hizo esperar más esta semana?
```

```text
$acelerar-app Al abrir el catálogo, los productos tardan en aparecer. ¿Qué parte del recorrido debería medir primero?
```

```text
$evaluar-agentes Codex edita el archivo generado y pierdo el cambio al compilar. Diseña una prueba que detecte ese error.
```

```text
$detectar-codigo-sobrante Revisa si los dos cálculos del descuento hacen lo mismo. Busca un caso donde den resultados distintos.
```

```text
$reducir-costos Cada pedido dispara varias consultas. ¿Cuáles se podrían evitar y qué datos faltan para calcular el ahorro?
```

```text
$ordenar-github Revisa los reportes y las propuestas de cambio abiertas. ¿Cuáles están resueltos y cuáles bloquean a usuarios? No cierres ni comentes nada.
```

```text
$depurar-pruebas La prueba de fechas falla algunos lunes. ¿Qué comportamiento protege y cómo puedo reproducir el fallo?
```

```text
$acelerar-ci Revisa las validaciones que corren al subir un cambio. ¿Qué paso tarda más y cuánto ahorraríamos si lo aceleramos?
```

## ¿Qué acceso necesitan?

- **Para empezar**, basta con abrir tu proyecto en Codex. Las skills son instrucciones de texto y metadatos. No incluyen scripts de instalación, conectores ni credenciales.
- **Para medir**, algunas necesitan registros de tiempos, datos de uso o acceso de lectura a GitHub. Si faltan, pide que distinga lo observado de lo que todavía falta comprobar. Evita compartir conversaciones privadas, tokens o facturas completas.
- **Para cambiar algo**, indica el alcance. Por ejemplo, «Aplica solo el primer ajuste en local y corre la prueba relacionada. Muéstrame la diferencia». Si quieres limitar la revisión, usa los permisos de solo lectura de tu entorno. Las instrucciones de una skill no sustituyen esos permisos.

## Créditos

Adaptación independiente de KaizenTrick inspirada en [Theo](https://x.com/theo/status/2136193752117252340), quien también atribuye la idea de rendimiento a [@tobi](https://x.com/theo/status/2136193758953976207). Los ejemplos son ilustrativos. Los resultados dependen de cada proyecto.

[Guía oficial de skills de Codex](https://learn.chatgpt.com/docs/build-skills) · [Licencia MIT de esta adaptación](LICENSE)
