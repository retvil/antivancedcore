# 🤝 Support & Feedback

[🇬🇧 English](docs/SUPPORT.md) | [🇷🇺 Русский](SUPPORT.ru.md) | [🇺🇦 Українська](SUPPORT.uk.md) | [🇰🇿 Қазақша](SUPPORT.kk.md) | [🇩🇪 Deutsch](SUPPORT.de.md) | **[🇫🇷 Français](SUPPORT.fr.md)** | [🇪🇸 Español](SUPPORT.es.md) | [🇵🇱 Polski](SUPPORT.pl.md) | [🇹🇷 Türkçe](SUPPORT.tr.md) | [🇨🇳 中文](SUPPORT.zh.md) | [🇯🇵 日本語](SUPPORT.ja.md) | [🇹🇼 繁體中文](SUPPORT.zh-TW.md)

## 📮 Comment obtenir de l'aide

Il n'existe pas de canal de support payant. Le mainteneur répond aux rapports de problèmes dans ce dépôt :

- **Ouvrir un issue** sur [github.com/retvil/antivancedcore](https://github.com/retvil/antivancedcore/issues) — utilisez le modèle ci-dessous.
- **Joindre le rapport GUI** — le bouton « Export report » produit un enregistrement complet du scan/de la suppression. Incluez-le pour tout rapport de bug.
- **Joindre le log** — voir « Où est le log ? » ci-dessous.

Aucun issue ne sera traité sans au moins l'un de : le rapport exporté, ou l'extrait de log. Les deux figurent dans le modèle.

## 📝 Modèle de rapport de bug (à coller dans votre issue)

```
--- APP ---
version de antivancedcore:      (menu About / release)
version de Windows:            (Paramètres > Système > À propos)
droits administrateur pendant l'exécution :  oui / non

--- CE QUI S'EST PASSÉ ---
Étapes pour reproduire :
1. 
2. 

Ce que vous attendiez :
Ce qui s'est réellement passé :

--- PREUVES ---
Rapport exporté joint :        oui / non   (bouton « Export report »)
Extrait de log joint :         oui / non
Texte de l'erreur (mot à mot) :  « ... »
```

## 🛟 « Ai-je cassé mon système ? » — guide de restauration

L'application est conçue pour être **totalement réversible** pour tout ce qu'elle supprime.

1. **Ouvrir l'app** — n'importe quelle édition, n'importe quelle marque.
2. Cliquez sur **Restore backup** (dans la section Maintenance).
3. Confirmez — l'app réimporte la dernière session de sauvegarde : les clés du registre, les tâches planifiées et les fichiers sont restaurés tels qu'ils étaient.

Si la GUI est inutilisable, restaurez manuellement depuis le dossier de sauvegarde :

```
%APPDATA%\AntiVancedCore\backup\<session>\
```

Chaque session contient un import `.reg`, un script de restauration des tâches et les fichiers d'origine. Exécutez-les dans cet ordre.

**Ce qui n'est PAS réversible** : les éléments que vous avez explicitement confirmés pour suppression définitive dans le dialogue de consentement (fichiers utilisateur du disque cloud, historique de IME, cookies, exclusions antivirus). Ils sont partis par conception — la confirmation existe pour que vous sachiez dans quelle catégorie vous êtes.

## ❓ FAQ

**L'application contacte-t-elle l'extérieur ?**
Non. Pas de télémétrie, pas de téléchargement de mise à jour automatique. La seule requête réseau est le contrôle optionnel « nouvelle version disponible » que vous pouvez désactiver ; tout le reste est local.

**Pourquoi certaines actions échouent-elles sans administrateur ?**
Le scan, le rapport et la liste d'exclusion fonctionnent en utilisateur normal. Le nettoyage du registre et l'écriture de la stratégie de recherche d'entreprise s'effectuent dans `HKLM`, ce qui requiert un administrateur. Lancez l'EXE en administrateur pour l'ensemble complet des fonctionnalités.

**La prochaine mise à jour du fournisseur ramènera-t-elle le détournement ?**
Sans le watchdog, oui — une mise à jour du fournisseur peut réenregistrer ses vecteurs. Activez le **Watchdog** (section Maintenance) pour réappliquer votre stratégie de recherche chaque jour ; c'est exactement à cela qu'il sert.

**Puis-je l'utiliser sur Windows 10 ?**
Oui, Windows 10 et 11 sont pris en charge. Le mécanisme de stratégie d'entreprise est le même sur les deux.

**Ma langue est absente du sélecteur.**
La GUI embarque 12 langues. Si la vôtre n'y figure pas, ouvrez un issue avec un échantillon de vos chaînes préférées et elle sera ajoutée.

**Est-ce un outil de suppression de virus ?**
Non. Il supprime des *vecteurs de détournement* (valeurs par défaut du navigateur, redirections de recherche, verrous de stratégie). Il ne scanne ni ne supprime de malwares. Pour cela, utilisez un AV/EDR dédié.

## 🗂️ Où est le log / le rapport ?

- **Rapport exporté** — choisissez un chemin d'enregistrement au clic sur « Export report » ; c'est un enregistrement en texte brut de la session.
- **Log de l'app** — `%APPDATA%\AntiVancedCore\log.txt` (rotatif).
- **Sauvegardes** — `%APPDATA%\AntiVancedCore\backup\`.

## ⚖️ Note juridique

Cet outil modifie les politiques de système de votre propre machine à votre demande. Les écritures de stratégies d'entreprise sont de l'administration Windows standard. Utilisez-le sur des machines que vous possédez ou administrez. Les fork par marque archivés (voir le [README](../../README.md)) sont conservés pour l'historique ; tout le développement actif et le support se font ici.
