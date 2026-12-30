# 📋 Changelog

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | [🇫🇷 Français](CHANGELOG.fr.md) | **[🇪🇸 Español](CHANGELOG.es.md)** | [🇯🇵 日本語](CHANGELOG.ja.md) | [🇵🇱 Polski](CHANGELOG.pl.md) | [🇹🇷 Türkçe](CHANGELOG.tr.md) | [🇨🇳 中文](CHANGELOG.zh.md) | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ Añadido y Mejorado

- 🌍 **GUI en 12 idiomas** — japonés (`日本語`) y chino tradicional (`繁體中文`) se añaden al selector de idiomas; la autodetección asigna la localización de sistema zh-Hant-TW (LANGID 10404) al nuevo idioma `zh-TW` en lugar de agruparla en chino simplificado.
- 📋 **Documentación localizada** — README, Changelog, About y Support ahora están disponibles en los 12 idiomas; una prueba de paridad garantiza que ningún idioma se quede atrás.

## 🚀 [1.3.0] - 2026-11-24

### ✨ Añadido y Mejorado

- 🧩 **Selección multi-marca** — elige varios proveedores a la vez y pulsa **«Scan selected»**; una sola pasada de escaneo sobre todas las marcas elegidas.
- 🎨 **Rediseño de tarjetas** — cuadrícula de acciones rápidas 2×2, selector de marca principal, contador «encontrados» en vivo; toda la GUI se lee como tarjetas en vez de formularios apilados.

## 🚀 [1.2.0] - 2026-11-23

### ✨ Añadido y Mejorado

- 📦 **EXE multi-marcas unificado** — `antivancedcore.exe` incluye las 10 marcas en una sola binary con un selector de marca en tiempo de ejecución (`--list-engines` para inspeccionar); sin descarga separada por marca.
- 🏭 **Compilación por lotes** — `build_all.py` compila todas las marcas (VANCED + EXTENDED) en una sola ejecución, más `verify_build.py` que hace smoke-test de cada EXE.

## 🚀 [1.1.0] - 2026-11-22

### 🔧 Corregido

- Completada la refactorización del núcleo a 10 marcas: diez bugs latentes en tiempo de ejecución encontrados y corregidos en los envoltorios de marca y el núcleo compartido.
- Verificadores de consistencia (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) movidos a una ubicación estable e integrados en CI.

## 🚀 [1.0.0] - 2026-11-20

### ✨ Añadido y Mejorado

- 🏗️ **Base monorepo** — un núcleo compartido (`antivancedcore/`) más un envoltorio fino por marca bajo `brands/`; sustituye los 10 fork de GitHub separados anteriores como la única fuente de verdad.
- 🏷️ **Las 10 marcas a bordo** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, cada una con un motor gobernado por `BrandConfig`.
- 🧪 **Tests de cableado de marca** — `test_brand.py` valida la config y el módulo detect de cada marca; `test_core_wiring.py` ejecuta el escaneo real para las 10 marcas × 2 perfiles.
- 💾 **Respaldo y restauración** — cada sesión de eliminación toma primero un respaldo; la restauración de un clic reimporta claves de registro, tareas y archivos.
- 🛡️ **Exclusiones** — los elementos desmarcados se unen a una lista de exclusiones persistente, desmarcados automáticamente en escaneos futuros.
- 👁️ **Watchdog** — tarea diaria opcional que vuelve a aplicar la política del motor de búsqueda para que el actualizador del proveedor no pueda ganar.
- 📄 **Exportación de informe** — el informe completo de escaneo/eliminación se exporta a un archivo para auditoría o soporte.

- 🌍 **i18n** — GUI localizado en 12 idiomas, paridad de claves garantizada por pruebas.
## [0.9.0] - 2026-11-20

- 🔧 Fixes de EXE congelado: resolución del módulo detect de marca e imports del núcleo cualificados para que cada build de PyInstaller funcione de forma autónoma.
- 📚 README ampliado con instrucciones completas de compilación y release (`build_all.py`, `verify_build.py`, tabla de ediciones).
- 🏭 Compilaciones de EXE por marca: 10 logos de marca + workflows de GitHub CI/release.

## [0.1.0] - 2026-11-20

- 🎉 Primera release del monorepo AntiVancedCore.
