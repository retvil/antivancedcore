# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Fuente única de verdad de la familia Anti\<Brand\>Vanced** — un núcleo compartido (`antivancedcore/`) más un envoltorio fino por marca bajo `brands/`. Elimina los vectores de secuestro de navegador/búsqueda de un proveedor y bloquea el motor de búsqueda predeterminado mediante políticas de empresa de Windows.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | **[🇪🇸 Español](README.es.md)** | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Qué hace

- 🧪 **Detecta vectores de secuestro** — valores predeterminados de navegador instalados por el proveedor, claves de registro de redirección de búsqueda, tareas de inicio, servicios y marcadores de «consentimiento» del motor de búsqueda en 10 proveedores del mercado asiático (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Los elimina con respaldo** — cada sesión de eliminación escribe primero un respaldo completo (claves de registro, tareas, archivos); un clic lo restaura.
- 🔒 **Bloquea el motor de búsqueda predeterminado** — aplica una política de empresa de Windows (SearchFilter de `HKLM`) para que el actualizador del proveedor no pueda recuperar la barra de búsqueda en silencio.
- 👁️ **Watchdog opcional** — una tarea programada diaria vuelve a aplicar la política; la actualización nocturna del proveedor no puede ganar la carrera armamentista.
- 📄 **Informes y exclusiones** — exporta un informe de auditoría completo; todo lo que dejes desmarcado se convierte en una exclusión persistente, desmarcada automáticamente en escaneos futuros.

## 🚀 Cómo usarlo

Binarios precompilados: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (una o varias marcas)

```
antivancedcore.exe                     # EXE unificado: elige una de las 10 marcas en ejecución
antivancedcore.exe --list-engines      # lista los motores de marca incluidos
```

También existen EXE por marca (`baidu-vanced.exe`, …) — ver la [tabla de marcas](#-marcas) más abajo.

### CLI (no interactivo, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Ediciones

Un solo código base, dos puntos de entrada por marca:

- **VANCED** (`main.py`) — los vectores de secuestro del navegador y la búsqueda de la marca.
- **EXTENDED** (`main_extended.py`) — todo lo que hace VANCED, más los productos incluidos de la marca (clientes de correo, discos en la nube, tiendas, directorios de datos locales).

## 🧩 Marcas

| dir | módulo detect | Fork archivado |
|---|---|---|
| baidu | `baidu_detect` | retvil/AntiBaiduVanced |
| sogou | `sogou_detect` | retvil/AntiSogouVanced |
| ant2345 | `ant2345_detect` | retvil/Anti2345Vanced |
| ucweb | `ucweb_detect` | retvil/AntiUCWebVanced |
| naver | `naver_detect` | retvil/AntiNaverVanced |
| kakao | `kakao_detect` | retvil/AntiKakaoVanced |
| qq | `qq_detect` | retvil/AntiQQVanced |
| wechat | `wechat_detect` | retvil/AntiWeChatVanced |
| tencent | `tencent_detect` | retvil/AntiTencentVideoVanced |
| mailru | `mailru_detect` | retvil/AntiVKGroupVanced |

Cada directorio de marca contiene su motor `<brand>_detect.py`, un `BrandConfig` con todas las constantes de la marca y los puntos de entrada `main.py` / `main_extended.py`. El núcleo solo lee del `BrandConfig` — el motor detect es el único código específico de marca fuera de él.

## 🛡️ Modelo de seguridad

- 💾 **Respaldo antes de eliminar** — el registro, las tareas programadas y los archivos se copian en una carpeta de respaldos; **Restaurar** vuelve a importar todo.
- 🚫 **Sin telemetría** — la app nunca contacta el exterior; la única llamada de red es la verificación opcional de releases de GitHub.
- 🔐 **Permisos de administrador solo para la política** — el escaneo funciona sin admin; las acciones de registro/política requieren administrador.
- 🏠 **Solo local** — todo el estado vive en `%APPDATA%\AntiVancedCore\` (respaldos, exclusiones, informes).

Filosofía completa: [About](ABOUT.md) · Ayuda e informes de errores: [Support](SUPPORT.md)

## ❓ FAQ

**P: ¿Necesito permisos de administrador para ejecutarlo?**
R: No. El escaneo y la exportación de informes funcionan como un usuario normal. Solo la escritura de la política de empresa y la limpieza del registro requieren administrador. Ejecuta el EXE como administrador para el conjunto completo de funciones.

**P: ¿La próxima actualización del proveedor hará que el secuestro regrese?**
R: Sin el watchdog, sí — una actualización del proveedor puede volver a registrar sus vectores. Activa el **Watchdog** (sección Mantenimiento) para volver a aplicar tu política de búsqueda cada día; para eso está.

**P: ¿Está protegido mi sistema si algo sale mal?**
R: Sí — cada sesión de eliminación toma primero un respaldo. **Restaurar respaldo** vuelve a importar las claves de registro, tareas programadas y archivos de la última sesión. Ver [Support](SUPPORT.md) para la ruta de restauración manual.

**P: ¿Contacta el exterior (phone home)?**
R: No. No hay telemetría ni actualización automática. La única solicitud de red es la verificación opcional de «nueva versión disponible», que puedes ignorar o desactivar.

**P: ¿Puedo añadir una 11.ª marca?**
R: Sí. Añade un `brands/<name>/` con un `BrandConfig` y un motor `<name>_detect.py`, regístralo en `load_all_brands()`, `pyproject.toml` y los scripts de build — el núcleo no cambia.

## 📥 Instalación

**EXE precompilado (recomendado):** descárgalo desde [releases](https://github.com/retvil/antivancedcore/releases) — `antivancedcore.exe` (las 10 marcas) o un `baidu-vanced.exe` por marca, …

**Desde el código fuente (desarrolladores / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Compilar desde el código fuente

```bash
python build_all.py --clean         # las 10 marcas -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # solo marcas seleccionadas
python build_all.py --extended      # puntos de entrada de la edición EXTENDED
python build_all.py --multi         # EXE multi-marcas unificado
python verify_build.py --skip-gui   # smoke-test de cada EXE en dist/
python -m pytest tests/ -q          # 22 tests: paridad i18n de docs + cableado de marcas
```

## 🤝 Contribuir

- Informa errores / solicitudes de funciones vía [GitHub Issues](https://github.com/retvil/antivancedcore/issues)
- Aporta traducciones a `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` y `antivancedcore/translations.py`
- Propón nuevas marcas (un `BrandConfig` + motor detect) o nuevos vectores de escaneo

## 👤 Autor y soporte

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Soporte e informes de errores:** [guía de soporte](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Changelog

[Changelog](../CHANGELOG.md) — cada release, los 12 idiomas.

## 📄 Licencia

MIT — ver [LICENSE](../LICENSE).
