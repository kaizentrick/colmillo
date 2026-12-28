---
name: acelerar-app
description: Localiza y mide cuellos de botella que afectan a quien usa una aplicación, desde el arranque hasta una interacción lenta. Úsala para buscar mejoras grandes y comprobar su efecto de extremo a extremo.
---

# Acelerar la aplicación

Elige una acción observable y define su inicio y su final. Por ejemplo, desde que alguien abre el catálogo hasta que puede seleccionar un producto. Trata una mejora de 10 veces como una hipótesis que puedes descartar.

## Trabajo con otros hilos

Puedes abrir un subagente para medir de forma independiente el tramo más lento y otro para contrastar una explicación alternativa. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo investigar

1. Define el escenario, dispositivo, versión, volumen de datos y métrica. Separa arranque en frío y uso con caché. Establece una referencia repetible en un entorno de prueba. Si solo tienes código, entrega hipótesis con instrucciones de medición y evita presentar tiempos inventados.
2. Reconstruye el recorrido con una traza o perfil. Examina arranque, renderizado, red, consultas, memoria y tareas de fondo. Distingue trabajo en paralelo de pasos que sí retrasan la interacción. Calcula cuánto se ganaría como máximo si desapareciera cada paso sospechoso.
3. Busca una explicación alternativa para la mayor demora. Prueba descartarla antes de modificar código. Si la primera hipótesis falla, revisa el siguiente componente medible. Cierra la búsqueda al agotar las hipótesis sustentadas o el presupuesto acordado.
4. Si se pidió implementar, aísla cada cambio. Compara la misma acción con y sin el ajuste, repite las mediciones y comprueba resultados, errores y consumo. Prueba las condiciones adversas pertinentes, como muchos datos, un equipo lento, red intermitente o una reconexión.
5. Revisa que la espera no se haya trasladado a la interacción siguiente. Si se autorizaron PR, prepara uno por mejora independiente con el encabezado `10WH (10x Win Hunt)`.

## Qué entregar

Ordena por impacto para el usuario y riesgo. Incluye escenario reproducible, mediciones antes y después si existen, número de corridas, limitaciones y forma de revertir.

**Ejemplo.** Si una consulta tarda 100 ms dentro de una operación de 2 s, aun eliminarla por completo solo ahorraría hasta 5 % del tiempo total.
