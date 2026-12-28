---
name: acelerar-ci
description: Analiza flujos de integración continua (CI) para reducir la espera de cada cambio y los minutos facturados. Úsala para revisar dependencias, caché, paralelismo y ahorro mensual sin perder controles.
---

# Acelerar la integración continua

Mide por separado cuánto espera el equipo y cuántos recursos paga. Evalúa si es viable reducir la espera a la mitad o a una cuarta parte, sin prometer ese resultado.

## Trabajo con otros hilos

Puedes abrir un subagente para reconstruir las dependencias y contrastar cuánto tiempo se ahorraría con una distribución distinta. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo investigar

1. Identifica los flujos y verificaciones obligatorios. Agrupa ejecuciones comparables por evento, plataforma y tamaño del cambio. Anota periodo, muestra, tasa de reintentos, cola, preparación, ejecución y tiempo hasta el último resultado requerido. Separa cancelaciones y fallos tempranos.
2. Reconstruye las dependencias entre tareas. Señala la cadena que determina la hora de término. Suma por separado los minutos de los ejecutores sujetos a cobro. Si solo hay archivos de configuración, describe dependencias y mediciones pendientes.
3. Busca instalaciones repetidas, cachés ineficaces, compilaciones duplicadas, lotes desiguales y pasos independientes que podrían correr a la vez. Considera límites de concurrencia, tiempo de arranque e invalidación de caché. Preserva permisos, controles obligatorios, aislamiento y cobertura de plataformas.
4. Compara un cambio por vez con la misma carga y caché fría y caliente cuando proceda. Si conviene comparar otros ejecutores, usa precios vigentes verificados y restricciones del proyecto. No actives servicios de pago ni dispares corridas remotas sin autorización.
5. Calcula la reducción como `(antes − después) / antes × 100` si la base es positiva. Para 30 días, multiplica la diferencia por ejecución por el volumen comparable. Calcula el costo con minutos facturables, redondeo, tarifas y cuotas incluidas. Señala los supuestos y separa proyecciones de mediciones.

## Qué entregar

Ordena las mejoras por tiempo recuperado y riesgo. Si se aprobaron PR, prepara uno por mejora con `CI Win` al inicio, duración anterior y nueva, reducción porcentual, ahorro a 30 días, riesgo y cómo revertir. Verifica los controles y deja cualquier fusión sujeta a autorización.

**Ejemplo.** Dos trabajos independientes de 6 y 4 minutos en serie tardan 10. En paralelo podrían terminar en 6 si arrancan juntos. Aun así consumirían 10 minutos de ejecución en total.
