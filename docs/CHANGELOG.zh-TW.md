# 📋 Changelog

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | [🇫🇷 Français](CHANGELOG.fr.md) | [🇪🇸 Español](CHANGELOG.es.md) | [🇯🇵 日本語](CHANGELOG.ja.md) | [🇵🇱 Polski](CHANGELOG.pl.md) | [🇹🇷 Türkçe](CHANGELOG.tr.md) | [🇨🇳 中文](CHANGELOG.zh.md) | **[🇹🇼 繁體中文](CHANGELOG.zh-TW.md)**

## 🚀 [1.4.0] - 2026-12-30

### ✨ 新增與改進

- 🌍 **12 種語言 GUI** — 新增日語 (`日本語`) 和繁體中文 (`繁體中文`) 語言選擇器; 自動偵測將系統區域設定 zh-Hant-TW (LANGID 10404) 對應到新的 `zh-TW` 語言，而不是將其合併為簡體中文。
- 📋 **本地化文檔** — README、Changelog、About 和 Support 現在都可以取得全部 12 種語言; 完整性測試強制執行沒有任何語言落後於其他語言。

## 🚀 [1.3.0] - 2026-11-24

### ✨ 新增與改進

- 🧩 **多品牌選擇** — 一次性挑選多個供應商並按 "Scan selected" (執行掃描)；一次掃描選定的每個品牌。
- 🎨 **卡片式布局刷新** — 2×2 快速操作網格、品牌選擇器、實時 "found" 計數；整個 GUI 現在以卡片形式而不是堆疊的表單呈現。

## 🚀 [1.2.0] - 2026-11-23

### ✨ 新增與改進

- 📦 **統一多品牌 EXE** — `antivancedcore.exe` 將所有 10 個品牌捆綁到單個二進位檔，並於執行時品牌選擇器 (`--list-engines` 查看引擎) 進行選擇；無需每個品牌單獨下載。
- 🏭 **批量建構** — `build_all.py` 單次執行建構所有 10 個品牌 (VANCED + EXTENDED)，另外 `verify_build.py` 為每個 EXE 執行煙雲測試。

## 🚀 [1.1.0] - 2026-11-22

### 🔧 修復

- 完成 10 個品牌核心重構：在品牌包裝器和共享核心中找到並修復 10 個運行時 Bug。
- 一致性檢查器 (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) 遷移到穩定位置並接入 CI。

## 🚀 [1.0.0] - 2026-11-20

### ✨ 新增與改進

- 🏗️ **Monorepo 基礎** — 一個共享核心 (`antivancedcore/`) 加上每個品牌薄薄的包裝器 under `brands/`；取代以前的 10 個獨立 GitHub 分叉作為單一真理來源。
- 🏷️ **全部 10 個品牌上線** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, 每個都有 `BrandConfig` 驅動的引擎。
- 🧪 **品牌線路測試** — `test_brand.py` 驗證每個品牌的配置和檢測模組；`test_core_wiring.py` 執行所有 10 個品牌 × 2 種配置的實際掃描。
- 💾 **備份與恢復** — 每個移除會話首先建立備份；一鍵復原重新導入注冊表鍵、任務和檔案。
- 🛡️ **排除** — 未勾選的項加入持久性排除列表, future 掃描 會自動取消勾選。
- 👁️ **見識者** — 可選的每日任務重新應用搜索政策，讓供應商的更新就不能無聲獲勝。
- 📄 **報告導出** — 完整的掃描/移除報告導出為檔案用於審計或支援。

- 🌍 **i18n** — GUI 已本地化為 12 種語言，金鑰完整性由測試保證。
## [0.9.0] - 2026-11-20

- 🔧 固態 EXE 修復：品牌檢測模組解析和合格核心導入，使每個 PyInstaller 建獨立運行。
- 📚 README 擴展，包含完整的建構和發布說明 (`build_all.py`, `verify_build.py`, 版本表)。
- 🏭 品牌 EXE 建構：10 個品牌 LOGO + CI/發行 GitHub 工作流。

## [0.1.0] - 2026-11-20

- 🎉 AntiVancedCore monorepo 的首次發行。