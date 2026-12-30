# 📋 Sürüm geçmişi

[🇬🇧 English](CHANGELOG.md) | [🇷🇺 Русский](CHANGELOG.ru.md) | [🇺🇦 Українська](CHANGELOG.uk.md) | [🇰🇿 Қазақша](CHANGELOG.kk.md) | [🇩🇪 Deutsch](CHANGELOG.de.md) | [🇫🇷 Français](CHANGELOG.fr.md) | [🇪🇸 Español](CHANGELOG.es.md) | [🇯🇵 日本語](CHANGELOG.ja.md) | [🇵🇱 Polski](CHANGELOG.pl.md) | **[🇹🇷 Türkçe](CHANGELOG.tr.md)** | [🇨🇳 中文](CHANGELOG.zh.md) | [🇹🇼 繁體中文](CHANGELOG.zh-TW.md)

## 🚀 [1.4.0] - 2026-12-30

### ✨ Eklenen & İyileştirilen

- 🌍 **12 dilli GUI** — dil seçicisine Japonca (`日本語`) ve Geleneksel Çince (`繁體中文`) eklendi; otomatik algılama, zh-Hant-TW sistem dil bölgesini (LANGID 10404) artık Basit Çince'ye indirgemek yerine yeni `zh-TW` diline eşler.
- 📋 **Yerelleştirilmiş belgeler** — README, Sürüm geçmişi, Hakkında ve Destek artık 12 dilin tamamında mevcut; bir eşitlik testi hiçbir dilin geride kalmadığını zorlar.

## 🚀 [1.3.0] - 2026-11-24

### ✨ Eklenen & İyileştirilen

- 🧩 **Çoklu marka seçimi** — birkaç satıcıyı aynı anda seçin ve **"Seçilenleri tara"**'ya basın; seçilen her marka için tek tarama geçişi.
- 🎨 **Kartlı yerleşim yenilemesi** — 2×2 hızlı işlem ızgarası, marka seçici kahraman alanı, canlı "bulundu" sayacı; tüm GUI artık üst üste binalar yerine kartlar olarak okunuyor.

## 🚀 [1.2.0] - 2026-11-23

### ✨ Eklenen & İyileştirilen

- 📦 **Birleşik çoklu-marka EXE** — `antivancedcore.exe`, 10 markanın tümünü çalışırken marka seçicisi olan tek bir binary'ye paketler (`--list-engines` ile denetleyin); marka başına ayrı indirme yok.
- 🏭 **Toplu derleme** — `build_all.py` tek çalıştırmada her markayı (VANCED + EXTENDED) derler, ayrıca `verify_build.py` her EXE'yi duman-test eder.

## 🚀 [1.1.0] - 2026-11-22

### 🔧 Düzeltmeler

- 10-marka çekirdek yeniden yapılandırması tamamlandı: marka sarmalayıcıları ve paylaşılan çekirdek arasında 10 latent çalışma zamanı hatası bulundu ve düzeltildi.
- Tutarlılık denetleyicileri (`tools/check_core_detect_calls.py`, `check_detect_constants.py`, `check_finding_coverage.py`) kalıcı bir konuma taşınıp CI'a bağlanır.

## 🚀 [1.0.0] - 2026-11-20

### ✨ Eklenen & İyileştirilen

- 🏗️ **Monorepo temeli** — tek paylaşılan çekirdek (`antivancedcore/`) ve `brands/` altında markaya özgü ince sarmalayıcılar; önceki 10 ayrı GitHub fork'ünün yerini tek güvenilir kaynak olarak alır.
- 🏷️ **Tüm 10 marka göreve başlar** — Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group; her biri `BrandConfig`-sürümlü bir motorla.
- 🧪 **Marka bağlantı testleri** — `test_brand.py` her markanın yapılandırmasını ve algılama modülünü doğrular; `test_core_wiring.py` 10 markanın tamamı × 2 profil için gerçek taramayı çalıştırır.
- 💾 **Yedekleme & geri yükleme** — her kaldırma oturumu önce yedek alır; tek tıkla geri yükleme kayıt defteri anahtarlarını, görevleri ve dosyaları yeniden içe aktarır.
- 🛡️ **Hariç tutmalar** — işaretlemedikleriniz kalıcı bir hariç tutma listesine katılır, gelecek taramalarda otomatik olarak işaretten çıkar.
- 👁️ **Watchdog** — satıcının güncelleyicisinin kazanamaması için arama motoru politikasını her gün yeniden uygulayan opsiyonel günlük görev.
- 📄 **Rapor dışa aktarma** — tam tarama/kaldırma kaydı, denetim veya destek için dosyaya dışa aktarılır.

- 🌍 **i18n** — GUI 12 dilde yerelleştirildi, anahtar bütünlüğü testlerle doğrulanır.
## [0.9.0] - 2026-11-20

- 🔧 Donurulmuş-EXE düzeltmeleri: her PyInstaller derlemesinin bağımsız çalışması için marka algılama modülü çözümleme ve nitel çekirdek importları.
- 📚 README, tam derleme & yayın yönergeleriyle genişletildi (`build_all.py`, `verify_build.py`, edisyon tablosu).
- 🏭 Marka EXE derlemeleri: 10 marka logosu + CI/release GitHub workflow'ları.

## [0.1.0] - 2026-11-20

- 🎉 AntiVancedCore monorepo'sunun ilk sürümü.
