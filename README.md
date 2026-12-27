<img src="plugins/colmillo/assets/icon.png" width="96" alt="Tigre dientes de sable de Colmillo">

# Colmillo

**Revisa tu app y descubre qué conviene arreglar primero.** Funciona en español con Claude Code y Codex.

Puedes empezar aunque nunca hayas programado y tu app parezca funcionar bien. Abre el proyecto y usa `auditar`. Colmillo revisa para qué sirve tu app, sigue los pasos que daría una persona al usarla y te explica dónde podría atorarse.

La primera revisión es de solo lectura. Te dice qué pudo comprobar, qué quedó pendiente y cómo saber si una mejora realmente funciona.

**[Instalar en Claude Code](#claude-code) · [Instalar en Codex](#codex) · [Usar Claude en la web](#claude-en-la-web) · [Ver las 10 revisiones](#las-10-revisiones)**

## Cómo empezar

Elige la herramienta que ya usas. Solo necesitas instalar Colmillo una vez. Después, abre la carpeta de tu app y pide la revisión en el chat.

### Claude Code

Pega este comando en el chat de Claude Code.

```text
/plugin install colmillo --marketplace kaizentrick/colmillo
```

Cuando termine, escribe `/reload-plugins` o inicia una sesión nueva. Luego pega esto.

```text
/colmillo:auditar
```

### Codex

Si usas la app de Codex, puedes pedirle que instale el paquete. Copia este mensaje en el chat.

```text
Instala el plugin Colmillo de https://github.com/kaizentrick/colmillo para mi usuario. Usa la CLI de Codex para agregar kaizentrick/colmillo como marketplace e instalar colmillo@kaizentrick-es. Si ya lo tengo, verifica que esté activo. Confirma que aparece la skill colmillo:auditar. No cambies mi proyecto.
```

<details>
<summary>Si usas Codex desde la terminal, ejecuta estos dos comandos</summary>

```sh
codex plugin marketplace add kaizentrick/colmillo
codex plugin add colmillo@kaizentrick-es
```

</details>

Abre una conversación en tu proyecto y pega esto. Si la skill aún no aparece, reinicia Codex.

```text
$colmillo:auditar
```

### Claude en la web

1. [Descarga Colmillo para Claude](https://github.com/kaizentrick/colmillo/releases/download/v1.1.0/colmillo.zip). Deja el ZIP tal como está.
2. En [Plugins de Claude](https://claude.ai/plugins), elige **Añadir → Subir plugin** (*Add → Upload plugin*) y selecciona el ZIP. Si tu cuenta solo ofrece subir una skill, usa [la auditoría individual](https://github.com/kaizentrick/colmillo/releases/download/v1.1.0/auditar.zip).
3. Abre un chat, comparte lo que quieras revisar y escribe «Usa Colmillo para revisar mi app. Explícame qué mejorarías primero y por qué».

Claude en la web solo puede revisar lo que le compartas o pueda abrir. Puedes empezar con capturas sin datos personales, un enlace público o archivos del proyecto. Evita subir contraseñas, claves o información de clientes.

## Qué vas a recibir

Colmillo te explica qué revisó, qué funcionó y qué le dio motivos para recomendar un cambio. Ordena hasta tres prioridades por su efecto en las personas que usan tu app. Si falta información para confirmar un problema, te dice cómo comprobarlo.

**Prueba con una app de citas ficticia**

> El formulario dice «Cita confirmada» incluso cuando ya no hay lugares. Una persona podría ir hasta el negocio sin tener cita. Empezaría por mostrar la respuesta real del sistema y conservar el correo cuando falle el envío. Para comprobarlo, simula tres casos distintos. La solicitud queda pendiente, se agotan los lugares o falla el servicio.

Tú decides si quieres aplicar algún cambio. Puedes pedirle al asistente que corrija solo el primer punto, lo pruebe y te enseñe el resultado antes de publicar.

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

## Alcance y permisos

Colmillo usa las herramientas que ya tienes. Una captura permite revisar lo que se ve en pantalla. Para medir tiempos se necesita una ejecución o registros. Para calcular dinero hacen falta precios y consumo. Si no das acceso a GitHub, también puedes compartir una lista de pendientes sin información privada.

La auditoría general no modifica el proyecto. Las revisiones especializadas pueden ayudarte a aplicar cambios si se lo pides. La instalación no concede acceso adicional a tus cuentas. Puedes limitar la revisión desde los permisos de tu herramienta.

<details>
<summary>Instalar una sola skill o usarla en un único proyecto</summary>

[Descarga el código del repositorio](https://github.com/kaizentrick/colmillo/archive/refs/heads/main.zip) y descomprímelo. En `plugins/colmillo/skills/` encontrarás una carpeta por skill. Copia la que te interese completa a `.claude/skills/` para Claude Code o a `.agents/skills/` para Codex, dentro de tu proyecto. Evita sobrescribir una carpeta existente.

Una skill suelta se usa sin el prefijo del plugin. Por ejemplo, `/auditar` en Claude Code o `$auditar` en Codex. Evita instalarla dos veces en la misma herramienta.

</details>

<details>
<summary>Si ya tenías la primera versión de Codex</summary>

Las skills sueltas que ya instalaste conservan sus nombres. Si instalaste el plugin anterior `revisa@kaizentrick-es`, quítalo con `codex plugin remove revisa@kaizentrick-es`. Actualiza el catálogo con `codex plugin marketplace upgrade kaizentrick-es` e instala `codex plugin add colmillo@kaizentrick-es`.

</details>

## De dónde salió Colmillo

KaizenTrick adaptó al español las diez ideas del [hilo de Theo](https://x.com/theo/status/2136193752117252340) y añadió la auditoría general para quienes prefieren empezar sin elegir una revisión. Theo atribuye la idea de rendimiento a [@tobi](https://x.com/theo/status/2136193758953976207).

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
