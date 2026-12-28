---
name: medir-esperas
description: Cuantifica el tiempo que los agentes pasan esperando búsquedas, comandos, pruebas y otras herramientas. Úsala para priorizar mejoras de latencia del flujo de trabajo.
---

# Medir esperas de herramientas

Busca qué parte del tiempo de una sesión se puede recuperar. Una llamada muy lenta que corre en segundo plano puede importar menos que una espera breve repetida cien veces.

## Trabajo con otros hilos

Puedes abrir un subagente para reconstruir los intervalos de espera y contrastar si realmente bloquean el siguiente paso. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo investigar

1. Delimita proyecto, periodo y sesiones accesibles. Usa nombres de operaciones, marcas de inicio y fin, estado y dependencias. Excluye argumentos sensibles, respuestas privadas, texto de conversaciones y pausas humanas. Si faltan tiempos, identifica qué habría que instrumentar.
2. Agrupa llamadas equivalentes. Separa arranque, ejecución, red, reintentos y esperas por permisos cuando los datos lo permitan. Cuenta frecuencia, fallos, mediana y valores extremos. Indica cuántos casos sustentan cada cifra.
3. Calcula por separado la suma de duraciones, la unión de intervalos y el tiempo que efectivamente bloqueó el siguiente paso. Si desconoces dependencias, señala un límite superior. Evita atribuir los huecos entre llamadas a una herramienta sin evidencia.
4. Busca repeticiones evitables, consultas que se pueden agrupar, filtros más selectivos y trabajo independiente que admita concurrencia limitada. Para evaluar una mejora de 10 veces en una llamada, calcula cuánto afectaría a la sesión completa.
5. Si se autorizó implementar, compara entradas y salidas equivalentes en varias corridas. Conserva permisos, frescura de datos y manejo de errores. No repitas llamadas con costo o efectos externos para medirlas sin autorización.

## Qué entregar

Señala primero la operación que más tiempo recuperaría. Incluye frecuencia, espera observada, ahorro posible, confianza, riesgo y forma de comprobarlo. Si se pidieron PR, encabeza cada descripción con `TOOL CALL WINS`.

**Ejemplo.** Dos llamadas de 8 y 5 segundos que empiezan juntas suman 13 segundos de trabajo. Si el siguiente paso espera ambas, el bloqueo dura 8 segundos. Acelerar solo la segunda no adelanta ese paso.
