# ℹ️ Acerca de AntiVancedCore

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | [🇩🇪 Deutsch](ABOUT.de.md) | [🇫🇷 Français](ABOUT.fr.md) | **[🇪🇸 Español](ABOUT.es.md)** | [🇯🇵 日本語](ABOUT.ja.md) | [🇵🇱 Polski](ABOUT.pl.md) | [🇹🇷 Türkçe](ABOUT.tr.md) | [🇨🇳 中文](ABOUT.zh.md) | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## Qué significa «Vanced» en este contexto

«Vanced» aquí significa *des-vancear* los valores predeterminados de un proveedor de vuelta a tu elección. Diez proveedores de software del mercado asiático (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) instalan o actualizan sus navegadores, barras de herramientas de búsqueda y componentes de «redirección de búsqueda» que:

- reescriben tu **motor de búsqueda predeterminado** al suyo,
- registran **vectores de secuestro de navegador predeterminado y del menú Inicio**,
- instalan **tareas programadas y servicios** que vuelven a aplicar el secuestro después de reiniciar,
- dejan **marcadores de consentimiento y directorios de datos locales** que mantienen el secuestro vivo a través de las actualizaciones.

AntiVancedCore encuentra todo eso, lo elimina de forma limpia y **bloquea el motor de búsqueda predeterminado** con una política de empresa de Windows para que la próxima actualización del proveedor no pueda recuperarlo en silencio.

## Por qué 10 marcas en un solo repositorio

En origen este proyecto era **10 fork de GitHub separados** (uno por marca), cada uno una copia-pegado del mismo núcleo con constantes de marca intercambiadas. Eso significaba 10× el mantenimiento para un código base y 10× la superficie de errores. En noviembre de 2026 todos los fork se archivaron y el desarrollo se movió aquí, a un monorepo único:

- `antivancedcore/` — el núcleo agnóstico de marca: motores, políticas, respaldo, exclusiones, restauración, actualizador, watchdog, detección de productos, perfiles, informes, CLI, GUI y traducciones a 12 idiomas — todo gobernado por un `BrandConfig`.
- `brands/<name>/` — un envoltorio fino por marca: su motor de detección + constantes `BrandConfig` + los dos puntos de entrada (VANCED / EXTENDED).
- `tools/` — verificadores de consistencia que demuestran que el contrato núcleo↔detect se cumple para cada marca en cada cambio.

Un solo código base, dos ediciones (VANCED / EXTENDED), diez marcas, doce idiomas — y un EXE multi-marcas unificado que puedes llevar en el bolsillo.

## Principios de diseño

| Principio | Lo que significa en la práctica |
|---|---|
| **Solo local** | Sin telemetría, sin descargas de autoactualización, sin datos que salgan de tu máquina. La única llamada de red es la verificación opcional de releases de GitHub que tú activas. |
| **Respaldo antes de eliminar** | Cada sesión de eliminación hace primero una instantánea de las claves de registro, tareas programadas y archivos que va a tocar. Un clic restaura todo. |
| **Permisos de administrador solo para la política** | El escaneo y el informe se ejecutan como usuario normal. Solo la escritura de la política de empresa y la limpieza del registro necesitan administrador. |
| **Exclusiones, no a la fuerza** | Todo lo que desmarques en el diálogo de selección se convierte en una exclusión persistente — los escaneos futuros la respetan automáticamente en vez de insistir. |
| **Watchdog, opcional** | La tarea programada diaria que vuelve a aplicar tu política de búsqueda es opt-in. Si la desactivas, no se deja ninguna tarea oculta detrás. |
| **Consentimiento primero para datos personales** | Los elementos que llevan datos de usuario (archivos de disco en la nube, historial de IME, cookies, exclusiones de antivirus) siempre reciben una confirmación explícita de «¿eliminar permanentemente?» antes de que se elimine algo. |

## Cómo funciona por dentro

1. **Detect** — el motor `<brand>_detect.py` de la marca recorre sus vectores conocidos (claves de registro, entradas de inicio y Run de `HKLM/HKCU`, tareas programadas, servicios, paquetes Appx, sobrescrituras de DNS, prefijos de consentimiento) y emite una lista de hallazgos.
2. **Backup** — `backup.py` toma una instantánea de todo lo que los hallazgos seleccionados refieren, en `%APPDATA%\AntiVancedCore\backup\<session>\`.
3. **Remove** — los hallazgos se eliminan; lo que el usuario desmarcó se une a la lista de exclusiones en su lugar.
4. **Policy** — `policies.py` escribe la política de filtro de búsqueda de empresa `HKLM` para el motor elegido; el watchdog opcional la vuelve a aplicar cada día.
5. **Report** — un registro completo y exportable de lo que se encontró, se eliminó y se omitió — tu pista de auditoría.

## Dónde viven tus datos

Todo el estado local (respaldos, exclusiones, informes, la última sesión de respaldo para restauración) vive bajo:

```
%APPDATA%\AntiVancedCore\
```

Sin registro, sin red, sin nube. Borra esa carpeta y la app vuelve a su estado de fábrica.
