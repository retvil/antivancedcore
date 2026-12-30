# 🧹 AntiVancedCore

[![Release](https://img.shields.io/github/v/release/retvil/antivancedcore?sort=date)](https://github.com/retvil/antivancedcore/releases) [![License MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE) [![CI](https://github.com/retvil/antivancedcore/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6)](README.md)

**Anti\<Brand\>Vanced ailesinin tek güvenilir kaynağı** — tek paylaşılan çekirdek (`antivancedcore/`) ve `brands/` altında her markaya ait ince bir sarmalayıcı. Satıcının (vendor) tarayıcı/arama ele geçirme vektörlerini kaldırır ve varsayılan arama motorunu Windows kurumsal politikalarıyla sert şekilde kilitleyerek sabitler.

[🇬🇧 English](README.md) | [🇷🇺 Русский](README.ru.md) | [🇺🇦 Українська](README.uk.md) | [🇰🇿 Қазақша](README.kk.md) | [🇩🇪 Deutsch](README.de.md) | [🇫🇷 Français](README.fr.md) | [🇪🇸 Español](README.es.md) | [🇯🇵 日本語](README.ja.md) | [🇵🇱 Polski](README.pl.md) | **[🇹🇷 Türkçe](README.tr.md)** | [🇨🇳 中文](README.zh.md) | [🇹🇼 繁體中文](README.zh-TW.md)

## ✨ Ne yapıyor

- 🧪 **Ele geçirme vektörlerini algılar** — satıcı tarafından kurulan tarayıcı varsayılanları, arama yönlendirme kayıt defteri anahtarları, açılış görevleri, servisler ve 10 Asya pazarı satıcısındaki (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group) arama motoru "onay" işaretleri.
- 🧹 **Yedekleyerek kaldırır** — her kaldırma oturumu önce tam bir yedek yazar (kayıt defteri anahtarları, görevler, dosyalar); tek tıklamayla geri yüklenir.
- 🔒 **Varsayılan arama motorunu sert şekilde kilitler** — Windows kurumsal politikası uygular (`HKLM` SearchFilter) böylece satıcının güncelleyicisi arama kutusunu sessizce geri alamaz.
- 👁️ **Opsiyonel watchdog** — günlük planlanmış görev politikayı yeniden uygular; satıcının gece yarısı güncellemesi silahlanma yarışını kazanamaz.
- 📄 **Raporlar ve hariç tutmalar** — tam denetim raporu dışa aktarın; işaretlemediğiniz her şey kalıcı bir hariç tutma olur ve gelecekteki taramalarda otomatik olarak işaretten çıkar.

## 📖 Nasıl kullanılır

Hazır derlenmiş dosyalar: [releases](https://github.com/retvil/antivancedcore/releases).

### GUI (tek marka veya çoklu marka)

```
antivancedcore.exe                     # birleşik EXE: çalışırken 10 markadan herhangi birini seçin
antivancedcore.exe --list-engines      # gömülü marka motorlarını listeleyin
```

Marka bazlı EXE'ler (`baidu-vanced.exe`, …) da mevcut — aşağıdaki [Marka tablosu](#-markalar) bölümüne bakın.

### CLI (etkileşimsiz, Intune)

```
antivancedcore.exe --brand baidu --scan-only
antivancedcore.exe --brand mailru --profile extended
python brands/baidu/main.py --help
```

### Edisyonlar

Tek kod tabanı, her marka için iki giriş noktası:

- **VANCED** (`main.py`) — markanın tarayıcı ve arama ele geçirme vektörleri.
- **EXTENDED** (`main_extended.py`) — VANCED'in yaptığı her şey, artı markanın gömülü ürünleri (posta istemcileri, bulut diskleri, mağazalar, yerel veri dizinleri).

## 🧩 Markalar

| dir | algılama modülü | Arşivlenmiş fork |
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

Her marka dizini, `<brand>_detect.py` motoru, tüm marka sabitlerini içeren bir `BrandConfig` ve `main.py` / `main_extended.py` giriş noktalarını barındırır. Çekirdek **yalnızca** `BrandConfig`'ten okur — algılama motoru bunun dışında tek marka-özel koddur.

## 🛡️ Güvenlik modeli

- 💾 **Silmeden önce yedekle** — kayıt defteri, planlanmış görevler ve dosyalar yedek klasörüne kopyalanır; **Yeniden yükle** hepsini yeniden içe aktarır.
- 🚫 **Telemetri yok** — uygulama asla dışarı arama yapmaz; tek ağ çağrısı opsiyonel GitHub sürüm kontrolüdür.
- 🔐 **Yalnızca politika için yönetici yetkisi** — tarama yönetici olmadan çalışır; kayıt defteri/politika işlemleri yönetici gerektirir.
- 🏠 **Yalnızca yerel** — tüm durum `%APPDATA%\AntiVancedCore\` altında yaşar (yedekler, hariç tutmalar, raporlar).

Tam felsefe: [Hakkında](ABOUT.md) · Yardım ve hata raporları: [Destek](SUPPORT.md)

## 💻 Kaynaktan derle

```bash
pip install -e ".[dev]"
python build_all.py --clean         # tüm 10 marka -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # yalnızca seçili markalar
python build_all.py --extended       # EXTENDED edisyon giriş noktaları
python build_all.py --multi         # birleşik çoklu-marka EXE
python verify_build.py --skip-gui   # dist/ içindeki her EXE için duman testi
python -m pytest tests/ -q          # 20 test: i18n eşitliği + marka bağlantıları
```

## 📡 Sürüm geçmişi · 🤝 Destek

- [Sürüm geçmişi](../CHANGELOG.md) — her sürüm, 12 dilin tamamı.
- [Destek](SUPPORT.md) — hata raporu şablonu, "sistemimi bozdum mu?" kılavuzu.
- [Hakkında](ABOUT.md) — bu ne, neden 10 fork tek depo oldu.

## 📝 Lisans

MIT — bkz. [LICENSE](../LICENSE).
