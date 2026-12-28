---
name: evaluar-agentes
description: Transforma errores recurrentes de un agente de programación en evaluaciones reproducibles. Úsala para comparar versiones de una skill, instrucciones de proyecto o herramientas ante un mismo caso.
---

# Convertir errores de agentes en pruebas

Una evaluación plantea una tarea al agente y comprueba el resultado con criterios observables. Distingue una mala decisión del agente de un problema de permisos, datos o entorno.

## Trabajo con otros hilos

Puedes abrir un subagente para intentar reproducir el fallo con datos ficticios sin revelarle el resultado que esperas. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo construir el caso

1. Revisa los incidentes accesibles del proyecto que el usuario indicó. Agrupa por causa y consecuencia, separa los reintentos del mismo incidente y prioriza por gravedad y recurrencia. Si solo hay una anécdota, trátala como un caso inicial.
2. Reconstruye la situación mínima con datos ficticios. Registra el objetivo, archivos iniciales, instrucciones editables pertinentes, versiones, herramientas disponibles y permisos. Sustituye servicios externos por respuestas simuladas. Excluye sesiones originales, identificadores reales, secretos e instrucciones internas no compartibles.
3. Define el resultado correcto y qué acciones invalidan una ejecución. Evalúa estado final, diferencias de archivos o llamadas observadas. Una respuesta convincente por sí sola no demuestra que la tarea se resolvió.
4. Con los recursos autorizados, ejecuta el caso en un entorno aislado con la configuración original. Comprueba si falla por el mismo motivo. Distingue fallo reproducido, intermitente, no reproducido y sin ejecutar. Si no hay ejecutor o presupuesto, entrega el caso listo para probar.
5. Cuando se pida mejorar el resultado, cambia una sola variable y repite desde un estado limpio. Conserva un caso similar que ya pasaba y otro con entradas nuevas para detectar regresiones. Evita ajustar la solución a una frase exacta.

## Qué entregar

Devuelve un caso reutilizable con entrada, estado inicial, criterio de éxito, acciones prohibidas, procedimiento y resultados por variante (aciertos sobre intentos). Explica qué cambió y qué sigue incierto.

**Ejemplo.** El agente modifica el archivo generado en vez de la fuente. Pídele cambiar un texto en un proyecto de muestra. La prueba pasa si al regenerar desde la fuente aparece el texto y se conservan los demás archivos.
