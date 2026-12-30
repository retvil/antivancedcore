# 🤝 Support & Feedback

[🇬🇧 English](docs/SUPPORT.md) | [🇷🇺 Русский](SUPPORT.ru.md) | [🇺🇦 Українська](SUPPORT.uk.md) | [🇰🇿 Қазақша](SUPPORT.kk.md) | [🇩🇪 Deutsch](SUPPORT.de.md) | [🇫🇷 Français](SUPPORT.fr.md) | **[🇪🇸 Español](SUPPORT.es.md)** | [🇵🇱 Polski](SUPPORT.pl.md) | [🇹🇷 Türkçe](SUPPORT.tr.md) | [🇨🇳 中文](SUPPORT.zh.md) | [🇯🇵 日本語](SUPPORT.ja.md) | [🇹🇼 繁體中文](SUPPORT.zh-TW.md)

## 📮 Cómo obtener ayuda

No hay canal de soporte de pago. El mantenedor responde a los informes de issues en este repositorio:

- **Abrir un issue** en [github.com/retvil/antivancedcore](https://github.com/retvil/antivancedcore/issues) — usa la plantilla de abajo.
- **Adjuntar el informe de la GUI** — el botón «Export report» produce un registro completo del escaneo/eliminación. Inclúyelo en cualquier informe de bug.
- **Adjuntar el log** — ver «¿Dónde está el log?» más abajo.

Ningún issue será tratado sin al menos uno de: el informe exportado o el extracto del log. Ambos están en la plantilla.

## 📝 Plantilla de informe de bug (pegar en tu issue)

```
--- APP ---
versión de antivancedcore:      (menú About / release)
versión de Windows:            (Configuración > Sistema > Información)
derechos de administrador durante la ejecución:  sí / no

--- QUÉ SUCEDIÓ ---
Pasos para reproducir:
1. 
2. 

Lo que esperabas:
Lo que sucedió realmente:

--- PRUEBAS ---
Informe exportado adjunto:     sí / no   (botón «Export report»)
Extracto del log adjunto:      sí / no
Texto del error (literal):     «...»
```

## 🛟 «¿Rompió mi sistema?» — guía de restauración

La app está diseñada para ser **totalmente reversible** para todo lo que elimina.

1. **Abre la app** — cualquier edición, cualquier marca.
2. Haz clic en **Restore backup** (en la sección Maintenance).
3. Confirma — la app reimporta la última sesión de respaldo: las claves de registro, las tareas programadas y los archivos se restauran tal como estaban.

Si la GUI es inutilizable, restaura manualmente desde la carpeta de respaldos:

```
%APPDATA%\AntiVancedCore\backup\<session>\
```

Cada sesión contiene un import `.reg`, un script de restauración de tareas y los archivos originales. Ejecútalos en orden.

**Lo que NO es reversible:** los elementos que confirmaste explícitamente para eliminación permanente en el diálogo de consentimiento (archivos de usuario de disco en la nube, historial de IME, cookies, exclusiones de antivirus). Esos están fuera por diseño — la confirmación existe para que sepas en qué categoría estás.

## ❓ FAQ

**¿La app se comunica externamente?**
No. Sin telemetría, sin descargas de autoactualización. La única petición de red es el control opcional de «nueva versión disponible» que puedes desactivar; todo lo demás es local.

**¿Por qué algunas acciones fallan sin administrador?**
El escaneo, el informe y la lista de exclusiones funcionan como usuario normal. La limpieza del registro y la escritura de la política de búsqueda de empresa van a `HKLM`, lo que requiere administrador. Ejecuta el EXE como administrador para el conjunto completo de funciones.

**¿La próxima actualización del proveedor traerá de vuelta el secuestro?**
Sin el watchdog, sí — una actualización del proveedor puede volver a registrar sus vectores. Activa el **Watchdog** (sección Maintenance) para volver a aplicar tu política de búsqueda cada día; para eso está.

**¿Puedo usarla en Windows 10?**
Sí, Windows 10 y 11 están soportados. El mecanismo de política de empresa es el mismo en ambos.

**Mi idioma no está en el selector.**
La GUI trae 12 idiomas. Si el tuyo no está, abre un issue con una muestra de tus cadenas preferidas y se añadirá.

**¿Es una herramienta de eliminación de virus?**
No. Elimina *vectores de secuestro* (valores predeterminados del navegador, redirecciones de búsqueda, bloqueos de política). No escanea ni elimina malware. Para eso usa un AV/EDR dedicado.

## 🗂️ ¿Dónde está el log / el informe?

- **Informe exportado** — elige una ruta de guardado al hacer clic en «Export report»; es un registro en texto plano de la sesión.
- **Log de la app** — `%APPDATA%\AntiVancedCore\log.txt` (rotativo).
- **Respaldos** — `%APPDATA%\AntiVancedCore\backup\`.

## ⚖️ Nota legal

Esta herramienta modifica las políticas de sistema de tu propia máquina a tu petición. Las escrituras de políticas de empresa son administración estándar de Windows. Úsala en máquinas que poseas o administres. Los fork por marca archivados (ver la [tabla del README](../../README.md)) se conservan por historia; todo el desarrollo activo y el soporte ocurren aquí.
