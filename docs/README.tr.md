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

## 🚀 Nasıl kullanılır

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

## ❓ SSS

**S: Yürütmek için yönetici yetkisine ihtiyacım var mı?**
Y: Hayır. Tarama ve rapor dışa aktarma normal bir kullanıcı olarak çalışır. Yalnızca kurumsal politika yazma ve kayıt defteri temizleme yönetici gerektirir. Tam özellik seti için EXE'yi yönetici olarak çalıştırın.

**S: Satıcının bir sonraki güncellemesi ele geçirmeyi geri getirecek mi?**
Y: Watchdog olmadan, evet — satıcı güncellemesi vektörlerini yeniden kaydedebilir. Arama politikanızı günlük olarak yeniden uygulamak için **Watchdog**'u (Bakım bölümü) etkinleştirin; bunun için vardır.

**S: Bir şey ters giderse sistemim korunuyor mu?**
Y: Evet — her kaldırma oturumu önce bir yedek alır. **Yedeği geri yükle** son oturumdaki kayıt defteri anahtarlarını, planlanmış görevleri ve dosyaları yeniden içe aktarır. Manuel geri yükleme yolu için [Destek](SUPPORT.md) bakın.

**S: Dışarı arama yapıyor mu (phone home)?**
Y: Hayır. Telemetri yok ve otomatik güncelleme yok. Tek ağ isteği, görmezden gelebileceğiniz veya devre dışı bırakabileceğiniz opsiyonel "yeni sürüm mevcut" kontrolüdür.

**S: 11. markayı ekleyebilir miyim?**
Y: Evet. Bir `BrandConfig` ve `<name>_detect.py` motoru olan `brands/<name>/` ekleyin, onu `load_all_brands()`, `pyproject.toml` ve derleme betiklerinde kaydedin — çekirdek değişmez.

## 📥 Kurulum

**Hazır EXE (önerilen):** [releases](https://github.com/retvil/antivancedcore/releases) adresinden indirin — `antivancedcore.exe` (tüm 10 marka) veya marka bazlı `baidu-vanced.exe`, …

**Kaynaktan (geliştiriciler / Intune):**

```bash
git clone https://github.com/retvil/antivancedcore
cd antivancedcore
pip install -e ".[dev]"
python build_all.py --multi      # -> dist/antivancedcore.exe
```

## 💻 Kaynaktan derle

```bash
python build_all.py --clean         # tüm 10 marka -> dist/<brand>-vanced.exe
python build_all.py baidu qq        # yalnızca seçili markalar
python build_all.py --extended      # EXTENDED edisyon giriş noktaları
python build_all.py --multi         # birleşik çoklu-marka EXE
python verify_build.py --skip-gui   # dist/ içindeki her EXE için duman testi
python -m pytest tests/ -q          # 22 test: i18n döküman eşitliği + marka bağlantıları
```

## 🤝 Katkıda bulunma

- Hataları / özellik isteklerini [GitHub Issues](https://github.com/retvil/antivancedcore/issues) üzerinden bildirin
- `docs/README.<lang>.md`, `docs/CHANGELOG.<lang>.md`, `docs/ABOUT.<lang>.md`, `docs/SUPPORT.<lang>.md` ve `antivancedcore/translations.py` dosyalarına çeviri katkıda bulunun
- Yeni markalar (bir `BrandConfig` + algılama motoru) veya yeni tarama vektörleri önerin

## 👤 Yazar ve destek

**Alex "Nod33Eset" Myasoedov** — [GitHub](https://github.com/retvil) — [sdinc.dev](https://sdinc.dev)

**Destek ve hata raporları:** [Destek kılavuzu](SUPPORT.md) · [GitHub Issues](https://github.com/retvil/antivancedcore/issues)

**Crypto:**

- ₿ BTC: `bc1qunld3rsp37qf5gg69aune50y0qqkd0eugg7j97`
- 💎 TON: `UQDmvr4SKOxSION3Yky6aOgzAnCDXySPuAbG4EKJa5JUT7tC`
- 💵 USDT (TRC20): `TBPJSSLu1mUcX54g9UyxUohYGf2fuRvbwd`
- 💵 USDT (ERC20): `0x25CAED3776Ef5b18E03392bC5b254Bbd78E8180C`
- 💵 USDT (SOL): `3qgN5z291CEcj2FUi2Zza5DioxKgNw72kC7P52pCcTrG`

## 📊 Sürüm geçmişi

[Sürüm geçmişi](../CHANGELOG.md) — her sürüm, 12 dilin tamamı.

## 📝 Lisans

MIT — bkz. [LICENSE](../LICENSE).
