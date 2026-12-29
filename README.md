# Printmaster26-Win11

![Printmaster26-Win11 — Sign / Poster Studio](docs/screenshots/ui_sign.png)

| Menú Principal (CGA) | Estudio de Banners |
| :---: | :---: |
| ![Menú Principal](docs/screenshots/ui_menu.png) | ![Banner Studio](docs/screenshots/ui_banner.png) |
| **Calendarios Mensuales** | **Editor de Gráficos (88×52)** |
| ![Calendar Studio](docs/screenshots/ui_calendar.png) | ![Graphic Editor](docs/screenshots/ui_editor.png) |

Réplica visual retro de la clásica aplicación **PrintMaster** (Unison World, 1985–1989) compilada y adaptada para **Windows 11 (x86-64)** con **Qt6 (PyQt6)**, exportación a **imágenes PNG** (incluidos banners panorámicos largos) y **documentos PDF**.

## Ejecución rápida en Windows 11 (sin instalar nada)

El ejecutable portable de 64 bits está incluido en [`dist/PrintMaster-Win11.exe`](dist/PrintMaster-Win11.exe):

1. Descargá `PrintMaster-Win11.exe`.
2. Hacé doble clic para abrir la aplicación (no requiere instalar Python ni librerías).
   - *Nota:* Si Windows SmartScreen muestra un aviso porque el binario no tiene firma comercial, hacé clic en **Más información → Ejecutar de todas formas**.
3. Las carpetas `exports/`, `user_graphics/` y `settings.json` se crean automáticamente junto al ejecutable.

## Características principales

- **4 modos de pantalla CRT** (`IBM CGA`, `Amber Monochrome`, `Green Phosphor`, `High-Contrast Paper`).
- **6 estudios completos**: **Greeting Card** (pliego plegable en 4 paneles), **Sign / Poster**, **Stationery**, **Banner** (PNG panorámico largo + PDF en mosaico o panorámico), **Calendar** (con eventos diarios) y **Graphic Editor (`88×52`)**.
- **8 fuentes clásicas**, **3 estilos** (`Solid`, `Outline`, `3-D Shadow`), **12 bordes pixel-art**, **32 gráficos `88×52`** incluidos, textura opcional de **matriz de puntos 9-pin** e **importador de librerías `.SHP` / `.SDR`** y `PNG/BMP`.
- Usa fuentes nativas de Windows 11 (`C:\Windows\Fonts`).

## Compilar desde el código fuente en Windows 11

Si querés recompilar el ejecutable localmente con Python 3.12+:

```bat
build_windows.bat
```

O ejecutar directamente desde código fuente:

```bat
pip install -r requirements.txt
python launch_printmaster.py
```
