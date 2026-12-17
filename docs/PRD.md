# Gastos mensuales · MVP de escritorio

El usuario importa extractos de Wise y Revolut y revisa cuánto gastó por categoría y mes. Elegir un rango inclusivo de fechas. Consolidar EUR y USD en euros con una tasa manual para el período y redondear cada gasto a céntimos. Mostrar importes originales en el detalle. Conservar movimientos y correcciones en el navegador y permitir respaldos. Usar datos ficticios en desarrollo.

El asistente registra gastos y corrige categorías con confirmación. Ante varias coincidencias se elige el movimiento. No aprende reglas ni responde consultas. Las transferencias propias requieren revisión. Contar el fondeo confirmado como Pagos tarjeta Santi en la fecha de salida, sin desglosar compras ni sumar la recepción. Excluir otras transferencias internas.

## Prueba de aceptación
Importar dos extractos de ejemplo dos veces. Comprobar que los totales no se duplican. Reclasificar una transferencia a Sol como Alquiler y comprobar que el total se conserva. Agregar un café de 3 EUR y verificar que el total consolidado aumenta 3 EUR. Recargar y consultar el mes anterior. Verificar la restauración en un navegador vacío.
