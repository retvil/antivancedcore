# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced 系列的單一真實來源** — 共享核心 (`antivancedcore/`) 再加上 `brands/` 下每個品牌薄薄的包裝層。移除供應商的瀏覽器／搜尋劫持向量，並透過 Windows 企業策略硬式鎖定預設搜尋引擎。

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | **[🇹🇼 繁體中文](README.zh-TW.md)**

## ✨ 它做了什麼

- 🧪 **偵測劫持向量** — 供應商安裝的瀏覽器預設設定、搜尋重新導向的登錄機碼、啟動任務、服務，以及 10 個亞洲市場供應商（Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group）中的搜尋引擎「同意」標記
- 🧹 **帶備份的移除** — 每次移除會話首先寫入完整備份（登錄機碼、任務、檔案）；一鍵復原
- 🔒 **硬式鎖定預設搜尋引擎** — 套用 Windows 企業策略 (`HKLM` SearchFilter)，使供應商的更新無法悄悄奪回搜尋框
- 👁️ **可選守護** — 每日排程任務重新套用策略；供應商的夜間更新無法在軍備競賽中勝出
- 📄 **報告與排除** — 導出完整審計報告；任何未勾選的內容將變成持久排除項，未來掃描時自動取消勾選

## 🚀 如何使用

預編譯二進制檔: [releases](https://github.com/retvil/antivancedcore/releases)。

### GUI (單品牌或多品牌)

```
antivancedcore.exe                     # 整合 EXE: 執行時挑選任意品牌
antivancedcore.exe --list-engines      # 列出內建的品牌引擎
```

各品牌的個別 EXE（`baidu-vanced.exe` 等）也存在 — 見下方[品牌表](#品牌)。

### CLI (非交互式，Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### 版本

單代碼庫，每個品牌兩個入口：

- **VANCED** (`main.py`) — 品牌的瀏覽器與搜尋劫持向量。
- **EXTENDED** (`main_extended.py`) — VANCED 做的一切，再加上品牌的隨附產品（郵件客戶端、雲端硬碟、商店、本機資料目錄）。

## 🧩 品牌

| dir | 偵測模組 | 已歸檔 fork |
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

每個品牌目錄持有其 `<brand>_detect.py` 引擎、包含所有品牌常數的 `BrandConfig`，以及 `main.py` / `main_extended.py` 入口點。核心 **僅** 從 `BrandConfig` 讀取 — 偵測引擎是除了它之外的唯一品牌特定程式碼。

## 🛡️ 安全模型

- 💾 **刪除前備份** — 登錄機碼、排程任務與檔案被快照到備份資料夾；**恢復** 重新導入一切
- 🚫 **無遙測** — 應用從不聯網；唯一的網路調用是可選的 GitHub 發行版檢查
- 🔐 **僅策略需要管理員權限** — 掃描無需管理員；登錄機碼／策略操作需要管理員
- 🏠 **全部本地** — 所有狀態都駐留在 `%APPDATA%\AntiVancedCore\`（備份、排除、報告）

完整哲學：[關於](docs/ABOUT.md) · 協助 & 錯誤報告：[支援](docs/SUPPORT.md)

## ❓ FAQ

**Q: 管理員權限が必要ですか？**
A:いいえ。スキャンとレポートのエクスポートは通常のユーザーでも実行できます。レジストリ/ポリシーの操作は管理者権限が必要です。完全な機能を使用するには、EXEを管理者として実行してください。

**Q: ベンダーの次の更新でハイジャックが戻ってきますか？**
A:いいえ、ウォッチドッグ（メンテナンスセクション）を有効にすると、 daily にポリシーが再適用されます; それがその目的です。

**Q: システムがうまくいかない場合、私のシステムは保護されていますか？**
A:はい — すべての削除セッションは最初にバックアップを取ります。バックアップを復元すると、最後のセッションのレジストリキー、スケジュールされたタスク、およびファイルが再インポートされます。手動復元パスについては[サポート]を参照してください。

**Q: これをホームに電話しますか？**
Aいいえ。テレメトリと自動更新はありません。唯一のネットワークリクエストは、無視または無効化できるオプションの「新しいバージョンが利用可能」チェックです。

**Q: 11番目のブランドを追加できますか？**
Aはい。`brands/<name>/` ディレクトリに BrandConfig と `<name>_detect.py` エンジンを追加し、`load_all_brands()`、`pyproject.toml` およびビルドスクリプトで登録します — コアは変更されていません。

## 📥 安裝

**預先ビルドされた EXE (推奨):** [releases](https://github.com/retvil/antivancedcore/releases) からダウンロード — `antivancedcore.exe` (すべての 10 ブランド) または 1 つのブランド用の `baidu-vanced.exe`, 等。

**からソース (開発者 / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 從原始碼建置

```bash
python build_all.py --clean         # all 10 brands -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # selected brands only
python build_all.py --extended      # EXTENDED edition entry points
python build_all.py --multi         # unified multi-brand EXE
python verify_build.py --skip-gui   # smoke-test every EXE in dist/
python -m pytest tests/ -q          # 22 tests: i18n docs parity + brand wiring
```

## 🤝 貢獻

- バグ / 機能リクエストは [GitHub Issues](https://github.com/retvil/antivancedcore/issues) より報告してください
- `docs/README.<lang>.md`、`docs/CHANGELOG.<lang>.md`、`docs/ABOUT.<lang>.md`、`docs/SUPPORT.<lang>.md` および `antivancedcore/translations.py` への翻訳に貢献してください
- 新しいブランド（`BrandConfig` + 検出エンジン）または新しいスキャンベクターを提案してください

## 👤 作者 & 支援

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**サポート & バグ報告:** [SUPPORT.md](docs/SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 更新日誌

[更新日誌](../CHANGELOG.md) — 每個版本，全部 12 種語言。

## 📝 授權

MIT — [LICENSE](LICENSE) を参照。