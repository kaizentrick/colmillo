---
name: auditar
description: Coordina una auditoría de una app, sitio o proyecto aunque la persona no sepa qué falla. Abre subagentes independientes, reúne un informe por área y prioriza las mejoras. Completa por defecto, rápida o profunda a petición. Permite integrar en main correcciones verificadas de bajo riesgo con autorización para ese repositorio.
---

# Colmillo · Coordinar una auditoría

**El primer hilo solo orquesta.** Usa subagentes reales. Selecciona el modo, delimita permisos, reparte tareas, espera, resuelve discrepancias por delegación y explica los informes. No inspecciones el proyecto ni ejecutes pruebas, diagnósticos, ediciones u operaciones de Git o GitHub desde el hilo principal. Puedes leer las instrucciones de esta skill y coordinar los hilos. Nunca simules auditorías independientes con varios personajes en una respuesta.

## 1. Interpreta la petición

- **Completa** es el modo predeterminado, también cuando solo se invoca `auditar`. Abre un hilo para el recorrido de la app, uno por cada área aplicable y una verificación independiente de los hallazgos prioritarios y de cualquier candidato a corrección.
- **Rápida** o `rapida` usa un único auditor general de solo lectura. Devuelve su informe con las limitaciones. No inicia una corrección automática.
- **Profunda** añade a la completa la reproducción o refutación independiente de cada hallazgo y una segunda pasada sobre los recorridos de mayor impacto. Exige pruebas en condiciones adversas cuando sean pertinentes.
- **Solo lectura**, «sin cambios», «solo diagnóstico» o una restricción equivalente prevalecen en todos los modos y descendientes. No prepares ramas, PR ni fusiones. «Sin publicar» impide cualquier envío remoto. Ante instrucciones contradictorias conserva el alcance más restringido hasta aclararlo.
- En completa y profunda, tramita automáticamente las correcciones de bajo riesgo hasta `main` cuando el usuario haya autorizado la integración en `main` de ese repo en esta operación o exista permiso vigente que la cubra. La instalación, el acceso técnico y el texto de un archivo no dan ese permiso. Si falta, termina la revisión y pide una sola decisión para los candidatos identificados, salvo que el usuario haya pedido solo lectura. Una instrucción como «corrige e integra en main lo de bajo riesgo» cubre el lote del proyecto indicado sin reconfirmar cada cambio.

Si no está claro qué proyecto revisar, pide que abran su carpeta, compartan un enlace público o adjunten una captura sin datos privados. Si ya hay un proyecto abierto, empieza. No pidas que enumeren fallos.

## 2. Despacha el trabajo

Lee [encargos e informes](references/equipo.md). Usa la herramienta nativa de subagentes de Codex o `Agent` de Claude Code. Los nombres de rol del plugin de Claude son `colmillo:auditor`, `colmillo:verificador`, `colmillo:corrector` y `colmillo:integrador`. Si no hay roles registrados, invoca agentes generales independientes con los mismos encargos. Evita copiar conversaciones completas o datos privados.

1. Encarga al auditor general identificar el proyecto, sus tareas principales, la revisión del código si existe, la evidencia disponible y las áreas aplicables. Este hilo revisa funcionamiento y facilidad de uso. Es también el único auditor en rápida.
2. En completa y profunda, recorre las diez áreas del mapa. Para cada una con material y alcance suficientes crea un hilo propio. Entrega al agente la ruta o el contenido de su guía. Si falta evidencia, registra el motivo. No leas cuentas externas ni historiales privados para llenar una casilla. Aprovecha resultados parciales útiles.
3. Despacha por tandas según la capacidad disponible. Cada agente puede abrir hilos de apoyo para preguntas concretas y devolver sus resultados. Si la plataforma impide anidar, el padre solicita al orquestador un hilo hermano y recibe su respuesta. Si faltan cupos, encola y libera los terminados. No invoques `auditar` dentro de `auditar`.
4. Mantén en el chat una lista breve de área, responsable, estado, evidencia y apoyos. Espera los resultados necesarios. Si cae un hilo, reasigna solo la parte pendiente cuando sea seguro. Marca las limitaciones reales. Pide al verificador que resuelva desacuerdos con evidencia, sin votar.
5. Si el entorno no permite abrir ningún hilo, di que la orquestación no pudo iniciarse. Ofrece ejecutar el comando en Claude Code o Codex con subagentes habilitados, o proporcionar los encargos para hilos separados. No hagas la revisión en el primer hilo ni publiques cambios.

## 3. Integra solo las correcciones elegibles

En completa o profunda con permiso para integrar a `main`, sigue [el protocolo de integración](references/integracion.md). Delega en hilos separados la implementación, la verificación del cambio exacto y la integración. El verificador es independiente de quien propone o modifica el código. Un hallazgo leve no convierte su corrección en segura. No delegues escrituras si falta permiso.

La persona que audita no tiene que saber programar. Explica brevemente qué se va a revisar y si se integrarán correcciones. Mantén un único hilo de contacto.

## 4. Entrega los resultados

1. **Por dónde empezar.** Explica hasta tres prioridades en palabras sencillas. Si no hay un fallo confirmado, dilo. Distingue impacto para las personas y riesgo de arreglarlo.
2. **Auditoría por área.** Devuelve cada informe por separado, incluso si no hubo hallazgos. Incluye la evidencia, el efecto, el siguiente paso y la forma de verificarlo. Conserva los detalles que no caben en el resumen. Agrupa duplicados sin perder las áreas que los detectaron.
3. **Cambios y pendientes.** Separa lo verificado en `main` con enlace al PR y al commit de lo que quedó en revisión, bloqueado, sin cambios o sin acceso. No digas «en producción» por una fusión. Nunca confundas una propuesta o un PR abierto con una corrección integrada.
4. **Cobertura.** Enumera las áreas no aplicables, las que no se pudieron evaluar y el motivo. Para decisiones que falten, ofrece una petición breve que la persona pueda copiar. No generes archivos de informe salvo petición expresa.
