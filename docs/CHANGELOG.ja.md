# 📋 Changelog

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | [🇫🇷 Français](CHANGELOG.fr.md) | [🇪🇸 Español](CHANGELOG.es.md) | **[🇯🇵 日本語](CHANGELOG.ja.md)** | [🇵🇱 Polski](CHANGELOG.pl.md) | [🇹🇷 Türkçe](CHANGELOG.tr.md) | [🇨🇳 中文](CHANGELOG.zh.md) | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ 追加と改善

- 🌍 **12言語 GUI** — 日本語 (`日本語`) と繁体中文 (`繁體中文`) を言語ピッカーに追加; ロケール自動検出がシステムロケール zh-Hant-TW (LANGID 10404) を新しい `zh-TW` 言語にマッピングし、Simplified Chinese にまとめ込むのではなく別に扱います。
- 📋 **ローカライズされたドキュメント** — README、Changelog、About、Support がすべて 12 の言語で利用可能; 同一性テストではどの言語も遅れを取らないように enforce しています。

## 🚀 [1.3.0] - 2026-11-24

### ✨ 追加と改善

- 🧩 **マルチブランド選択** — 複数のベンダーを一度に選択し、"Scan selected" を押す; 1 回のスキャン選択した各ブランドをパスします。
- 🎨 **カードレイアウト refresher** — 2×2 クイックアクション グリッド、ヒーロー ブランド ピッカー、ライブ "found" カウンター; 全体の GUI はスタックされたフォームの代わりにカードとして読み取られます。

## 🚀 [1.2.0] - 2026-11-23

### ✨ 追加と改善

- 📦 **統合マルチブランド EXE** — `antivancedcore.exe` はすべて 10 のブランドを単一のバイナリにバンドルし、実行時にブランドピッカー (`--list-engines` で確認) を使用して選択; ブランドごとの別途ダウンロードは不要です。
- 🏭 **バッチビルド** — `build_all.py` で 1 回の実行ですべてのブランド (VANCED + EXTENDED) をビルド、さらに `verify_build.py` で各 EXE のスモークテストを実行。

## 🚀 [1.1.0] - 2026-11-22

### 🔧 修復

- 10 ブランド核心リファクタリングを完了: ブランドラッパーと共有核心で 10 のランタイムバグを見つけて修正。
- 一貫性チェッカー (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) を安定した場所に移動し、CI に接続。

## 🚀 [1.0.0] - 2026-11-20

### ✨ 追加と改善

- 🏗️ **Monorepo ファンデーション** — 1 つの共有核心 (`antivancedcore/`) と各ブランド用の薄いラッパー `brands/`; 以前の 10 の別々の GitHub フォークの単一真実ソースとして置き換えました。
- 🏷️ **すべて 10 のブランド onboarded** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group, 各々に `BrandConfig` 驱动のエンジン。
- 🧪 **ブランド配線テスト** — `test_brand.py` 验证各ブランドの配置と検出モジュール; `test_core_wiring.py` 実行実際のスキャン所有 10 ブランド × 2 種の配置。
- 💾 **バックアップと復旧** — 各削除セッション最初にバックアップ; 1 クリックで復旧重新导入注册表键、任务和文件。
- 🛡️ **除外** — 未チェックの項に加入持続性除外リスト、future スキャン で自動的に解除されます。
- 👁️ **見守り** — 可選の毎日のタスク再適用搜索ポリシー、这样供应商の更新就不能无声获胜。
- 📄 **レポート導出** — 完全なスキャン/削除レポート導出为文件用于审计またはサポート。

- 🌍 **i18n** — GUI は 12言語に対応、キーの完全性をテストで検証。
## [0.9.0] - 2026-11-20

- 🔧 固态 EXE 修復: ブランド検出モジュール解析と合格核心导入, 使える各 PyInstaller 建独立运行。
- 📚 README 扩張, 包含完整的构建と发行说明 (`build_all.py`, `verify_build.py`, 版本表)。
- 🏭 ブランド EXE ビルド: 10 のブランド LOGO + CI/発行 GitHub ワークフロー。

## [0.1.0] - 2026-11-20

- 🎉 AntiVancedCore monorepo の最初のリリース。