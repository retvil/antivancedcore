# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**单一真理来源，用于 Anti\<Brand\>Vanced 系列** — 一个共享的核心 (`antivancedcore/`) 加上每个品牌薄薄的包装器在 `brands/`。移除供应商的浏览器/搜索劫持向量并通过 Windows 企业策略硬锁定默认搜索引擎。

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | [🇹🇷 Türkçe](README.tr.md) | **[🇨🇳 中文](README.zh.md)** | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ 它做了什么

- 🧪 **检测劫持向量** — 供应商安装的浏览器默认设置、搜索重定向注册表键、启动任务、服务，以及 10 家亚洲市场供应商（Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group）中的搜索引擎“同意”标记
- 🧹 **带有备份的移除** — 每次移除会话首先写入完整备份（注册表键、任务、文件）；一键恢复
- 🔒 **硬锁定默认搜索引擎** — 应用 Windows 企业策略 (`HKLM` SearchFilter)，这样供应商的更新就不能静默地重新占用搜索框
- 👁️ **可选守卫** — 每日计划任务重新应用策略；供应商的夜间更新无法在军备竞赛中获胜
- 📄 **报告与排除** — 导出完整审计报告；任何未勾选的内容将变成持久排除项，未来扫描时自动取消勾选

## 🚀 如何使用

预编译二进制文件: [releases](https://github.com/retvil/antivancedcore/releases)。

### GUI (单品牌或多品牌)

```
antivancedcore.exe                     # 统一 EXE: 运行时挑选任意品牌
antivancedcore.exe --list-engines      # 列出捆绑的品牌引擎
```

每个品牌的 EXE（`baidu-vanced.exe` 等）同样存在 — 见下方的品牌表格。

### CLI (非交互式，Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### 版本

单代码库，每个品牌两个入口：

- **VANCED** (`main.py`) — 品牌的浏览器和搜索劫持向量。
- **EXTENDED** (`main_extended.py`) — VANCED 做的一切，再加上品牌的捆绑产品（邮件客户端、云盘、商店、本地数据目录）。

## 🧩 品牌

| dir | 检测模块 | 归档分支 |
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

每个品牌目录持有其 `<brand>_detect.py` 引擎、包含所有品牌常量的 `BrandConfig`，以及 `main.py` / `main_extended.py` 入口点。核心 **仅** 从 `BrandConfig` 读取 — 检测引擎是除它之外的唯一品牌特定代码。

## 🛡️ 安全模型

- 💾 **删除前备份** — 注册表、计划任务和文件被快照到备份文件夹；**恢复** 重新导入一切
- 🚫 **无遥测** — 应用从不联网；唯一的网络调用是可选的 GitHub 发行版检查
- 🔐 **仅策略需要管理员权限** — 扫描无需管理员；注册表/策略操作需要管理员
- 🏠 **全部本地** — 所有状态都驻留在 `%APPDATA%\AntiVancedCore\`（备份、排除、报告）

完整哲学：[关于](ABOUT.md) · 帮助 & 错误报告：[支持](SUPPORT.md)

## ❓ 常见问题

**问：运行它需要管理员权限吗？**
答：不需要。扫描和导出报告以普通用户身份运行。只有企业策略写入和注册表清理需要管理员。以管理员身份运行 EXE 以获得完整功能集。

**问：供应商的下一次更新会让劫持回来吗？**
答：没有守卫的话，会 — 供应商更新可以重新注册其向量。启用**守卫**（维护部分）以每日重新应用搜索策略；这就是它的用途。

**问：如果出错，我的系统受保护吗？**
答：是的 — 每次移除会话都会先做备份。**恢复备份** 重新导入上一个会话的注册表键、计划任务和文件。手动恢复路径见[支持](SUPPORT.md)。

**问：它会电话回家（phone home）吗？**
答：不会。没有遥测，没有自动更新。唯一的网络请求是可选的“有新版本可用”检查，可以忽略或禁用。

**问：我可以添加第 11 个品牌吗？**
答：可以。添加一个带有 `BrandConfig` 和 `<name>_detect.py` 引擎的 `brands/<name>/`，在 `load_all_brands()`、`pyproject.toml` 和构建脚本中注册它 — 核心保持不变。

## 📥 安装

**预编译 EXE（推荐）：** 从 [releases](https://github.com/retvil/antivancedcore/releases) 下载 — `antivancedcore.exe`（所有 10 个品牌）或按品牌的 `baidu-vanced.exe` 等

**从源码（开发者 / Intune）：**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 源码构建

```bash
python build_all.py --clean         # 所有 10 个品牌 -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # 仅选定的品牌
python build_all.py --extended      # EXTENDED 版本入口
python build_all.py --multi         # 统一多品牌 EXE
python verify_build.py --skip-gui   # 在 dist/ 中的每个 EXE 进行烟雾测试
python -m pytest tests/ -q          # 22 个测试：i18n 文档一致性 + 品牌接线
```

## 🤝 贡献

- 通过 [GitHub Issues](https://github.com/retvil/antivancedcore/issues) 报告 bug / 功能请求
- 为 `docs/README.<lang>.md`、`docs/CHANGELOG.<lang>.md`、`docs/ABOUT.<lang>.md`、`docs/SUPPORT.<lang>.md` 和 `antivancedcore/translations.py` 贡献翻译
- 建议新品牌（一个 `BrandConfig` + 检测引擎）或新的扫描向量

## 👤 作者与支持

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**支持与 bug 报告：** [支持指南](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 更新日志

[更新日志](../CHANGELOG.md) — 每个版本，全部 12 种语言。

## 📄 许可

MIT — 参见 [LICENSE](../LICENSE)。
