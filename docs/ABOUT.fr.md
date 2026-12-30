# ℹ️ À propos d'AntiVancedCore

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | [🇩🇪 Deutsch](ABOUT.de.md) | **[🇫🇷 Français](ABOUT.fr.md)** | [🇪🇸 Español](ABOUT.es.md) | [🇵🇱 Polski](ABOUT.pl.md) | [🇹🇷 Türkçe](ABOUT.tr.md) | [🇨🇳 中文](ABOUT.zh.md) | [🇯🇵 日本語](ABOUT.ja.md) | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## Qu'est-ce que « Vanced » dans ce contexte

« Vanced » signifie ici *dé-vancer* les valeurs par défaut d'un fournisseur pour revenir à votre choix. Dix fournisseurs de logiciels du marché asiatique (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) installent ou mettent à jour leurs navigateurs, leurs barres d'outils de recherche et leurs composants de « redirection de recherche » qui :

- réécrivent votre **moteur de recherche par défaut** au leur,
- enregistrent des **vecteurs de détournement par défaut du navigateur et du menu Démarrer**,
- installent des **tâches planifiées et services** qui réappliquent le détournement après les redémarrages,
- laissent des **marqueurs de consentement et dossiers de données locaux** qui maintiennent le détournement en vie à travers les mises à jour.

AntiVancedCore trouve tout cela, le supprime proprement, et **verrouille le moteur de recherche par défaut** avec une stratégie d'entreprise Windows pour que la prochaine mise à jour du fournisseur ne puisse pas le récupérer silencieusement.

## Pourquoi 10 marques dans un seul dépôt

À l'origine, ce projet était **10 fork GitHub séparés** (un par marque), chacun une copie-coller du même cœur avec les constantes de marque互换. Cela représentait 10× la maintenance pour une seule base de code et 10× la surface de bugs. En novembre 2026, tous les fork ont été archivés et le développement s'est déplacé ici, dans un monorepo unique :

- `antivancedcore/` — le cœur indépendant de la marque : moteurs, stratégies, sauvegarde, exclusions, restauration, updater, watchdog, détection de produits, profils, rapports, CLI, GUI et traductions en 12 langues — le tout piloté par une `BrandConfig`.
- `brands/<name>/` — un wrapper mince par marque : son moteur de détection + les constantes `BrandConfig` + les deux points d'entrée (VANCED / EXTENDED).
- `tools/` — des vérificateurs de cohérence qui prouvent que le contrat cœur↔detect tient pour chaque marque à chaque modification.

Une seule base de code, deux éditions (VANCED / EXTENDED), dix marques, douze langues — et un EXE multi-marques unifié que l'on peut emporter dans sa poche.

## Principes de conception

| Principe | Ce que cela signifie concrètement |
|---|---|
| **Strictement local** | Aucune télémétrie, aucun téléchargement de mise à jour automatique, aucune donnée ne quitte votre machine. L'appel réseau unique est la vérification optionnelle de release GitHub que vous déclenchez vous-même. |
| **Sauvegarde avant suppression** | Chaque session de suppression prend d'abord un instantané des clés du registre, tâches planifiées et fichiers qu'elle s'apprête à toucher. Un clic restaure l'ensemble. |
| **Privilèges administrateur uniquement pour la stratégie** | Le scan et le rapport s'exécutent en utilisateur normal. Seule l'écriture de la stratégie d'entreprise et le nettoyage du registre exigent un administrateur. |
| **Exclusions, pas de contrainte** | Tout ce que vous décochez dans la boîte de dialogue de sélection devient une exclusion persistante — les scans futurs la respectent automatiquement, au lieu d'insister. |
| **Watchdog, optionnel** | La tâche quotidienne qui réapplique votre stratégie de recherche est opt-in. Si vous la désactivez, aucune tâche cachée n'est laissée derrière. |
| **Consentement d'abord pour les données personnelles** | Les éléments portant des données d'utilisateur (fichiers de disque cloud, historique de IME, cookies, exclusions antivirus) reçoivent toujours une confirmation explicite « supprimer définitivement ? » avant qu'quoi que ce soit soit supprimé. |

## Comment ça fonctionne en interne

1. **Detect** — le moteur `<brand>_detect.py` de la marque parcourt ses vecteurs connus (clés du registre, entrées de démarrage & Run `HKLM/HKCU`, tâches planifiées, services, paquets Appx, override DNS, préfixes de consentement) et émet une liste de détections.
2. **Backup** — `backup.py` prend un instantané de tout ce que les détections sélectionnées référencent, dans `%APPDATA%\AntiVancedCore\backup\<session>\`.
3. **Remove** — les détections sont supprimées ; ce que l'utilisateur a décoché rejoint la liste d'exclusion à la place.
4. **Policy** — `policies.py` écrit la stratégie de filtre de recherche d'entreprise `HKLM` pour le moteur choisi ; le watchdog optionnel la réapplique chaque jour.
5. **Report** — un enregistrement complet et exportable de ce qui a été trouvé, supprimé et sauté — votre trace d'audit.

## Où vivent vos données

Tout l'état local (sauvegardes, exclusions, rapports, dernière session de sauvegarde pour restauration) vit sous :

```
%APPDATA%\AntiVancedCore\
```

Pas de registre, pas de réseau, pas de cloud. Supprimez ce dossier et l'application revient à son état d'usine.
