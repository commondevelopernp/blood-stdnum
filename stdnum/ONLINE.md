# Consultas en línea

Las funciones del directorio `online/` preparan las consultas y procesan campos de respuesta. El programa que las usa debe proporcionar una implementación de `stdnum.online.Gateway`. Las validaciones locales funcionan sin ese servicio.

El método `send` recibe una [Request](online.blood) con protocolo, URL, operación y campos de texto. Devuelve un vector de filas `Map<str, str>`. El transporte se encarga de la conexión, los límites de tiempo, la verificación del certificado, la codificación del protocolo y la lectura de la respuesta. Ante una consulta sin coincidencias devuelve un vector vacío. Los errores del transporte se expresan con `NetworkError.Unavailable` o `NetworkError.MalformedResponse`.

| Funciones | Contrato del transporte |
|---|---|
| `eu.vat.check_vies` y `check_vies_approx` | Enviar JSON por POST a VIES. Convertir los campos de respuesta en una fila de texto. Se usa la variante REST. |
| `by.unp.check_nalog` | Enviar los campos en la consulta GET y extraer el objeto `row` del JSON. |
| `de.handelsregisternummer.check_offeneregister` | Enviar `sql` y `p0` por separado. Asociar los valores de `rows` a sus nombres en `columns`. |
| `ch.uid.check_uid` | Usar la operación SOAP `GetByUID`. Los campos que empiezan por `uid.` pertenecen al parámetro compuesto `uid`. |
| `tr.tckimlik.check_kps` | Invocar `TCKimlikNoDogrula` y devolver `TCKimlikNoDogrulaResult` como texto booleano. |
| `do.rnc.check_dgii`, `search_dgii` y `do.cedula.check_dgii` | Invocar `GetContribuyentes`, separar los registros del resultado por `@@@` y decodificar cada objeto JSON. El resultado `0` corresponde a cero filas. La biblioteca traduce las claves de cada fila. |
| `do.ncf.check_dgii` | Abrir la sesión web de DGII, recuperar `__EVENTVALIDATION` y `__VIEWSTATE`, enviar el formulario y extraer las etiquetas, los valores y `validation_message` del HTML. |

Los ejemplos de [pruebas internas](tests/api_tests.blood) y [pruebas desde otro paquete](../example/integration_tests.blood) muestran cómo proporcionar el servicio. Sus respuestas son sintéticas. No hay conexión predeterminada ni comprobaciones de disponibilidad de los portales.
