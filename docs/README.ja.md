# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced シリーズの単一の真実ソース** — 共有コア (`antivancedcore/`) と各ブランド用の薄いラッパー `brands/`。ベンダーのブラウザ/検索ハイジャックベクターを削除し、Windows エンタープライズポリシーでデフォルトの検索エンジンをハードロックします。

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | **[🇯🇵 日本語](README.ja.md)** | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ できること

- 🧪 **ハイジャックベクターを検出** — ベンダーによってインストールされたブラウザのデフォルト設定、検索リダイレクトレジストリキー、起動タスク、サービス、および 10社のアジア市場ベンダー（Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group）の検索エンジン「同意」マーカー
- 🧹 **バックアップと削除** — 各削除セッションはまずフルバックアップ（レジストリキー、タスク、ファイル）を書き込みます; 1クリックで復元
- 🔒 **デフォルト検索エンジンをハードロック** — Windows エンタープライズポリシー (`HKLM` SearchFilter) を適用し、ベンダーの更新がこっそり検索ボックスを奪還できないようにします
- 👁️ **オプションの見守り** — 毎日のスケジュールタスクがポリシーを再適用します; ベンダーの夜間更新は軍拡競争に勝てません
- 📄 **レポートと除外** — フル監査レポートをエクスポートします; 未チェックの項目は永続的な除外項目となり、今後のスキャンで自動的に外されます

## 📖 使用方法

プリビルドバイナリ: [releases](https://github.com/retvil/antivancedcore/releases)。

### GUI (シングルブランドまたはマルチブランド)

```
antivancedcore.exe                     # ユニファイド EXE: 実行時に任意のブランドを選択
antivancedcore.exe --list-engines      # バンドルされたブランドエンジンを一覧表示
```

ブランドごとの EXE（`baidu-vanced.exe` など）も存在します — 下の[ブランド表](#ブランド)を参照。

### CLI (対話非対応、Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### エディション

シングルコードベース、各ブランドあたり 2 つのエントリポイント:

- **VANCED** (`main.py`) — ブランドのブラウザと検索ハイジャックベクター。
- **EXTENDED** (`main_extended.py`) — VANCED が行うすべてのこと、さらにブランドのバンドル製品（メールクライアント、クラウドドライブ、ストア、ローカルデータディレクトリ）。

## 🧩 ブランド

| dir | 検出モジュール | アーカイブされたフォーク |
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

各ブランドディレクトリはその `<brand>_detect.py` エンジン、すべてのブランド定数を持つ `BrandConfig`、および `main.py` / `main_extended.py` エントリポイントを保持します。コアは `BrandConfig` **だけ**から読み込みます — 検出エンジンはそれを除く唯一のブランド固有コードです。

## 🛡️ セキュリティモデル

- 💾 **削除前にバックアップ** — レジストリ、スケジュールタスク、ファイルはバックアップフォルダにスナップショットされます; **復元** はすべてを再インポートします
- 🚫 **テレメトリなし** — アプリは外部サーバーへの通信は一切行いません; 唯一のネットワークコールはオプションの GitHub リリースチェックです
- 🔐 **ポリシーのみ管理者権限** — スキャンは管理者なしで実行できます; レジストリ/ポリシー操作は管理者権限が必要です
- 🏠 **完全ローカル** — すべてのステートは `%APPDATA%\AntiVancedCore\` に保持されます（バックアップ、除外、レポート）

完全なフィロソフィー: [概要](docs/ABOUT.md) · ヘルプ & バグ報告: [サポート](docs/SUPPORT.md)

## 💻 ソースからビルド

```bash
pip install -e ".[dev]"
python build_all.py --clean         # すべて 10 のブランド -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # 選択されたブランドのみ
python build_all.py --extended      # EXTENDED 版エントリポイント
python build_all.py --multi         # ユニファイドマルチブランド EXE
python verify_build.py --skip-gui   # dist/ の各 EXE でスモークテスト
python -m pytest tests/ -q          # 16 件のテスト: i18n 対応 + ブランド接続
```

## 📊 チェンジログ · 🤝 サポート

- [Changelog](CHANGELOG.md) — すべてのリリース、全 12 言語。
- [Support](docs/SUPPORT.md) — バグレポートテンプレート、「システムを壊していないか？」ガイド。
- [About](docs/ABOUT.md) — これが何か、なぜ 10 のフォークが 1 つのリポジトリになったか。

## 📝 ライセンス

MIT — [LICENSE](LICENSE) を参照。