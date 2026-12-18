# S3_G10 Görev Dağılımı ve Teslim Rehberi

> Bu dosya yalnızca ikinizin çalışmasını kolaylaştırmak içindir; teslim zip'ine koymanıza gerek yoktur.

## 1. GitHub Kurulumu (İlk Adım — Oğuzhan)
1. Bu klasörü (`S3_G10_VeterinerTakip`) PyCharm'da aç.
2. `Settings -> Version Control -> GitHub` kısmında kendi hesabının (`oguzhanfisek`) bağlı olduğunu kontrol et.
3. `https://github.com/oguzhanfisek/S3_G10_VeterinerTakip` deposunda **Settings -> Collaborators -> Add people** üzerinden `Tuugr4` hesabını ekle (Tuğra e-postasından daveti kabul etsin).
4. İlk commit'i at ve push et (mesaj örneği: `Proje iskeleti, veritabani semasi ve CustomTkinter arayuzu eklendi`).
5. Tuğra kendi bilgisayarında PyCharm'dan `Get from VCS` ile depoyu klonlasın ve `pip install -r kod/requirements.txt` çalıştırsın.

---

## 2. Kimin Hangi OOP Sınıflarını Yazacağı (YZ Yasak Olan Kısım)

Her üye **kendi bilgisayarından, kendi GitHub hesabıyla** ayrı ayrı commit atmalı (tek seferde değil, parça parça anlamlı commit mesajlarıyla).

### Oğuzhan (`oguzhanfisek`)
1. `kod/models/kisi.py`:
   - `Kisi` (ebeveyn sınıf): `__init__`, `@property` ile `ad`, `soyad`, `telefon` doğrulamaları, `tam_ad()`, `__str__()`.
   - `HastaSahibi(Kisi)`: `super().__init__(...)`, `sahip_id`, `@property adres`, `to_dict()`.
   - `Veteriner(Kisi)`: `super().__init__(...)`, `veteriner_id`, `uzmanlik`, `diploma_no`, `to_dict()`.
   - *Commit 1:* `Kisi, HastaSahibi ve Veteriner OOP siniflari yazildi`
2. `kod/models/hayvan.py`:
   - `EvcilHayvan`: `__init__`, `@property` ile `kilo > 0`, `cinsiyet in ('Erkek', 'Disi')`, tarih formatı doğrulaması, `yas_hesapla()`.
   - *Commit 2:* `EvcilHayvan sinifi ve yas hesaplama metodu eklendi`
3. `kod/veritabani.py` (kendi kısmı):
   - `sahip_ekle`, `sahipleri_listele`, `sahip_guncelle`, `sahip_sil`
   - `veteriner_ekle`, `veterinerleri_listele`, `veteriner_guncelle`, `veteriner_sil`
   - `hayvan_ekle`, `hayvanlari_listele`, `hayvan_guncelle`, `hayvan_sil`
   - Tüm sorgularda parametreli `?` kullan, `listele` metotları `[dict(satir) for satir in cursor.fetchall()]` döndürsün.
   - *Commit 3:* `VeriTabani sahip, veteriner ve hayvan CRUD metotlari eklendi`

### Tuğra (`Tuugr4`)
*(Başlamadan önce `Git -> Pull` yap!)*
1. `kod/models/asi.py`:
   - `AsiKaydi`: `__init__`, `@property` ile `asi_adi`, `uygulama_tarihi`, `sonraki_tarih`, `durum` doğrulamaları, `gecikti_mi()`.
   - *Commit 1:* `AsiKaydi sinifi ve gecikme kontrol metodu eklendi`
2. `kod/models/randevu.py`:
   - `MuayeneRandevusu`: `__init__`, `@property` ile `tarih_saat`, `sikayet`, `ucret >= 0`, `durum` doğrulamaları, `tamamla()`.
   - *Commit 2:* `MuayeneRandevusu sinifi ve tamamla metodu eklendi`
3. `kod/veritabani.py` (kendi kısmı):
   - `asi_ekle`, `asilari_listele`, `asi_guncelle`, `asi_sil`
   - `randevu_ekle`, `randevulari_listele`, `randevu_guncelle`, `randevu_sil`
   - `ozet_istatistikler`
   - `veritabani.sql` içindeki `JOIN` ve `COUNT` sorgularını birebir referans alabilirsin!
   - *Commit 3:* `VeriTabani asi, randevu CRUD ve ozet istatistik metotlari eklendi`

---

## 3. Teslim Günü Kontrol Listesi (21 Aralık 2026 Pazar, 12:00 Öncesi)

Zip adı: **`S3_G10_VeterinerTakip.zip`**

Zip içinde olması gereken 7 zorunlu parça:
- [ ] `kod/` (tüm `.py` dosyaları, `main.py`, `requirements.txt` ve içinde örnek kayıtlar olan `veteriner_klinik.db` dosyası — `venv/` ve `__pycache__/` OLMAMALI!)
- [ ] `README.md`
- [ ] `sinif_diyagrami.pdf` (veya `.png` — `sinif_diyagrami.md`'deki Mermaid kodunu https://mermaid.live üzerinden dışa aktar)
- [ ] `ekran_goruntuleri.pdf` (Dashboard, Sahipler, Veterinerler, Hayvanlar, Aşılar, Randevular ekran görüntüleri + her birinin altında 1 cümle açıklama)
- [ ] `veritabani.sql`
- [ ] `sunum.pdf` veya `sunum.pptx`
- [ ] `commit_gecmisi.pdf` (GitHub `Commits` sayfası + `Insights -> Contributors` sayfasının PDF çıktısı, Ek A.8'e göre)

**Önemli:** Zip dosyasını hem **ieüLearn**'e hem de ödev açıklamasındaki **Google Drive** klasörüne yükleyin; yüklemeden önce zip'i başka bir klasöre/bilgisayara açıp `python main.py` ile çalıştığını doğrulayın.
