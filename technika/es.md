[Polski](pl.md) · [English](en.md) · [Deutsch](de.md) · [Français](fr.md) · [Italiano](it.md) · **Español**

# Cómo funciona Lidlomix Pro

**[Web de Lidlomix Pro](https://lidlomixpro.zakai.eu/es/)** · [Los inicios del proyecto](https://headlost.github.io/blog-lidlomix-pro/es/poczatki.html) · [Historial de versiones](https://headlost.github.io/blog-lidlomix-pro/es/aktualizacje.html)

Lidlomix Pro es una aplicación independiente para algunos modelos del robot de cocina Monsieur Cuisine Connect. Quería seguir una receta del cuaderno familiar con la misma facilidad que una de las recetas del robot. Para ello, necesitaba ver en pantalla las instrucciones y los ajustes de cada paso.

## Qué ocurre al encender el Connect

El Connect funciona con Android. Una pantalla de inicio permite elegir entre la aplicación original de Monsieur Cuisine y Pro. Ambas están instaladas en el mismo aparato. Escribí en **Rust** la interfaz de Pro y el motor que guía la preparación. El motor recuerda en qué paso estás y decide si a continuación se muestra una instrucción, la báscula o un programa.

Los modelos antiguos del Connect tienen poca memoria. Por eso guardo el catálogo en una base de datos **SQLite** local. Cuando buscas un bizcocho, la aplicación carga solo los resultados que necesita para esa pantalla. Puedes consultar las recetas guardadas sin internet.

[Los primeros pasos en el Connect B2](https://headlost.github.io/blog-lidlomix-pro/es/technika.html)

## Del cuaderno al catálogo

Puedes pedir a ChatGPT que lea una foto de la página. En ese caso, la imagen se envía al servicio. Revisa los ingredientes y las cantidades y guarda la receta en un archivo **JSON**. Cada paso puede incluir el tiempo, la temperatura, la velocidad y el sentido de giro. Así Pro sabe qué ajustes mostrar al abrir el programa.

La aplicación del móvil Android comprueba el archivo y lo envía al robot vinculado por la red wifi local. El primer código QR del Connect sirve para descargar la aplicación y el segundo para vincular los dispositivos. La receta llega como borrador para que puedas revisarla y guardarla. Recibir el archivo no inicia ningún programa.

## Cómo utiliza Pro la báscula

El segundo paso de la receta de cuadraditos de Adviento pide **200 g de almendras**. La cantidad figura en la receta y aparece en pantalla desde el principio. El módulo Connect obtiene el peso de la báscula. Al pulsar Tara, la lectura vuelve a 0 g y el objetivo sigue siendo 200 g.

[![Una de las primeras pruebas en el Connect, con la interfaz en polaco. La báscula marca 0 g y la receta pide 200 g de almendras.](../docs/media/connect-aktualne/wazenie.webp)](https://headlost.github.io/blog-lidlomix-pro/es/waga-i-przepisy.html#wazenie)

Cuando confirmas el peso, el motor de recetas avanza al siguiente paso. Cuando toca mezclar, Pro muestra los ajustes y espera a que pulses Inicio. El módulo Connect también proporciona la temperatura y el estado de la tapa. Compruebo en el propio robot cómo responde a la orden de ejecutar un programa.

## Instalación y actualizaciones

El instalador USB para Windows comprueba la compatibilidad e instala el paquete. Comparte el número de versión con Pro. El módulo Connect, la aplicación móvil y las bases de datos de recetas tienen versiones independientes. Actualizar Pro por wifi no cambia la versión del módulo Connect.

[Comprobar compatibilidad](https://lidlomixpro.zakai.eu/es/#instalacja) · [Guía USB](https://headlost.github.io/blog-lidlomix-pro/es/instalacja.html) · [Zona de pruebas](https://lidlomixpro.zakai.eu/es/#alfa)

## Cómo compruebo el funcionamiento

En el ordenador puedo comprobar si al pulsar dos veces se salta un paso. En el Connect también comparo la pantalla con la báscula y el movimiento del motor. Los informes siguientes distinguen ambos tipos de pruebas. Para tu modelo, consulta la información de compatibilidad en la web del proyecto.

**Monsieur Cuisine Connect · estado a 31 de diciembre de 2026**

<details>
<summary>Pruebas en el ordenador y ejemplos</summary>

**31 de diciembre de 2026 · Pro 0.33.3 · Windows.** Se superaron las 31 pruebas del motor de recetas y cinco pruebas seleccionadas de la aplicación. La tabla recoge algunos ejemplos. El emisor y el receptor se ejecutaron en el mismo ordenador. En esta serie no se usó ningún teléfono ni robot físico.

| Caso | Resultado observado |
| --- | --- |
| Pegar un bloque JSON válido y después dos a la vez | La aplicación aceptó la receta individual y rechazó la entrada ambigua. |
| Omitir un ajuste obligatorio del programa | El motor rechazó el paso incompleto. |
| Enviar dos veces la misma receta | Solo quedó un borrador en la lista. Una vez retirado, se pudo volver a recibir la receta. |
| Probar con datos de vinculación incorrectos y después vincular correctamente y enviar una receta | El primer intento falló. El segundo generó un borrador con foto, ingredientes y pasos. |
| Confirmar dos veces la misma instrucción | La primera confirmación llevó del paso 1 al 2. La segunda mantuvo la receta en el paso 2. |
| Pulsar Stop al terminar un programa | Tras avanzar 30 segundos el reloj simulado, el programa siguiente seguía sin iniciarse. |

El **peso objetivo es de 500 g**. La báscula simulada marca 0 g tras la tara y 500 g al añadir la carga. Cinco segundos después, el paso de pesaje sigue abierto. Al pausar y reanudar, se conserva la lectura. Al confirmar el peso se pasa al programa siguiente, que espera la orden de inicio. La velocidad del motor simulado sigue siendo cero.

</details>

<details>
<summary>Observaciones en los robots y estado de las pruebas</summary>

- **[B2 y C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/es/lidlomix-pro-0-24-0.html).** En el B2, Pro recibió datos del controlador. En uno de los primeros ensayos con el C3, la cuenta atrás avanzaba con la cuchilla parada. En una prueba posterior, la persona que estaba junto al robot confirmó cinco segundos de mezcla y la parada del motor.
- **[Consultas de peso en el C3](https://headlost.github.io/blog-lidlomix-pro/es/lidlomix-pro-0-24-0.html).** Medimos 60 intervalos entre consultas antes del cambio y otros 60 después. La media bajó de 641 a 120 ms. Varias consultas pueden devolver la misma lectura. Con estos datos no se puede determinar la precisión de la báscula ni el tiempo de respuesta del sensor.
- **[USB y Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/es/#instalacja).** A la fecha indicada seguimos a la espera de los resultados en dispositivos físicos para esta combinación. Las observaciones anteriores corresponden a las unidades B2 y C3 probadas. El paquete del Connect no es compatible con el Smart.

</details>

## Cómo comunicar una observación

En el [foro](https://headlost.github.io/blog-lidlomix-pro/es/spolecznosc.html), indica el modelo, las versiones de MC, Pro y Connect, la acción, el resultado previsto y el resultado real. Describe por separado lo que mostraba la pantalla y lo que observaste en el robot. Omite números de serie, datos de cuenta, nombres de red y códigos QR. Envía los informes desde la herramienta de diagnóstico del área de pruebas. No los adjuntes a incidencias públicas en GitHub.

---

El código fuente de la aplicación y del instalador es privado. Este documento no define una API pública.

[← Lidlomix Pro](../README.md) · [Web de Lidlomix Pro](https://lidlomixpro.zakai.eu/es/)
