# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced 系列的單一真實來源** — 共享核心 (`antivancedcore/`) 加上每個品牌薄薄的包裝器在 `brands/`。移除供應商的瀏覽器/搜索劫持向量並通過 Windows 企業策略硬鎖定預設搜索引擎。

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | [🇨🇳 中文](README.zh.md) | [🇯🇵 日本語](README.ja.md) | **[🇹🇼 繁體中文](README.zh-TW.md)**

**[🇹🇼 繁體中文](docs/README.zh-TW.md)** | [🇬🇧 English](README.md) | [🇷🇺 Русский](docs/README.ru.md) | [🇺🇦 Українська](docs/README.uk.md) | [🇰🇿 Қазақша](docs/README.kk.md) | [🇩🇪 Deutsch](docs/README.de.md) | [🇫🇷 Français](docs/README.fr.md) | [🇪🇸 Español](docs/README.es.md) | [🇵🇱 Polski](docs/README.pl.md) | [🇹🇷 Türkçe](docs/README.tr.md) | [🇨🇳 中文](docs/README.zh.md) | [🇯🇵 日本語](docs/README.ja.md)

## ✨ 它做了什麼

- 🧪 **檢測劫持向量** — 供應商安裝的瀏覽器預設設定、搜索重定向登錄鍵、啟動任務、服務，以及 10 個亞洲市場供應商（Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group）中的搜索引擎「同意」標記
- 🧹 **帶有備份的移除** — 每次移除會話首先寫入完整備份（登錄 keys、任務、文件）；一鍵復原
- 🔒 **硬鎖定預設搜索引擎** — 應用 Windows 企業策略 (`HKLM` SearchFilter)，以供應商的更新無法靜默地重新佔用搜索框
- 👁️ **可選守護** — 每日計畫任務重新應用策略；供應商的夜間更新無法在軍備競爭中獲勝
- 📄 **報告與排除** — 導出完整審計報告；任何未勾選的內容將變成持久排除項，未來掃描時自動取消勾選

## 📖 如何使用

預編譯二進制檔: [releases](https://github.com/retvil/antivancedcore/releases)。

### GUI (單品牌或多品牌)

```
antivancedcore.exe                     # 整合 EXE: 執行時挑選任意品牌
antivancedcore.exe --list-engines      # 列出綁定的品牌引擎
```

Per-brand EXEs (`baidu-vanced.exe`, …) also exist — see the [Brand table](#-brands) below.

### CLI (非交互式，Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### 版本

單代碼庫，每個品牌兩個入口：

- **VANCED** (`main.py`) — 品牌的瀏覽器和搜索劫持向量。
- **EXTENDED** (`main_extended.py`) — VANCED 做的一切，再加上品牌的綁定產品（郵件客戶端、雲驅動、商店、本地數據目錄）。

## 🧩 品牌

| dir | 檢測模組 | 歸檔分支 |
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

每個品牌目錄持有其 `<brand>_detect.py` 引擎、包含所有品牌常數的 `BrandConfig`，以及 `main.py` / `main_extended.py` 入口點。核心 **僅** 從 `BrandConfig` 讀取 — 檢測引擎是除它之外的唯一品牌特定代碼。

## 🛡️ 安全模型

- 💾 **刪除前備份** — 注冊表、計劃任務和文件被快照到備份文件夾；**恢復** 重新導入一切
- 🚫 **無遙測** — 應用從不聯網；唯一的網路調用是可選的 GitHub 發行版檢查
- 🔐 **僅策略需要管理員權限** — 掃描無需管理員；注冊表/策略操作需要管理員
- 🏠 **全部本地** — 所有狀態都驻留在 `%APPDATA%\AntiVancedCore\`（備份、排除、報告）

完整哲學：[關於](docs/ABOUT.md) · 帮助 & 錯誤報告：[支持](docs/SUPPORT.md)

## 💻 源碼構建

```bash
pip install -e ".[dev]"
python build_all.py --clean         # 所有 10 個品牌 -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # 只選定的品牌
python build_all.py --extended      # EXTENDED 版本入口
python build_all.py --multi         # 統一多品牌 EXE
python verify_build.py --skip-gui   # 在 dist/ 中的每個 EXE 進行煙雲測試
python -m pytest tests/ -q          # 16 個測試：i18n parity + 品牌布線
```