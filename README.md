# Fluidez verbal

Experimento de fluidez verbal semántica creado con PsychoPy Builder. En cada ensayo aparece el nombre de una categoría (animales, frutas, colores, etc.) y la persona dispone de 20 segundos para escribir todas las palabras que se le ocurran.

Este repositorio contiene el experimento y las instrucciones para generar, de forma automática, un ejecutable para Windows, Linux y macOS. No es necesario tener PsychoPy instalado para usarlo.

## Contenido

- `Fluidez_verbal.py`: script del experimento (generado con PsychoPy Builder, versión 2026.2.5).
- `categorias.xlsx`: lista de categorías que se presentan en el experimento.
- `.github/workflows/build.yml`: instrucciones para que GitHub Actions compile el ejecutable en cada sistema operativo.

## Cómo obtener el ejecutable

1. Entra en la pestaña **Actions** de este repositorio.
2. Abre la ejecución más reciente de "Compilar experimento" (si no hay ninguna, pulsa **Run workflow**).
3. Al terminar, descarga el archivo de la sección **Artifacts** que corresponda a tu sistema:
   - `FluidezVerbal-windows`
   - `FluidezVerbal-linux`
   - `FluidezVerbal-macos`

Los archivos descargables caducan pasado un tiempo (90 días por defecto), así que conviene guardar una copia.

## Cómo ejecutarlo

- **Windows:** descomprime el archivo y abre `FluidezVerbal.exe` dentro de la carpeta `FluidezVerbal`.
- **Linux y macOS:** el archivo descargado contiene un `.tar.gz`. Descomprímelo con `tar -xzf FluidezVerbal-<sistema>.tar.gz`, entra en la carpeta `FluidezVerbal` y ejecuta `./FluidezVerbal`.

No muevas el ejecutable fuera de su carpeta: necesita la carpeta `_internal` y el archivo `categorias.xlsx` que están junto a él.

Al abrirlo aparece un cuadro para indicar el identificador del participante y la sesión. Al terminar, los resultados se guardan en una carpeta `data` junto al ejecutable, en formato CSV.

### Posibles problemas

- **Windows:** el SmartScreen puede avisar de que el programa es de un editor desconocido, porque el ejecutable no está firmado. Se puede continuar con "Más información → Ejecutar de todas formas".
- **macOS:** Gatekeeper puede bloquear la primera ejecución por el mismo motivo. Se puede autorizar desde Ajustes del sistema → Privacidad y seguridad. El ejecutable generado es para Macs con chip Apple.
- **Linux:** puede ser necesario tener instaladas las librerías del sistema para OpenGL y Qt (por ejemplo `libglu1-mesa` y `libxcb-cursor0` en Ubuntu/Debian).

## Datos de los participantes

Los CSV que genera el experimento incluyen el nombre o identificador que escriba cada participante. **No se deben subir a este repositorio**, que es público. Si trabajas con datos personales, guárdalos fuera de aquí y respeta la normativa de protección de datos que corresponda a tu estudio.

## Licencia y créditos

Este programa incluye PsychoPy, que se distribuye bajo la licencia GNU GPL v3. Código fuente de PsychoPy: https://github.com/psychopy/psychopy

El ejecutable también incorpora otras bibliotecas de código abierto (por ejemplo NumPy, Qt y pyglet), cada una con su propia licencia. Más información sobre las licencias de PsychoPy: https://www.psychopy.org

El script del experimento se ha empaquetado junto con PsychoPy, por lo que su distribución queda sujeta a las condiciones de la GPL v3.

Si utilizas este experimento en un trabajo académico, cita PsychoPy:

> Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019). PsychoPy2: Experiments in behavior made easy. *Behavior Research Methods*, 51, 195–203. https://doi.org/10.3758/s13428-018-01193-y
