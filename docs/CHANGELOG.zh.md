# 📋 Changelog

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | [🇫🇷 Français](CHANGELOG.fr.md) | [🇪🇸 Español](CHANGELOG.es.md) | [🇯🇵 日本語](CHANGELOG.ja.md) | [🇵🇱 Polski](CHANGELOG.pl.md) | [🇹🇷 Türkçe](CHANGELOG.tr.md) | **[🇨🇳 中文](CHANGELOG.zh.md)** | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ 添加与改进

- 🌍 **12 种语言 GUI** — 添加日语 (`日本語`) 和繁体中文 (`繁體中文`) 到语言选择器; 自动检测将系统区域设置 zh-Hant-TW (LANGID 10404) 映射到新的 `zh-TW` 语言，而不是将其合并为简体中文。
- 📋 **本地化文档** — README、Changelog、About 和 Support 现在可以全部 12 种语言获取; 完整性测试强制执行没有任何语言落后于其他语言。

## 🚀 [1.3.0] - 2026-11-24

### ✨ 添加与改进

- 🧩 **多品牌选择** — 一次性挑选几个供应商并按 **"Scan selected" (扫描所选)**；一次扫描通过所选的每个品牌。
- 🎨 **卡片式布局刷新** — 2×2 快速操作网格、品牌选择器、实时 "found" 计数；整个 GUI 现在以卡片形式而不是堆叠的表单呈现。

## 🚀 [1.2.0] - 2026-11-23

### ✨ 添加与改进

- 📦 **统一多品牌 EXE** — `antivancedcore.exe` 将所有 10 个品牌捆绑到单个二进制文件，并在运行时通过品牌选择器 (`--list-engines` 查看引擎) 进行选择；无需每个品牌单独下载。
- 🏭 **批量构建** — `build_all.py` 单次运行构建每个品牌 (VANCED + EXTENDED)，此外 `verify_build.py` 进行每个 EXE 的烟雾测试。

## 🚀 [1.1.0] - 2026-11-22

### 🔧 修复

- 完成 10 个品牌核心重构: 在品牌包装器和共享核心中找到并修复 10 个运行时 Bug。
- 一致性检查器 (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) 迁移到稳定位置并接入 CI。

## 🚀 [1.0.0] - 2026-11-20

### ✨ 添加与改进

- 🏗️ **Monorepo 基础** — 一个共享核心 (`antivancedcore/`) 加上每个品牌薄薄的包装器 under `brands/`; 取代以前的 10 个独立 GitHub 分叉作为单一真理来源。
- 🏷️ **全部 10 个品牌上线** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, 每个都有 `BrandConfig` 驱动的引擎。
- 🧪 **品牌线路测试** — `test_brand.py` 验证每个品牌的配置和检测模块; `test_core_wiring.py` 运行所有 10 个品牌 × 2 种配置的实际扫描。
- 💾 **备份与恢复** — 每个移除会话首先创建备份; 一键恢复重新导入注册表键、任务和文件。
- 🛡️ **排除** — 未勾选的项加入持久排除列表, future scans 会自动取消勾选。
- 👁️ **守望者** — 可选每日任务重新应用搜索策略, 这样供应商的更新就不能无声获胜。
- 📄 **报告导出** — 完整的扫描/移除报告导出为文件用于审计或支持。

- 🌍 **i18n** — GUI 已本地化为 12 种语言，键的完整性由测试保证。
## [0.9.0] - 2026-11-20

- 🔧 固态 EXE 修复: 品牌检测模块解析和合格核心导入, 使每个 PyInstaller 构建独立运行。
- 📚 README 扩展, 包含完整的构建和发行说明 (`build_all.py`, `verify_build.py`, 版本表)。
- 🏭 品牌 EXE 构建: 10 个品牌 LOGO + CI/发行 GitHub 工作流。

## [0.1.0] - 2026-11-20

- 🎉 AntiVancedCore  monorepo 的首次发行。