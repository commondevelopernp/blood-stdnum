# blood-stdnum

[![CI](https://github.com/commondevelopernp/blood-stdnum/actions/workflows/ci.yml/badge.svg)](https://github.com/commondevelopernp/blood-stdnum/actions/workflows/ci.yml)
[![Licencia LGPL-2.1-or-later](https://img.shields.io/badge/licencia-LGPL--2.1--or--later-blue)](LICENSE)

- **Autor y mantenedor del port** — [Nicolás Porchia](https://github.com/commondevelopernp)
- **Proyecto original** — [python-stdnum](https://github.com/arthurdejong/python-stdnum), de Arthur de Jong y colaboradores
- **Implementación** — Nativa en Blood
- **Licencia** — [LGPL-2.1-or-later](LICENSE)

Biblioteca nativa de [Blood](https://blood-lang.org/) para normalizar, validar y formatear identificadores. El paquete se llama `stdnum`. La versión 0.1.0 adapta [python-stdnum 2.2](https://github.com/arthurdejong/python-stdnum/tree/5d4a10ac3b3af81ebb4c30081f78073fc5b1f349).

Los 246 módulos con validador propio y las tres rutas de compatibilidad `iso9362`, `sk.ico` y `sk.rc` ofrecen `validate` e `is_valid`. Hay 241 rutas con `compact` y 128 con `format`. El [catálogo de funciones](stdnum/CATALOG.md) enlaza cada módulo con su código.

## Ejecutar el ejemplo

Se ha probado con [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28) en Windows x86-64. Para compilar de forma nativa se usaron Clang 21.1.8, MSVC y Windows SDK. El compilador de Blood sigue en fase prealfa. Usa la versión indicada para reproducir la prueba.

Desde la carpeta de este archivo, con `blood` y `clang` en el PATH o `BLOOD_CC` apuntando a Clang, ejecuta

```sh
blood pkg fetch
blood check
blood test
blood run --dev consumer.main
```

La primera descarga obtiene el paquete oficial `regex` fijado en `package.lock`. La biblioteca y la aplicación de ejemplo funcionan sin Python. Los 18 registros incluidos se consultan en memoria.

La [aplicación de ejemplo](example/main.blood) consume `stdnum` desde otro paquete del mismo espacio de trabajo.

```blood
namespace consumer

pub fn main() fails { stdnum.ValidationError, std.sys.IoError } {
    provide { std.sys.Host } {
        let dni = stdnum.es.dni.validate("54362315-K")?
        let book = stdnum.isbn.format("9789024538270")?
        let iban = stdnum.validate("iban", "GB82 WEST 1234 5698 7654 32")?
        std.sys.Stdio.write_out("$dni\n$book\n$iban\n")?
    }
}
```

Salida verificada

```text
54362315K
978-90-245-3827-0
GB82WEST12345698765432
```

## Usar la biblioteca en otro proyecto

Copia la carpeta `stdnum/` junto a tu aplicación. Para una aplicación guardada en `app/`, incluye ambas carpetas en el `workspace.blood` de la raíz.

```blood
Workspace { members: ["stdnum", "app"] }
```

Añade la dependencia al `package.blood` de la aplicación y conserva las demás opciones de tu proyecto.

```blood
Package {
    name: "app"
    deps: [Dep { name: "stdnum", source: .Path { path: "../stdnum" } }]
}
```

Ejecuta `blood pkg lock` desde la raíz. Puedes consultar las firmas con `blood map --sig 'stdnum.es.dni.*'`.

## Elegir una función

| Necesidad | Llamada en Blood | Resultado |
|---|---|---|
| Comprobar sin lanzar un error | `stdnum.es.dni.is_valid("54362315Z")` | `false` |
| Validar y normalizar | `stdnum.es.dni.validate("54362315-k")?` | `"54362315K"` |
| Retirar separadores | `stdnum.es.dni.compact("54362315-Z")?` | `"54362315Z"` |
| Calcular la letra | `stdnum.es.dni.calc_check_digit("54362315")?` | `"K"` |
| Calcular el dígito Luhn | `stdnum.luhn.calc_check_digit("7992739871")?` | `"3"` |
| Resolver un alias nacional | `stdnum.get_cc_module("ES", "vat")` | `.Some("es.nif")` |
| Enumerar formatos | `stdnum.formats()` | `Vec<str>` |

Conserva los ceros iniciales pasando los identificadores como texto. `compact` y `format` sirven para transformar la presentación y pueden aceptar datos inválidos. Para verificar las reglas del identificador, usa `validate` o `is_valid`. Una validación local satisfactoria no prueba que el identificador haya sido emitido ni que siga activo.

Los errores se expresan con `fails { stdnum.ValidationError }` y se propagan con `?`. Las variantes son `InvalidFormat`, `InvalidLength`, `InvalidChecksum` e `InvalidComponent`. El [archivo de pruebas de la API](stdnum/tests/api_tests.blood) muestra cómo distinguirlas con `try`.

Si el formato se conoce en tiempo de ejecución, usa `stdnum.validate("es.dni", valor)` o `stdnum.is_valid("es.dni", valor)`. Una clave desconocida da `InvalidComponent` o `false`. La selección dinámica y los módulos que usan la fecha actual requieren `std.sys.Clock`. Puedes proporcionarlo con `std.sys.Host` en `main` o con `std.sys.Clock.Live` en una prueba. Las funciones directas que no consultan el reloj, como `stdnum.es.dni.validate`, no requieren ese servicio.

## Diferencias respecto a Python

- Los parámetros opcionales se exponen mediante funciones con sufijo `_with`. Por ejemplo, `stdnum.iban.validate_with(valor, false)` omite la validación nacional adicional. Las variantes sin sufijo usan los valores predeterminados.
- Las fechas se devuelven como texto ISO y las tuplas homogéneas como vectores. Los metadatos usan mapas de texto. Para resultados opcionales se emplean `Option`, cadenas vacías o colecciones vacías según la firma. En GS1-128 los valores de `info` y `encode` emplean texto en la representación del código, en lugar de objetos `Decimal` o `datetime`.
- Los nombres de las rutas conservan `in_` e `is_`. En el código Blood se escribe `stdnum.r#do.rnc` para República Dominicana. En el registro dinámico la clave es `"do.rnc"`.
- El port usa enteros de tamaño fijo y límites de entrada. Los algoritmos de resto modular procesan los dígitos de manera incremental cuando la longitud puede superar un entero. Los resultados de auxiliares con entradas fuera del dominio pueden diferir de Python.
- Las [consultas en línea](stdnum/ONLINE.md) necesitan un transporte aportado por la aplicación. Se probaron con respuestas simuladas. No se incluye un cliente HTTP/SOAP ni se verificaron los servicios reales. Las funciones locales no envían datos.

## Integración continua y seguridad

[GitHub Actions](https://github.com/commondevelopernp/blood-stdnum/actions/workflows/ci.yml) prueba cada commit nuevo de las ramas, incluida cada revisión de un envío múltiple. En los pull requests también prueba el resultado de la integración. Los trabajos se ejecutan en Ubuntu con Blood 0.0.28 y repiten las comprobaciones los lunes y bajo demanda.

El flujo ejecuta las pruebas nativas, la aplicación de ejemplo y la comparación con Python. Un trabajo independiente ejecuta Trivy y zizmor. Consulta [la cobertura de estos controles y el canal privado para avisos de seguridad](SECURITY.md).

## Pruebas reproducibles

El espacio de trabajo incluye 260 pruebas Blood. Con `blood test` se ejecutan también las pruebas de integración del paquete de ejemplo.

La herramienta opcional [tools/compare.py](tools/compare.py) requiere Python 3.11 y una copia de confianza del repositorio original. Extrae entradas de los ejemplos y doctests, genera variantes con semilla fija y compila una copia temporal de la biblioteca. Solo ejecuta las operaciones locales. Para repetir la comparación, ejecuta desde esta carpeta

```sh
git clone https://github.com/arthurdejong/python-stdnum.git ../python-stdnum
git -C ../python-stdnum checkout 5d4a10ac3b3af81ebb4c30081f78073fc5b1f349
python tools/compare.py ../python-stdnum
```

| Comparación con la revisión indicada | Casos | Diferencias |
|---|---:|---:|
| Validación, normalización y categorías de error | 34.181 | 0 |
| Funciones auxiliares con salida escalar | 6.131 | 0 |
| Entradas alteradas o aleatorias | 29.880 | 0 |
| **Total** | **70.192** | **0** |

La comparación cubre una muestra de entradas y opciones. No demuestra equivalencia para todos los valores ni ejecuta íntegramente la suite de Python. Los registros y las reglas corresponden a la revisión indicada.

## Licencia

LGPL-2.1-o-posterior. Consulta [COPYING](stdnum/COPYING), [autoría y modificaciones](stdnum/NOTICE.md) y [procedencia de los datos](stdnum/SOURCES.md).
