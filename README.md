# Saldo

Panel de gastos personales para una computadora. Importa movimientos de Wise y Revolut, admite registros manuales y muestra gastos por categoría en euros. Los datos se guardan en el navegador.

## Primera prueba

1. Instalá [Node.js](https://nodejs.org/) 22 o 24. Node.js ejecuta JavaScript fuera del navegador. Permite que la clave de OpenAI quede en tu computadora, fuera del código de la pantalla.
2. Abrí una terminal en la carpeta del proyecto y ejecutá `node server.mjs`. No hace falta instalar paquetes para ejecutar la aplicación.
3. Abrí [Saldo local](http://127.0.0.1:3141) y usá siempre esa dirección con el mismo perfil de navegador. Para detener el servidor, pulsá Ctrl+C en la terminal.
4. Importá los dos archivos ficticios de `examples/`. Con la tasa de ejemplo de 0,92 EUR por USD, el período completo suma 1.136 EUR. Volvé a importarlos y comprobá que el total se mantiene.
5. Escribí «La transferencia a Sol fue por el alquiler» y pulsá **Revisar**. Elegí el movimiento. El total se mantiene y 800 EUR pasan a Alquiler.

Abrir directamente `index.html` permite probar la interfaz sin servidor. El almacenamiento de archivos abiertos así depende del navegador. Para conservar el historial preferí la dirección local.

## Conservar tus datos

La demo, el archivo HTML, localhost y 127.0.0.1 tienen historiales separados. Un cambio de dirección, perfil o puerto puede mostrar un historial vacío. En modo privado el historial puede desaparecer al cerrar la ventana.

Para cambiar de instalación, descargá un respaldo desde la anterior. Antes de restaurarlo, guardá también una copia del historial actual. Restaurar reemplaza todos los movimientos. Revisá las fechas y la tasa manual, que se guarda aparte. No mezcles una demo con movimientos ficticios y un historial real.

Los respaldos y el almacenamiento local están sin cifrar. Pueden incluir filas completas de los extractos. Guardalos en un lugar privado fuera del repositorio. Evitá usar dos pestañas para editar al mismo tiempo.

## Asistente opcional con OpenAI

**Revisar** interpreta reglas locales. **Interpretar con OpenAI** aparece en el servidor local al configurar una clave. Solo usa la API al pulsarlo. Cada solicitud puede tener coste, independiente de ChatGPT. El servidor limita las solicitudes a diez por minuto. No es un límite de gasto. Consultá [precios](https://openai.com/api/pricing/) y configurá alertas de uso antes de activarlo.

### Inicio por sesión

Con Node.js 22 o 24 instalado, ejecutá `node iniciar.mjs` en la carpeta del proyecto. Pegá la clave en la terminal cuando se indique y pulsá Enter. La entrada permanece oculta. La aplicación no escribe la clave en disco. Abrí http://127.0.0.1:3141 y usá **Interpretar con OpenAI** para una primera prueba con una frase ficticia. Se cobra la llamada aunque canceles la propuesta. Pulsá Ctrl+C en la terminal para finalizar. Para usar solo las reglas locales, pulsá Enter sin clave.

### Configuración persistente opcional

1. Obtené una clave de proyecto en [OpenAI](https://platform.openai.com/api-keys). No la envíes al chat.
2. Detené el servidor y creá un archivo local llamado `.env` junto a `server.mjs`. Es un archivo de texto para configuración privada. Escribí una línea con `OPENAI_API_KEY=` seguida de tu clave. Git ignora ese archivo. No lo compartas.
3. Ejecutá `node --env-file=.env server.mjs` y recargá la página. Para volver al modo local, detené el servidor y ejecutá `node server.mjs` sin una clave en el entorno.
4. Con datos ficticios probá «Me olvidé de sumar 30 euros del dentista en abril de 2025». Verificá fecha, categoría e importe. Cancelá y comprobá que el total no cambia. Repetí y confirmá. Después probá «Lo del dentista va en Otros». La búsqueda se limita al período visible.

**Privacidad.** El servidor recibe la frase de hasta 500 caracteres. OpenAI recibe esa frase, la fecha local del servidor, instrucciones fijas y las categorías disponibles. No se adjuntan archivos, movimientos, saldos ni coincidencias. Lo que escribas en el campo sí se transmite. Evitá nombres completos, números de cuenta y otros datos sensibles. Se usa `store: false`, que no garantiza retención cero. Consultá la [política de datos de la API](https://platform.openai.com/docs/guides/your-data).

El servidor solo escucha en la computadora local. Carece de autenticación de usuarios. No lo expongas a internet. La IA puede equivocarse. Todas las propuestas requieren confirmación y solo el navegador modifica movimientos.

## Diagnóstico

| Síntoma | Qué revisar |
|---|---|
| No aparece la opción de OpenAI | Verificá la dirección, el nombre exacto de .env y reiniciá el servidor con la configuración. |
| Error de clave o límite | Revisá permisos, vigencia de la clave, acceso a gpt-4.1-mini, saldo y límites en la plataforma. Usá el formulario mientras tanto. |
| No aparece el gasto | Revisá el rango de fechas. Las entradas sin día requieren el mes completo. |
| El resultado difiere del extracto | Revisá las transferencias internas, las devoluciones excluidas y la tasa manual aplicada al período. |
| Puerto ocupado | Cerrá la instancia anterior de Saldo antes de reiniciar. |

## Pruebas

Ejecutá `node --test` desde la carpeta principal. Las pruebas usan respuestas simuladas y no requieren una clave. Para comprobar la interfaz de forma opcional, usá Python con Playwright y Chromium instalados y ejecutá `python tests/browser.py` con el puerto 3141 libre. Playwright controla un navegador aislado para simular interacciones de usuario. La prueba inicia su propio servidor sin clave y simula las respuestas de IA.

## Evaluar las frases del asistente

Los veinte ejemplos ficticios repartidos entre `eval/cases.json` y `eval/variants.json` usan el 1 de marzo de 2026 como referencia. Así «ayer» siempre significa 28 de febrero y «en abril» hace referencia a abril de 2025. Son casos de regresión para detectar errores conocidos. La puntuación no estima el rendimiento con frases nuevas.

- **Modo local.** Ejecutá `python tests/evaluate_local.py` con los mismos requisitos de navegador que la prueba anterior. Se confirma cada propuesta en un perfil temporal. Para altas se comprueban fecha, importe, moneda y categoría. Para correcciones se comprueba qué movimiento cambia. En los casos ambiguos o fuera de alcance se espera un mensaje sin una acción disponible.
- **OpenAI, opcional y de pago.** Con la clave configurada en .env, ejecutá `node --env-file=.env eval/openai.mjs --live`. Realiza hasta diez solicitudes con las frases del archivo, sin leer el historial del navegador ni guardar gastos. Usá solo ejemplos ficticios. Sin la opción --live o sin clave, no hace llamadas. Para probar solamente el servidor con respuestas simuladas, usá `node --test`.
- **Diagnóstico.** El número de cada caso corresponde a su posición en el archivo. Compará los campos indicados con el resultado esperado. La evaluación de OpenAI revisa la propuesta antes de confirmar, incluida la descripción de búsqueda para recategorizar. Si se interrumpe por un error del proveedor, el resultado es incompleto.

### Medición y coste

El modo local ejecuta ambas series. Mide el tiempo del clic hasta construir la propuesta en el navegador con dos movimientos ficticios. No incluye la pintura de pantalla ni la confirmación. OpenAI mide la solicitud de red hasta validar la respuesta. No son tiempos de la experiencia completa.

El comando con `--live` ejecuta solo la primera serie. Para la segunda usá `node --env-file=.env eval/openai.mjs --live variants`. Cada serie consume hasta diez llamadas de pago. El historial del navegador no participa. El script invoca la API directamente y no pasa por el límite del servidor local.

Para estimar el coste, consultá las tarifas vigentes de gpt-4.1-mini en la página de precios y configurá en .env los importes en USD por millón de tokens, con punto decimal. Usá `USD_PER_MILLION_INPUT` para entrada normal, `USD_PER_MILLION_CACHED` para entrada en caché y `USD_PER_MILLION_OUTPUT` para salida. Sin tarifas completas solo se informa el consumo disponible. Si falta información de alguna respuesta, consultá la facturación del proveedor.

La primera ejecución de las diez variantes detectó cuatro fallos. Después de ajustar las reglas, ambas series pasaron. Para estimar la calidad en frases desconocidas, usá nuevos ejemplos sin modificar las reglas entre mediciones.
