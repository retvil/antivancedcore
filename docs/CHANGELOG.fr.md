# 📋 Changelog

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | **[🇫🇷 Français](CHANGELOG.fr.md)** | [🇪🇸 Español](CHANGELOG.es.md) | [🇯🇵 日本語](CHANGELOG.ja.md) | [🇵🇱 Polski](CHANGELOG.pl.md) | [🇹🇷 Türkçe](CHANGELOG.tr.md) | [🇨🇳 中文](CHANGELOG.zh.md) | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ Ajouts & Améliorations

- 🌍 **GUI en 12 langues** — le japonais (`日本語`) et le chinois traditionnel (`繁體中文`) font leur entrée dans le sélecteur de langues ; la détection automatique mappe la locale système zh-Hant-TW (LANGID 10404) vers la nouvelle langue `zh-TW` au lieu de la regrouper dans le chinois simplifié.
- 📋 **Documentation localisée** — README, Changelog, About et Support sont désormais disponibles dans les 12 langues ; un test de parité garantit qu'aucune langue ne prend du retard.

## 🚀 [1.3.0] - 2026-11-24

### ✨ Ajouts & Améliorations

- 🧩 **Sélection multi-marques** — choisissez plusieurs fournisseurs d'un coup et appuyez sur **« Scan selected »** ; une seule passe de scan sur toutes les marques choisies.
- 🎨 **Rafraîchissement du layout en cartes** — grille d'actions rapides 2×2, sélecteur de marque principal, compteur « trouvé » en direct ; toute la GUI se lit comme des cartes au lieu de formulaires empilés.

## 🚀 [1.2.0] - 2026-11-23

### ✨ Ajouts & Améliorations

- 📦 **EXE unifié multi-marques** — `antivancedcore.exe` embarque les 10 marques dans une seule binary avec un sélecteur de marque au runtime (`--list-engines` pour inspecter) ; plus de téléchargement séparé par marque.
- 🏭 **Compilation groupée** — `build_all.py` compile toutes les marques (VANCED + EXTENDED) en une seule exécution, plus `verify_build.py` qui fait un smoke-test de chaque EXE.

## 🚀 [1.1.0] - 2026-11-22

### 🔧 Corrections

- Finalisation de la refonte du cœur en 10 marques : dix bogues latents de runtime trouvés et corrigés dans les wrappers de marque et le cœur partagé.
- Vérificateurs de cohérence (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) déplacés dans un emplacement stable et intégrés à CI.

## 🚀 [1.0.0] - 2026-11-20

### ✨ Ajouts & Améliorations

- 🏗️ **Fondation monorepo** — un cœur partagé (`antivancedcore/`) plus un wrapper mince par marque sous `brands/` ; remplace les 10 fork GitHub séparés précédents comme source unique de vérité.
- 🏷️ **Les 10 marques à bord** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, chacune avec un moteur piloté par `BrandConfig`.
- 🧪 **Tests de câblage des marques** — `test_brand.py` valide la config et le module detect de chaque marque ; `test_core_wiring.py` lance le scan réel pour les 10 marques × 2 profils.
- 💾 **Sauvegarde & restauration** — chaque session de suppression prend d'abord une sauvegarde ; une restauration en un clic réimporte clés du registre, tâches et fichiers.
- 🛡️ **Exclusions** — les éléments décochés rejoignent une liste d'exclusion persistante, automatiquement décochés aux scans futurs.
- 👁️ **Watchdog** — tâche quotidienne optionnelle qui réapplique la stratégie du moteur de recherche pour qu'un update du fournisseur ne puisse pas gagner.
- 📄 **Export du rapport** — le rapport complet de scan/suppression est exporté vers un fichier, pour l'audit ou le support.

- 🌍 **i18n** — GUI localisé en 12 langues, parité des clés garantie par des tests.
## [0.9.0] - 2026-11-20

- 🔧 Corrections EXE figés : résolution du module detect de marque et imports du cœur qualifiés pour que chaque build PyInstaller fonctionne de façon autonome.
- 📚 README enrichi avec les instructions de compilation et de release complètes (`build_all.py`, `verify_build.py`, tableau des éditions).
- 🏭 Builds d'EXE par marque : 10 logos de marque + workflows GitHub CI/release.

## [0.1.0] - 2026-11-20

- 🎉 Première release du monorepo AntiVancedCore.
