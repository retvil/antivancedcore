# 🤝 Destek ve geri bildirim

[🇬🇧 English](docs/SUPPORT.md) | [🇷🇺 Русский](SUPPORT.ru.md) | [🇺🇦 Українська](SUPPORT.uk.md) | [🇰🇿 Қазақша](SUPPORT.kk.md) | [🇩🇪 Deutsch](SUPPORT.de.md) | [🇫🇷 Français](SUPPORT.fr.md) | [🇪🇸 Español](SUPPORT.es.md) | [🇵🇱 Polski](SUPPORT.pl.md) | **[🇹🇷 Türkçe](SUPPORT.tr.md)** | [🇨🇳 中文](SUPPORT.zh.md) | [🇯🇵 日本語](SUPPORT.ja.md) | [🇹🇼 繁體中文](SUPPORT.zh-TW.md)

## 📮 Nasıl yardım alınır

Ücretli bir destek kanalı yoktur. Bakım sahibi (maintainer), bu depodaki issue raporlarına yanıt verir:

- **Bir issue açın** — [github.com/retvil/antivancedcore](https://github.com/retvil/antivancedcore/issues) üzerinde, aşağıdaki şablonu kullanın.
- **GUI raporunu ekleyin** — "Raporu dışa aktar" düğmesi tarama/kaldırmanın tam kaydını üretir. Her hata raporuna ekleyin.
- **Logu ekleyin** — aşağıdaki "Log nerede?" bölümüne bakın.

İthal edilmemiş bir issue'ya işlenmez: dışa aktarılan rapor veya log çıkarımı en az biri olmadan; her ikisi de şablonda var.

## 📝 Hata raporu şablonu (issueunuza yapıştırın)

```
--- APP ---
antivancedcore sürümü:      (menü Hakkında / release)
Windows sürümü:             (Ayarlar > Sistem > Hakkında)
çalışma sırasında yönetici yetkisi: evet / hayır

--- NE OLDU ---
Yeniden üretme adımları:
1. 
2. 

Beklediğiniz şey:
Gerçekte olan şey:

--- KANITLAR ---
Dışa aktarılan rapor eklendi: evet / hayır   (Raporu dışa aktar düğmesi)
Log çıkarımı eklendi:          evet / hayır
Hata metni (kelimesi kelimesine): "..."
```

## 🛟 "Sistemimi bozdum mu?" — geri yükleme kılavuzu

Uygulama, kaldırdığı her şey için **tamamen geri alınabilir** olacak biçimde tasarlanmıştır.

1. **Uygulamayı açın** — herhangi bir edisyon, herhangi bir marka.
2. **Yedeği geri yükle**'yi (Bakım bölümünde) tıklayın.
3. Onaylayın — uygulama son yedek oturumunu yeniden içe aktarır: kayıt defteri anahtarları, planlanmış görevler ve dosyalar aynen oldukları gibi geri yüklenir.

GUI kullanılamazsa, yedek klasöründen manuel olarak geri yükleyin:

```
%APPDATA%\AntiVancedCore\backup\<session>\
```

Her oturum bir `.reg` içe aktarma, görev-geri-yükleme betiği ve orijinal dosyaları içerir. Sırayla çalıştırın.

**GERİ ALINAMAYAN:** onay diyaloğunda kalıcı silinmesini açıkça onayladığınız öğeler (bulut disk kullanıcı dosyaları, IME geçmişi, çerezler, antivirüs hariç tutmaları). Bunlar tasarımı gereği gidiyor — onay, hangi kategoride olduğunuzu bilmen için var.

## ❓ SSS

**Uygulama "dışarı arar" mı (phone home)?**
Hayır. Telemetri yok, otomatik güncelleme indirmesi yok. Tek ağ isteği, kapatabileceğiniz opsiyonel "yeni sürüm mevcut" kontrolü; gerisi tamamen yerel.

**Neden bazı işlemler yönetici olmadan başarısız oluyor?**
Tarama, raporlama ve hariç tutma listesi normal kullanıcı olarak çalışır. Kayıt defteri temizliği ve kurumsal arama politikası `HKLM`'a yazar; bunun için yönetici gerekir. Tam işlev seti için EXE'yi yönetici olarak çalıştırın.

**Satıcının bir sonraki güncellemesi ele geçirmeyi geri getirir mi?**
Watchdog yoksa, evet — satıcı güncellemesi vektörlerini yeniden kaydedebilir. Arama politikasını her gün yeniden uygulamak için **Watchdog'u** (Bakım bölümü) etkinleştirin; orası için var.

**Windows 10'da kullanabilir miyim?**
Evet, Windows 10 ve 11 destekleniyor. Kurumsal politika mekanizması ikisinde de aynı.

**Dilim seçicide yok.**
GUI 12 dille geliyor. Kendi diliniz yoksa, tercih ettiğiniz örnek dizgelerle bir issue açın; eklenecek.

**Bu bir virüs kaldırma aracı mı?**
Hayır. *Ele geçirme vektörlerini* (tarayıcı varsayılanları, arama yönlendirmeleri, politika kilitleri) kaldırır. Zararlı yazılım taraması ya da kaldırması yapmaz. Bunu için adanmış bir AV/EDR kullanın.

## 🗂️ Log / rapor nerede?

- **Dışa aktarılan rapor** — "Raporu dışa aktar"a bastığınızda bir kaydetme yolu seçin; oturunun düz metin kaydına dönüşür.
- **Uygulama logu** — `%APPDATA%\AntiVancedCore\log.txt` (rotasyonlu).
- **Yedekler** — `%APPDATA%\AntiVancedCore\backup\`.

## ⚖️ Hukuki not

Bu araç, sizin talebinizle kendi makinenizdeki sistem politikalarını değiştirir. Kurumsal politika yazımı standart Windows yönetimidir. Kendinizin ya da yöneticisi olduğunuz makinelerde kullanın. Arşivlenen marka-özel fork'ler ([README](../README.md) tablosuna bakın) tarih için korunuyor; tüm aktif geliştirme ve destek burada oluyor.
