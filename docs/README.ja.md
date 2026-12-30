# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced シリーズの単一の真実ソース** — 共有コア (`antivancedcore/`) と各ブランド用の薄いラッパー `brands/`。ベンダーのブラウザ/検索ハイジャックベクターを削除し、Windows エンタープライズポリシーでデフォルトの検索エンジンをハードロックします。

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | **[🇯🇵 日本語](README.ja.md)** | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ なにをするか

- 🧪 **ハイジャックベクターを検出** — ベンダーによってインストールされたブラウザのデフォルト設定、検索リダイレクトレジストリキー、起動タスク、サービス、および 10社のアジア市場ベンダー（Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group）の検索エンジン同意マーカー
- 🧹 **バックアップと削除** — 各削除セッションはまずフルバックアップ（レジストリキー、タスク、ファイル）を書き込みます; 1クリックで復元
- 🔒 **デフォルト検索エンジンをハードロック** — Windows エンタープライズポリシー (`HKLM` SearchFilter) を適用し、ベンダーの更新がこっそり検索ボックスを奪還できないようにします
- 👁️ **オプションの見守り** — 毎日のスケジュールタスクがポリシーを再適用します; ベンダーの夜間更新は軍拡競争に勝てません
- 📄 **レポートと除外** — フル監査レポートをエクスポートします; 未チェックの項目は永続的な除外項目となり、今後のスキャンで自動的に外されます

## 🚀 使い方

Prebuilt binaries: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (シングルブランドまたはマルチブランド)

```
antivancedcore.exe                     # ユニファイド EXE: 実行時に任意のブランドを選択
antivancedcore.exe --list-engines      # バンドルされたブランドエンジンを一覧表示
```

Per-brand EXEs (`baidu-vanced.exe` など) も存在します — 下の[ブランド表](#ブランド)を参照。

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

## ❓ FAQ

**Q: 管理者権限が必要ですか？**
A:いいえ。スキャンとレポートのエクスポートは通常のユーザーでも実行できます。レジストリ/ポリシーの操作は管理者権限が必要です。完全な機能を使用するには、EXEを管理者として実行してください。

**Q: ベンダーの次の更新でハイジャックが戻ってきますか？**
A:いいえ、ウォッチドッグ（メンテナンスセクション）を有効にすると、 daily にポリシーが再適用されます; それがその目的です。

**Q: システムがうまくいかない場合、私のシステムは保護されていますか？**
A:はい — すべての削除セッションは最初にバックアップを取ります。バックアップを復元すると、最後のセッションのレジストリキー、スケジュールされたタスク、およびファイルが再インポートされます。手動復元パスについては[サポート]を参照してください。

**Q: これをホームに電話しますか？**
Aいいえ。テレメトリと自動更新はありません。唯一のネットワークリクエストは、無視または無効化できるオプションの「新しいバージョンが利用可能」チェックです。

**Q: 11番目のブランドを追加できますか？**
Aはい。`brands/<name>/` ディレクトリに BrandConfig と `<name>_detect.py` エンジンを追加し、`load_all_brands()`、`pyproject.toml` およびビルドスクリプトで登録します — コアは変更されていません。

## 📥 インストール

**預先ビルドされた EXE (推奨):** [releases](https://github.com/retvil/antivancedcore/releases) からダウンロード — `antivancedcore.exe` (すべての 10 ブランド) または 1 つのブランド用の `baidu-vanced.exe`, 等。

**からソース (開発者 / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 ソースからビルド

```bash
python build_all.py --clean         # all 10 brands -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # selected brands only
python build_all.py --extended      # EXTENDED edition entry points
python build_all.py --multi         # unified multi-brand EXE
python verify_build.py --skip-gui   # smoke-test every EXE in dist/
python -m pytest tests/ -q          # 22 tests: i18n docs parity + brand wiring
```

## 🤝 貢献

- バグ / 機能リクエストは [GitHub Issues](https://github.com/retvil/antivancedcore/issues) より報告してください
- `docs/README.<lang>.md`、`docs/CHANGELOG.<lang>.md`、`docs/ABOUT.<lang>.md`、`docs/SUPPORT.<lang>.md` および `antivancedcore/translations.py` への翻訳に貢献してください
- 新しいブランド（`BrandConfig` + 検出エンジン）または新しいスキャンベクターを提案してください

## 👤 著者 & サポート

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**サポート & バグ報告:** [SUPPORT.md](docs/SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 変更履歴

[変更履歴](../CHANGELOG.md) — すべてのリリース、全 12 言語。

## 📝 ライセンス

MIT — [LICENSE](LICENSE) を参照。