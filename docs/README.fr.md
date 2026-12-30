# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Une seule source de vérité pour la famille Anti\<Brand\>Vanced** — un cœur partagé (`antivancedcore/`) plus un wrapper mince par marque sous `brands/`. Supprime les vecteurs de détournement de navigateur/recherche d'un fournisseur et verrouille le moteur de recherche par défaut via les stratégies d'entreprise Windows.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | **[🇫🇷 Français](README.fr.md)** | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Ce qu'il fait

- 🧪 **Détecte les vecteurs de détournement** — valeurs par défaut du navigateur installées par le fournisseur, clés du registre de redirection de recherche, tâches de démarrage, services et marqueurs de « consentement » du moteur de recherche, chez 10 fournisseurs du marché asiatique (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group).
- 🧹 **Les supprime avec sauvegarde** — chaque session de suppression écrit d'abord une sauvegarde complète (clés du registre, tâches, fichiers) ; un seul clic la restaure.
- 🔒 **Verrouille le moteur de recherche par défaut** — applique une stratégie d'entreprise Windows (SearchFilter `HKLM`) pour qu'un update du fournisseur ne puisse pas récupérer silencieusement la barre de recherche.
- 👁️ **Watchdog optionnel** — une tâche planifiée quotidienne réapplique la stratégie ; une mise à jour nocturne du fournisseur ne gagnera pas la course aux armements.
- 📄 **Rapports & exclusions** — exportez un rapport d'audit complet ; tout ce qui reste décoché devient une exclusion permanente, automatiquement décochée aux scans suivants.

## 🚀 Utilisation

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

- 💾 **Sauvegarde avant suppression** — le registre, les tâches planifiées et les fichiers sont d'abord copiés dans un dossier de sauvegarde ; **Restaurer** réimporte l'ensemble.
- 🚫 **Aucune télémétrie** — l'application ne contacte jamais l'extérieur ; l'appel réseau unique est la vérification optionnelle de la release GitHub.
- 🔐 **Privilèges administrateur uniquement pour la stratégie** — le scan fonctionne sans admin ; les actions sur le registre/stratégie nécessitent un administrateur.
- 🏠 **Strictement local** — tout l'état vit sous `%APPDATA%\AntiVancedCore\` (sauvegardes, exclusions, rapports).

Philosophie complète : [About](ABOUT.md) · Aide et signalements de bugs : [Support](SUPPORT.md)

## ❓ FAQ

**Q : Faut-il des droits administrateur pour l'exécuter ?**
R : Non. Le scan et l'export des rapports fonctionnent avec un utilisateur normal. Seuls l'écriture de la stratégie d'entreprise et le nettoyage du registre nécessitent un administrateur. Lancez l'EXE en admin pour l'ensemble des fonctionnalités.

**Q : La prochaine mise à jour du fournisseur va-t-elle ramener le détournement ?**
R : Sans le watchdog, oui — une mise à jour du fournisseur peut ré-enregistrer ses vecteurs. Activez le **Watchdog** (section Maintenance) pour réappliquer votre stratégie de recherche chaque jour ; c'est exactement son rôle.

**Q : Mon système est-il protégé si quelque chose se passe mal ?**
R : Oui — chaque session de suppression prend d'abord une sauvegarde. **Restaurer la sauvegarde** réimporte les clés du registre, les tâches planifiées et les fichiers de la dernière session. Voir [Support](SUPPORT.md) pour la restauration manuelle.

**Q : L'application contacte-t-elle l'extérieur (phone home) ?**
R : Non. Pas de télémétrie et pas de mise à jour automatique. La seule requête réseau est la vérification optionnelle « nouvelle version disponible », que vous pouvez ignorer ou désactiver.

**Q : Puis-je ajouter une 11ᵉ marque ?**
R : Oui. Ajoutez un `brands/<name>/` avec une `BrandConfig` et un moteur `<name>_detect.py`, enregistrez-le dans `load_all_brands()`, `pyproject.toml` et les scripts de build — le cœur reste inchangé.

## 📥 Installation

**EXE précompilé (recommandé) :** à télécharger depuis les [releases](https://github.com/retvil/antivancedcore/releases) — `antivancedcore.exe` (les 10 marques) ou un `baidu-vanced.exe` par marque, …

**Depuis le code source (développeurs / Intune) :**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Compilation depuis le code source

```bash
python build_all.py --clean         # toutes les 10 marques -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # marques sélectionnées uniquement
python build_all.py --extended      # points d'entrée de l'édition EXTENDED
python build_all.py --multi         # EXE multi-marques unifié
python verify_build.py --skip-gui   # smoke-test de chaque EXE de dist/
python -m pytest tests/ -q          # 22 tests : parité i18n docs + câblage des marques
```

## 🤝 Contribution

- Signalez bugs / demandes de fonctionnalités via [GitHub Issues](https://github.com/retvil/antivancedcore/issues)
- Contribuez aux traductions de `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` et `antivancedcore/translations.py`
- Proposez de nouvelles marques (une `BrandConfig` + moteur detect) ou de nouveaux vecteurs de scan

## 👤 Auteur & support

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Support et signalements de bugs :** [guide de support](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Changelog

[Changelog](../CHANGELOG.md) — chaque version, les 12 langues.

## 📄 Licence

MIT — voir [LICENSE](../LICENSE).
