# ℹ️ AntiVancedCore hakkında

[🇬🇧 English](docs/ABOUT.md) | [🇷🇺 Русский](ABOUT.ru.md) | [🇺🇦 Українська](ABOUT.uk.md) | [🇰🇿 Қазақша](ABOUT.kk.md) | [🇩🇪 Deutsch](ABOUT.de.md) | [🇫🇷 Français](ABOUT.fr.md) | [🇪🇸 Español](ABOUT.es.md) | [🇯🇵 日本語](ABOUT.ja.md) | [🇵🇱 Polski](ABOUT.pl.md) | **[🇹🇷 Türkçe](ABOUT.tr.md)** | [🇨🇳 中文](ABOUT.zh.md) | [🇹🇼 繁體中文](ABOUT.zh-TW.md)

## Bu bağlamda "Vanced" ne anlama geliyor

Buradaki "Vanced", satıcının (vendor) varsayılanlarını sizin seçiminize *döndürmek* demektir. On Asya pazarı yazılım satıcısı (Baidu, Sogou, 2345, UCWeb, Naver, Kakao, QQ, WeChat, Tencent Video, Mail.ru/VK Group), tarayıcılarını, arama araç çubuklarını ve "arama yönlendirme" bileşenlerini kurar veya yükseltir; bunlar:

- **varsayılan arama motorunuzu** kendi motorlarına yazar,
- **tarayıcı varsayılanı ve Başlat menüsü ele geçirme vektörlerini** kaydeder,
- yeniden başlatmalarda ele geçirmeyi tekrar uygulamak üzere **planlanmış görevler ve servisler** kurar,
- ele geçirmeyi güncellemeler boyunca canlı tutan **onay işaretleri ve yerel veri dizinleri** bırakır.

AntiVancedCore tüm bunları bulur, temiz biçimde kaldırır ve varsayılan arama motorunu Windows kurumsal politikasıyla **sert şekilde kilitler**; böylece satıcının bir sonraki güncellemesi bunu sessizce geri alamaz.

## Neden 10 marka tek depoda

Başlangıçta bu proje **ayrı 10 GitHub fork'ünden** (marka başına biri) oluşuyordu; her biri aynı çekirdeğin marka sabitleri değiştirilmiş kopyasıydı. Bu, tek kod tabanı için 10× bakım ve 10× hata yüzeyi demekti. Kasım 2026'da tüm fork'ler arşivlendi ve geliştirme buraya, tek bir monorepo'ya taşındı:

- `antivancedcore/` — marka-agnostik çekirdek: motorlar, politikalar, yedekleme, hariç tutmalar, geri yükleme, güncelleyici, watchdog, ürün algılama, profiller, raporlama, CLI, GUI ve 12 dilde çeviri — tamamı `BrandConfig` tarafından sürülür.
- `brands/<name>/` — marka başına tek ince sarmalayıcı: onun algılama motoru + `BrandConfig` sabitleri + iki giriş noktası (VANCED / EXTENDED).
- `tools/` — çekirdek↔algılama sözleşmesinin her markada her değişiklikte korunduğunu kanıtlayan tutarlılık denetleyicileri.

Tek kod tabanı, iki edisyon (VANCED / EXTENDED), on marka, on iki dil — ve cebinizde taşıyabileceğiniz tek birleşik çoklu-marka EXE.

## Tasarım ilkeleri

| Ilke | Uygulamada ne anlama geliyor |
|---|---|
| **Yalnızca yerel** | Telemetri yok, otomatik güncelleme indirmesi yok, makinenizden çıkan veri yok. Tek ağ çağrısı, sizin tetiklediğiniz opsiyonel GitHub sürüm kontrolüdür. |
| **Silmeden önce yedekle** | Her kaldırma oturumu, dokunacağı kayıt defteri anahtarlarını, planlanmış görevleri ve dosyaları önce anımsatır (snapshot). Tek tıklamayla hepsi geri yüklenir. |
| **Yalnızca politika için yönetici yetkisi** | Tarama ve rapor normal kullanıcı olarak çalışır. Yalnızca kurumsal politika yazımı ve kayıt defteri temizliği yönetici gerektirir. |
| **Hariç tutma, zorlama değil** | Seçim diyaloğunda işaretini çıkardığınız her şey kalıcı bir hariç tutma olur — gelecek taramalar bunu otomatik saygı gösterir, ısrar etmez. |
| **Watchdog, opsiyonel** | Arama politikanızı yeniden uygulayan günlük planlanmış görev opt-in'dir. Kapatırsanız gizli görev bırakılmaz. |
| **Kişisel veriler için onay öncelikli** | Kullanıcı verisi taşıyan öğeler (bulut disk dosyaları, IME geçmişi, çerezler, AV hariç tutmaları) her silmeden önce açık bir "kalıcı silinsin mi?" onayı ister. |

## Arka planda nasıl çalışır

1. **Algılama** — markanın `<brand>_detect.py` motoru bilinen vektörlerini (kayıt defteri anahtarları, `HKLM/HKCU` açılış ve Run girdileri, planlanmış görevler, servisler, Appx paketleri, DNS geçersiz kılmaları, onay önekleri) dolaşır ve bir bulgu listesi üretir.
2. **Yedekleme** — `backup.py`, seçilen bulguların başvurduğu her şeyi `%APPDATA%\AntiVancedCore\backup\<session>\` içine anımsatır.
3. **Kaldırma** — bulgular silinir; kullanıcının işaretini çıkardıkları yerine hariç tutma listesine katılır.
4. **Politika** — `policies.py`, seçilen motor için `HKLM` kurumsal arama filtresi politikasını yazar; opsiyonel watchdog bunu her gün yeniden uygular.
5. **Rapor** — neyin bulunduğunun, neyin kaldırıldığıının ve neyin atlandığının tam, dışa aktarılabilir kaydı — denetim iziniz.

## Verileriniz nerede yaşar

Tüm yerel durum (yedekler, hariç tutmalar, raporlar, geri yükleme için son yedek oturumu) şunun altında yaşar:

```
%APPDATA%\AntiVancedCore\
```

Kayıt defteri yok, ağ yok, bulut yok. O klasörü silin, uygulama fabrika durumuna döner.
