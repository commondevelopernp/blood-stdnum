# Seguridad de blood-stdnum

Nicolás Porchia mantiene este port nativo en Blood. Los cambios de seguridad se aplican a la rama `main`.

## Informar de una vulnerabilidad

Utiliza [el formulario privado de GitHub](https://github.com/commondevelopernp/blood-stdnum/security/advisories/new). Indica el módulo, la revisión, la versión de Blood, el sistema operativo, una entrada sintética mínima y el resultado observado. No incluyas documentos de identidad reales, credenciales ni datos bancarios personales.

## Qué comprueba la integración continua

- Las pruebas nativas cubren entradas malformadas, límites de longitud, opciones inválidas y los casos de referencia. La comparación con Python utiliza una revisión fija y una semilla reproducible.
- Trivy revisa secretos, errores de configuración y vulnerabilidades conocidas en los componentes que reconoce. El trabajo falla si detecta hallazgos de gravedad alta o crítica.
- zizmor revisa la configuración de GitHub Actions y falla ante hallazgos de gravedad media o superior. Dependabot revisa las referencias a acciones cada semana.
- Las descargas del compilador y los analizadores se verifican con SHA-256. Las dependencias de Blood están fijadas en `package.lock`. El flujo compara las dos copias del archivo de bloqueo y ejecuta las pruebas en modo congelado.
- La ejecución semanal permite detectar avisos nuevos incluso si no hubo cambios en el repositorio.

Estos analizadores generales no comprueban la semántica del código Blood ni ofrecen una base completa de vulnerabilidades para sus dependencias. Al actualizar Blood o `regex` conviene revisar sus avisos y sus cambios, verificar las sumas de las versiones publicadas y volver a ejecutar la suite.

## Datos de entrada

Una validación local comprueba las reglas del identificador. No acredita la identidad de una persona ni la existencia de un registro oficial. Las pruebas de integración usan respuestas simuladas. Si integras consultas remotas, el transporte de tu aplicación gestiona la conexión, los certificados y los tiempos de espera. Consulta [la interfaz de consultas](stdnum/ONLINE.md).
