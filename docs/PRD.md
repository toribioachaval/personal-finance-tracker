# Gastos mensuales · MVP de escritorio

El usuario importa extractos de Wise y Revolut y revisa cuánto gastó por categoría y mes. Elegir un rango inclusivo de fechas. Consolidar EUR y USD en euros con una tasa manual para el período y redondear cada gasto a céntimos. Mostrar importes originales en el detalle. Conservar movimientos y correcciones en el navegador y permitir respaldos. Usar datos ficticios en desarrollo.

El asistente registra gastos y corrige categorías con confirmación. Ante varias coincidencias se elige el movimiento. No aprende reglas ni responde consultas. Excluir el fondeo de Revolut como Transferencia interna. En transferencias propias sin banco explícito, inferir Lead Bank si llegan USD y Revolut si llegan EUR. Si falta la moneda de destino, usar la de origen. Respetar las correcciones manuales. Contar los envíos a Lead Bank como Pagos tarjeta Santi en la fecha de salida, sin desglosar compras ni sumar la recepción. Excluir inversiones de Gastos y agrupar sus débitos en EUR por mes en Inversiones. Los retiros se incluyen en Efectivo. Excluir transferencias marcadas manualmente como internas. Al editar por lista o asistente, actualizar el total y el gráfico al instante sin recargar, perder la posición de lectura ni cambiar filtros.

## Prueba de aceptación
Importar dos extractos de ejemplo dos veces. Comprobar que los totales no se duplican. Reclasificar una transferencia a Sol como Alquiler y comprobar que el total se conserva. Agregar un café de 3 EUR y verificar que el total consolidado aumenta 3 EUR. Recargar y consultar el mes anterior. Verificar la restauración en un navegador vacío.

## Registro manual
El formulario guarda en un clic un monto positivo con hasta dos decimales, categoría y fecha. Propone EUR y hoy. Admite USD. Si el gasto queda fuera del rango visible, muestra su mes.

El asistente propone un movimiento antes de guardarlo. Si solo se indica un mes, utiliza su ocurrencia más reciente salvo que se especifique el año. El gasto queda sin día y solo se suma en rangos que cubren el mes completo. «800 más» agrega otro gasto. Los reembolsos siguen excluidos.

## Interpretación opcional con IA

El usuario elige cuándo enviar una frase a OpenAI. El servidor valida la respuesta estructurada y el navegador busca coincidencias en el período visible. Las acciones disponibles son proponer un alta, proponer una recategorización o pedir aclaración. No se permiten operaciones masivas. Sin coincidencias o ante una respuesta incompleta, se conserva el historial sin cambios. La edición posterior del texto invalida cualquier propuesta anterior. El formulario y las reglas locales funcionan sin acceso a la API.

## Revisar el período

Ordenar primero los gastos sin categoría y ofrecer un acceso directo a su lista. El selector de categoría limita los movimientos sin modificar el resumen. Detectar transferencias de alquiler por destinatario y Celebreak como Deporte. Mantener las ediciones explícitas incluso al restaurar respaldos.

La versión privada en Sites usa la identidad de ChatGPT y una base D1, separada del historial de la Mac. Se inicia vacía. Descargar el respaldo en la Mac y restaurarlo una vez en el sitio privado. La restauración reemplaza el historial. La tasa se configura en cada navegador. La integración opcional con OpenAI sigue disponible en la versión local.
