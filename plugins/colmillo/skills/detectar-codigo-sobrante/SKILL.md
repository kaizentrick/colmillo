---
name: detectar-codigo-sobrante
description: Audita en modo de lectura código duplicado, capas innecesarias, ramas aparentemente muertas y pruebas vacías. Úsala para decidir qué se podría simplificar y qué conviene conservar antes de borrar.
---

# Detectar código sobrante

Trabaja en modo de solo lectura. Para cada candidato, intenta demostrar que todavía hace falta. La apariencia del código no permite atribuirlo a una IA.

## Trabajo con otros hilos

Cuando haya dudas sobre un candidato, abre un subagente para defender su utilidad y rastrear consumidores que podrían pasar inadvertidos. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo revisar

1. Delimita la carpeta o el proyecto. Enumera archivos fuente y pruebas. Separa dependencias, archivos generados y contenido externo. Revisa completos los archivos dentro del alcance. Si debes hacerlo por lotes, registra los revisados, lo pendiente y dónde retomar.
2. Busca patrones concretos, como lógica repetida, funciones que solo delegan, compatibilidad sin consumidores aparentes, validaciones imposibles, comentarios que repiten la instrucción o pruebas sin una condición que pueda fallar. Usa ejemplos externos solo si ayudan a aclarar un patrón y sin compartir código privado.
3. Para cada hallazgo, identifica qué comportamiento se perdería al retirarlo. Busca llamadas directas e indirectas, registro por nombre, rutas, configuración, herramientas de compilación, exportaciones públicas, extensiones y consumidores externos. Revisa contratos, efectos secundarios e historial relevante. La ausencia de importaciones no basta.
4. Haz una segunda revisión desde la postura de quien necesita conservarlo. Si no puedes descartar un uso importante, clasifícalo como pendiente de comprobar. No propongas unir fragmentos parecidos si representan reglas distintas.
5. Agrupa por causa y une los rangos superpuestos de cada archivo al contar líneas. Separa lo eliminable de lo que necesitaría reemplazo. Reporta posibles errores funcionales aparte.

## Qué entregar

Empieza por el hallazgo de mayor confianza. Incluye archivo y líneas, evidencia a favor y en contra, riesgo, líneas únicas candidatas y una prueba concreta antes de quitarlo. Indica la cobertura de la revisión. Si no hallaste nada defendible, dilo.

**Ejemplo.** Una función sin importaciones aparece por nombre en la configuración de tareas nocturnas. Consérvala y señala dónde se registra.
