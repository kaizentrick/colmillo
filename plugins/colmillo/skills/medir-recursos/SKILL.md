---
name: medir-recursos
description: Investiga saturación de CPU, RAM y espacio de ejecución cuando varias tareas o agentes trabajan a la vez. Úsala para ajustar el paralelismo local, las compilaciones y los procesos de desarrollo.
---

# Medir CPU y memoria

Averigua cuántas tareas útiles puede terminar el equipo a la vez sin degradar el trabajo de las demás. Empieza con un diagnóstico.

## Trabajo con otros hilos

Puedes abrir un subagente para contrastar consumo de memoria y concurrencia sin iniciar cargas que compitan con la medición. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo investigar

1. Identifica tareas comparables del mismo proyecto. Revisa tiempos históricos y señales disponibles de falta de memoria, reinicios, espera de disco o competencia por CPU. Limita el historial a metadatos del proyecto. Si faltan registros, ofrece una medición local con datos de prueba.
2. Traza el árbol de procesos. Busca multiplicadores como dos agentes que inician cada uno una compilación con ocho trabajadores, servidores duplicados, observadores de archivos y cachés que se invalidan entre sí.
3. Si puedes hacer una prueba local sin efectos externos, compara la misma carga en serie y con concurrencia moderada. Mantén constantes revisión, entradas, equipo y estado de caché. Anota duración del lote, tareas terminadas por minuto, pico de memoria observado, CPU y errores. No sumes picos que ocurrieron en momentos diferentes.
4. Prueba una variable a la vez dentro del alcance autorizado. Considera limitar trabajadores por tarea, reutilizar compilaciones o escalonar pasos pesados. Detente si aparece presión de memoria o riesgo de interrumpir otras tareas. No termines procesos ajenos.
5. Comprueba que los resultados y las pruebas se mantienen. Si la evidencia apunta a espera de red, sepárala del consumo de CPU.

## Qué entregar

Ordena las opciones por beneficio y riesgo (alto, medio o bajo). Incluye evidencia, configuración actual y propuesta, cómo revertir y qué quedó sin medir. Si se solicitaron PR, separa las mejoras independientes e inicia cada descripción con `COMPUTE WINS`.

**Ejemplo.** Si cuatro tareas consumen toda la RAM, compara cuánto tarda en terminar el mismo lote con dos trabajadores por tarea. Una sola tarea más rápida puede empeorar el tiempo total.
