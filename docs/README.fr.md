# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Une seule source de vérité pour la famille Anti\<Brand\>Vanced** — un cœur partagé (`antivancedcore/`) plus un wrapper mince par marque sous `brands/`. Supprime les vecteurs de détournement de navigateur/recherche d'un fournisseur et verrouille le moteur de recherche par défaut via les stratégies d'entreprise Windows.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | **[🇫🇷 Français](README.fr.md)** | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Ce qu'il fait

- 🧪 **Détecte les vecteurs de détournement** — valeurs par défaut du navigateur installées par le fournisseur, clés du registre de redirection de recherche, tâches de démarrage, services et marqueurs de « consentement » du moteur de recherche, chez 10 fournisseurs du marché asiatique (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Les supprime avec sauvegarde** — chaque session de suppression écrit d'abord une sauvegarde complète (clés du registre, tâches, fichiers) ; une seule clic la restaure.
- 🔒 **Verrouille le moteur de recherche par défaut** — applique une stratégie d'entreprise Windows (SearchFilter `HKLM`) pour qu'un update du fournisseur ne puisse pas récupérer silencieusement la barre de recherche.
- 👁️ **Watchdog optionnel** — une tâche planifiée quotidienne réapplique la stratégie ; une mise à jour nocturne du fournisseur ne gagnera pas la course aux armements.
- 📄 **Rapports & exclusions** — exportez un rapport d'audit complet ; tout ce qui reste décoché devient une exclusion permanente, automatiquement décochée aux scans suivants.

## 📖 Utilisation

Binaires précompilés : [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (mono-marque ou multi-marques)

```
antivancedcore.exe                     # EXE unifié : choisissez l'une des 10 marques au runtime
antivancedcore.exe --list-engines      # lister les moteurs de marque embarqués
```

Les EXE par marque (`baidu-vanced.exe`, …) existent aussi — voir le [tableau des marques](#-marques) ci-dessous.

### CLI (non interactif, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Éditions

Une seule base de code, deux points d'entrée par marque :

- **VANCED** (`main.py`) — les vecteurs de détournement du navigateur et de la recherche de la marque.
- **EXTENDED** (`main_extended.py`) — tout ce que fait VANCED, plus les produits embarqués de la marque (clients mail, disques cloud, stores, dossiers de données locaux).

## 🧩 Marques

| dir | module detect | Fork archivé |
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

Chaque dossier de marque contient son moteur `<brand>_detect.py`, une `BrandConfig` avec toutes les constantes de la marque, et les points d'entrée `main.py` / `main_extended.py`. Le cœur ne lit **que** la `BrandConfig` — le moteur detect est le seul code propre à la marque, en dehors de celle-ci.

## 🛡️ Modèle de sécurité

- 💾 **Sauvegarde avant suppression** — le registre, les tâches planifiées et les fichiers sont instantanément copiés dans un dossier de sauvegarde ; **Restaurer** réimporte l'ensemble.
- 🚫 **Aucune télémétrie** — l'application ne contacte jamais l'extérieur ; l'appel réseau unique est la vérification optionnelle de la release GitHub.
- 🔐 **Privilèges administrateur uniquement pour la stratégie** — le scan fonctionne sans admin ; les actions sur le registre/stratégie nécessitent un administrateur.
- 🏠 **Strictement local** — tout l'état vit sous `%APPDATA%\AntiVancedCore\` (sauvegardes, exclusions, rapports).

Philosophie complète : [About](ABOUT.md) · Aide et signalements de bugs : [Support](SUPPORT.md)

## 💻 Compilation depuis le code source

```bash
pip install -e ".[dev]"
python build_all.py --clean         # toutes les 10 marques -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # marques sélectionnées uniquement
python build_all.py --extended       # points d'entrée de l'édition EXTENDED
python build_all.py --multi         # EXE multi-marques unifié
python verify_build.py --skip-gui   # smoke-test de chaque EXE de dist/
python -m pytest tests/ -q          # 16 tests : parité i18n + câblage des marques
```

## 📊 Changelog · 🤝 Support

- [Changelog](../CHANGELOG.md) — chaque version, les 12 langues.
- [Support](SUPPORT.md) — modèle de signalement de bug, guide « ai-je cassé mon système ? ».
- [About](ABOUT.md) — ce que c'est et pourquoi 10 forks sont devenus un seul dépôt.

## 📝 Licence

MIT — voir [LICENSE](../LICENSE).
