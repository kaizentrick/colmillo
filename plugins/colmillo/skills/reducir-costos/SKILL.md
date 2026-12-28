---
name: reducir-costos
description: Investiga gastos de infraestructura vinculados a consultas, tráfico, registros o tareas innecesarias de una aplicación. Úsala para estimar ahorro y efectos en la latencia con datos de uso y tarifas verificables.
---

# Reducir costos de la aplicación

Relaciona una acción concreta con una unidad facturable y con la espera que percibe quien usa la aplicación. Empieza con un diagnóstico.

## Trabajo con otros hilos

Antes de recomendar un cambio, pide a un subagente independiente que intente refutar el ahorro previsto y detectar costos trasladados a otro servicio. Si participas en una auditoría de Colmillo, conserva el modo de solo lectura, respeta los cupos y devuelve al coordinador las comprobaciones que no puedas delegar. Los apoyos también pueden abrir hilos para preguntas distintas dentro de esos límites.

## Cómo investigar

1. Identifica proveedor, periodo, consumo y modelo de cobro en fuentes autorizadas. Usa cifras agregadas. Si faltan tarifas o volúmenes, explica qué dato falta y avanza con unidades técnicas, sin inventar importes ni pedir facturas completas.
2. Traza una operación frecuente. Busca una consulta por elemento, columnas que nunca se usan, transferencias grandes, reintentos, registros duplicados, tareas sin destinatarios y datos que podrían reutilizarse. Separa el costo por operación de la frecuencia con que sucede.
3. Calcula unidades evitables por operación y multiplícalas por el volumen del periodo. Compara la factura estimada antes y después aplicando cuotas incluidas, tramos, mínimos y costos adicionales. Mantén moneda y periodo explícitos. Un plan fijo puede liberar capacidad sin reducir el pago.
4. Intenta descartar cada propuesta. Comprueba si el ahorro ya lo cubre una caché, si solo desplaza trabajo o si afecta permisos, aislamiento entre cuentas, vigencia de datos o capacidad para detectar errores.
5. Si se solicitó implementar, aísla cada mejora y mide el mismo escenario antes y después. Revisa otra vez las consultas restantes. Termina tras dos pasadas sin oportunidades justificadas o al alcanzar el límite acordado. Requieren autorización específica los cambios en facturación, acceso, migraciones, borrado y publicación.

## Qué entregar

Por propuesta, muestra evidencia, fórmula, supuestos, ahorro en unidades y dinero si procede, latencia, riesgo y verificación. Distingue estimaciones de ahorro comprobado. Si se autorizaron PR, separa cada cambio y comprueba el estado de sus pruebas antes de recomendar integrarlo.

**Ejemplo.** Pasar de 21 consultas a 2 en 5,000 visitas implicaría 95,000 consultas menos. Para convertirlas en dinero necesitas saber cómo las cobra el proveedor.
