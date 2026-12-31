[← Lidlomix Pro](../README.md)　|　[Polski](pl.md) · [English](en.md) · [Deutsch](de.md) · [Français](fr.md) · [Italiano](it.md) · **Español**

# Cómo funciona Lidlomix Pro

**Monsieur Cuisine Connect · estado a 31 de diciembre de 2026**

Lidlomix Pro es una aplicación independiente de Android para determinados modelos de Connect. Esta página describe el comportamiento observable de la aplicación y las pruebas realizadas por su autor. El código fuente es privado. Los ejemplos corresponden a una versión de prueba y no definen una API pública.

## Componentes y responsabilidades

| Componente | Función | Qué se comprueba por separado |
| --- | --- | --- |
| Pantalla de inicio del Connect | Permite elegir entre la aplicación original de Monsieur Cuisine y Pro. | La aparición del menú confirma que se ha cargado la interfaz. La recepción de las lecturas requiere otra comprobación. |
| Lidlomix Pro | La aplicación, escrita en Rust, consulta una base de datos SQLite local para mostrar los resultados que necesita cada pantalla. El motor de recetas gestiona la secuencia de pasos. | El catálogo instalado funciona sin conexión. Para descargar actualizaciones se necesita internet. |
| Teléfono Android | Lee y comprueba la receta en formato JSON y la envía por la red wifi local al Connect vinculado. | La descarga de la aplicación y la vinculación usan códigos QR distintos. La receta llega como borrador. |
| Módulo Connect | Comunica Pro con el hardware y proporciona el peso, la temperatura y el estado de la tapa. | Para comparar resultados hacen falta el modelo y las versiones de la aplicación de fábrica (MC), de Pro y del módulo. |
| Instalador USB y diagnóstico | El instalador para Windows comprueba la compatibilidad e instala el paquete. El diagnóstico recoge también los resultados de intentos fallidos. | Tras escribir los archivos, queda por comprobar el funcionamiento después de reiniciar. |

[Arquitectura de la aplicación](https://headlost.github.io/blog-lidlomix-pro/es/technika.html) · [Catálogo e importación](https://headlost.github.io/blog-lidlomix-pro/es/poczatki.html) · [Historial de versiones](https://headlost.github.io/blog-lidlomix-pro/es/aktualizacje.html)

**Versiones.** Pro y el instalador USB comparten número de versión. El módulo Connect, la aplicación móvil y las bases de datos de recetas tienen versiones independientes. Al actualizar Pro desde el robot, el módulo Connect conserva su versión.

## De la receta al programa

1. **Preparación.** Si usas ChatGPT, compartes el texto o la foto con ese servicio. Comprueba las cantidades y guarda la receta en formato JSON. Puedes consultar el catálogo instalado sin usar ChatGPT.
2. **Transferencia.** El teléfono vinculado envía la receta al Connect. Puedes revisarla en los borradores del robot. Recibir el archivo no pone en marcha ningún programa.
3. **Ejecución.** Una instrucción espera confirmación. Al pesar se distinguen el peso objetivo y el valor medido. Cada paso programado tiene sus propios ajustes de tiempo, temperatura, velocidad y sentido de giro.

### Ejemplo de cambio de estado

El **peso objetivo es de 500 g**. La báscula simulada marca 0 g tras la tara y 500 g al añadir la carga. Cinco segundos después, el paso de pesaje sigue abierto. Al pausar y reanudar, se conserva la lectura. Al confirmar el peso se pasa al programa siguiente, que espera la orden de inicio. La velocidad del motor simulado sigue siendo cero.

## Verificación local

**31 de diciembre de 2026 · Pro 0.33.3 · Windows.** Se superaron las 31 pruebas del motor de recetas y cinco pruebas seleccionadas de la aplicación. La tabla recoge algunos ejemplos. El emisor y el receptor se ejecutaron en el mismo ordenador. En esta serie no se usó ningún teléfono ni robot físico.

| Caso | Resultado observado |
| --- | --- |
| Pegar un bloque JSON válido y después dos a la vez | La aplicación aceptó la receta individual y rechazó la entrada ambigua. |
| Omitir un ajuste obligatorio del programa | El motor rechazó el paso incompleto. |
| Enviar dos veces la misma receta | Solo quedó un borrador en la lista. Una vez retirado, se pudo volver a recibir la receta. |
| Probar con datos de vinculación incorrectos y después vincular correctamente y enviar una receta | El primer intento falló. El segundo generó un borrador con foto, ingredientes y pasos. |
| Confirmar dos veces la misma instrucción | La primera confirmación llevó del paso 1 al 2. La segunda mantuvo la receta en el paso 2. |
| Pulsar Stop al terminar un programa | Tras avanzar 30 segundos el reloj simulado, el programa siguiente seguía sin iniciarse. |

## Resultados en dispositivos físicos

- **[B2 y C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/es/lidlomix-pro-0-24-0.html).** En el B2, Pro recibió datos del controlador. En uno de los primeros ensayos con el C3, la cuenta atrás avanzaba con la cuchilla parada. En una prueba posterior, la persona que estaba junto al robot confirmó cinco segundos de mezcla y la parada del motor.
- **[Consultas de peso en el C3](https://headlost.github.io/blog-lidlomix-pro/es/lidlomix-pro-0-24-0.html).** Medimos 60 intervalos entre consultas antes del cambio y otros 60 después. La media bajó de 641 a 120 ms. Varias consultas pueden devolver la misma lectura. Con estos datos no se puede determinar la precisión de la báscula ni el tiempo de respuesta del sensor.
- **[USB y Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/es/#instalacja).** A la fecha indicada seguimos a la espera de los resultados en dispositivos físicos para esta combinación. Las observaciones anteriores corresponden a las unidades B2 y C3 probadas. El paquete del Connect no es compatible con el Smart.

## Cómo comunicar una observación

En el [foro](https://headlost.github.io/blog-lidlomix-pro/es/spolecznosc.html), indica el modelo, las versiones de MC, Pro y Connect, la acción, el resultado previsto y el resultado real. Describe por separado lo que mostraba la pantalla y lo que observaste en el robot. Omite números de serie, datos de cuenta, nombres de red y códigos QR. Envía los informes desde la herramienta de diagnóstico del área de pruebas. No los adjuntes a incidencias públicas en GitHub.
