---
name: depurar-pruebas
description: Identifica pruebas inestables, redundantes o incapaces de detectar una regresión y protege las que ya atraparon errores. Úsala para depurar una batería de pruebas lenta antes de recortarla.
---

# Depurar las pruebas

Determina qué comportamiento protege cada prueba y cuánto tiempo cuesta. Empieza clasificando, sin borrar ni desactivar pruebas.

## Trabajo con otros hilos

Puedes abrir un subagente para intentar reproducir un fallo intermitente o demostrar que una prueba aparentemente redundante protege un caso distinto. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo investigar

1. Registra versión, entorno, duración de la batería y tiempo total de integración continua (CI). Separa fallos del producto, del entorno y de la propia prueba. Busca fallos alternados sobre el mismo código y las mismas entradas.
2. Revisa los últimos 30 días disponibles de resultados en PR y ejecuciones locales del proyecto. Identifica qué pruebas detectaron errores reales, con referencia a la corrección cuando exista. Protege esas pruebas o exige una sustitución de valor equivalente. Que una prueba siempre pase no demuestra que sea inútil.
3. Para explorar inestabilidad, aprovecha ejecuciones existentes. Si es viable y está autorizado, repite la batería hasta diez veces en un entorno aislado. Registra orden, semilla, duración y resultado. Acota el ensayo si hay costo, efectos externos o recursos insuficientes e informa el tamaño de la muestra.
4. Clasifica en conservar, corregir, simplificar o candidata a retirar. Revisa condiciones que siempre pasan, comprobaciones duplicadas, simulaciones que devuelven lo mismo que se verifica y pruebas del framework que no cubren una decisión del proyecto.
5. Para cada retiro propuesto, identifica un error concreto que debería detectar y qué otra prueba lo atraparía. Si puedes experimentar en una copia aislada, introduce un fallo controlado, observa qué pruebas fallan por el motivo esperado y descarta el cambio temporal. La cobertura por líneas no demuestra equivalencia.

## Qué entregar

Resume decisiones por archivo, evidencia, riesgo de perder protección y ahorro esperable. Si se autorizó aplicar cambios, compara las mismas mediciones antes y después y ejecuta los casos protegidos. Si la CI tarda igual, identifica el paso que sigue limitándola. Agrupa los cambios en un PR solo si se pidió publicarlo.

**Ejemplo.** Una prueba de fechas que falla a medianoche puede descubrir un error de zona horaria. Fija el reloj en el entorno de prueba y confirma el comportamiento antes de decidir si se retira.
