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

## 📖 如何使用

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

完整哲學：[關於](ABOUT.md) · 協助 & 錯誤報告：[支援](SUPPORT.md)

## ❓ 常見問題

**問：執行需要管理員權限嗎？**
答：不需要。掃描與報告匯出可是一般使用者執行。只有企業策略寫入與登錄機碼清理需要管理員。要取得完整功能，請以管理員身分執行 EXE。

**問：供應商下次更新會把劫持帶回來嗎？**
答：沒開 Watchdog 會 — 供應商的更新可能重新註冊它的向量。啟用 **Watchdog**（維護一節）可讓搜尋策略每日重新套用；它就是為此而設。

**問：萬一出錯，系統有被保護嗎？**
答：有 — 每次移除會話都先做備份。**還原備份** 會重新匯入最後一次會話的登錄機碼、工作與檔案。手動還原步驟請見 [支援](SUPPORT.md)。

**問：應用會對外連線嗎？**
答：不會。沒有遙測、沒有自動更新。唯一的網路請求是可選的「有新版本可用」檢查，可忽略或關閉。

**問：可以加第 11 個品牌嗎？**
答：可以。在 `brands/<name>/` 新增含 `BrandConfig` 與 `<name>_detect.py` 引擎，並註冊到 `load_all_brands()`、`pyproject.toml` 與建置腳本 — 核心不需改動。

## 📥 安裝

**預先編譯 EXE（建議）：** 從 [releases](https://github.com/retvil/antivancedcore/releases) 下載 — `antivancedcore.exe`（全 10 品牌）或各品牌的 `baidu-vanced.exe` 等。

**從原始碼（開發者 / Intune）：**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 從原始碼建置

```bash
python build_all.py --clean         # 所有 10 個品牌 -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # 只選定的品牌
python build_all.py --extended      # EXTENDED 版本入口
python build_all.py --multi         # 統一多品牌 EXE
python verify_build.py --skip-gui   # 對 dist/ 中每個 EXE 進行冒煙測試
python -m pytest tests/ -q          # 22 個測試：i18n 對齊 + 品牌配接
```

## 🤝 貢獻

- Bug 與功能請求請透過 [GitHub Issues](https://github.com/retvil/antivancedcore/issues) 回報
- 翻譯請貢獻到 `docs/README.<lang>.md`、`docs/CHANGELOG.<lang>.md`、`docs/ABOUT.<lang>.md`、`docs/SUPPORT.<lang>.md` 以及 `antivancedcore/translations.py`
- 歡迎建議新品牌（`BrandConfig` + 偵測引擎）或新的掃描向量

## 👤 作者 & 支援

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**支援 & 錯誤報告：** [支援指南](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

## 📊 更新日誌

[更新日誌](../CHANGELOG.md) — 每個版本，全部 12 種語言。

## 📝 授權

MIT — 見 [LICENSE](LICENSE)。