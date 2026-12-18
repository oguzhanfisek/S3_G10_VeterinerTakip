# Veteriner Klinik ve Aşı Takip Sistemi

**MBP 207 Görsel Programlama — Dönem Sonu Projesi (Section 3, Grup G10)**

Veteriner kliniklerinde hasta sahipleri, veterinerler, evcil hayvanlar, aşı takvimi ve muayene randevularını takip ederek geçmiş kayıtları yöneten masaüstü uygulamasıdır.

- **GitHub Deposu:** https://github.com/oguzhanfisek/S3_G10_VeterinerTakip
- **GUI Modülü:** CustomTkinter (`customtkinter`)
- **Veri Tabanı:** SQLite 3 (`sqlite3`, dosya: `kod/veteriner_klinik.db`)

---

## Grup Üyeleri ve Görev Dağılımı

| Ad Soyad | Öğrenci No | GitHub Kullanıcı Adı | Sorumlu Olduğu OOP Sınıfları ve Görevler |
| :--- | :---: | :---: | :--- |
| **Oğuzhan Fişek** | 20252425214 | `oguzhanfisek` | `Kisi`, `HastaSahibi`, `Veteriner`, `EvcilHayvan` OOP sınıfları; `VeriTabani` (sahipler, veterinerler, hayvanlar CRUD); depo kurulumu |
| **Tuğra Ege Ses** | 20252425234 | `Tuugr4` | `AsiKaydi`, `MuayeneRandevusu` OOP sınıfları; `VeriTabani` (aşılar, randevular CRUD ve özet istatistikler); test ve ekran görüntüleri |

---

## Projenin Amacı ve Özellikleri

- **Hasta Sahipleri ve Veteriner Yönetimi:** Yeni kayıt ekleme, arama/listeleme, güncelleme ve silme (CRUD).
- **Evcil Hayvan Takibi:** Hayvanların hasta sahipleriyle ilişkili (`FOREIGN KEY`) şekilde kaydedilmesi, tür/ırk/kilo/doğum tarihi takibi ve yaş hesabı.
- **Aşı Takvimi:** Uygulama tarihi, sonraki doz tarihi ve durum (`Planlandı`, `Yapıldı`, `Gecikti`) bazlı takip ve filtreleme.
- **Muayene Randevuları ve Geçmiş Kayıtlar:** Hayvan + veteriner eşleştirmeli randevu planlama, şikayet/tanı/tedavi/ücret kayıtları ve durum filtreleme.
- **Genel Bakış (Dashboard):** Klinik özet istatistikleri, yaklaşan aşılar ve planlı randevuların tek ekranda görüntülenmesi.

---

## Proje Klasör Yapısı

```text
S3_G10_VeterinerTakip/
├── README.md
├── veritabani.sql
├── sinif_diyagrami.md
└── kod/
    ├── main.py                  # Uygulama giriş noktası
    ├── requirements.txt         # Harici kütüphaneler (customtkinter)
    ├── veritabani.py            # SQLite erişim sınıfı (VeriTabani)
    ├── models/
    │   ├── __init__.py
    │   ├── kisi.py              # Kisi, HastaSahibi, Veteriner (Kalıtım)
    │   ├── hayvan.py            # EvcilHayvan
    │   ├── asi.py               # AsiKaydi
    │   └── randevu.py           # MuayeneRandevusu
    └── gui/
        ├── __init__.py
        ├── widgets.py           # Ortak tablo (VeriTablosu) ve dialog yardımcıları
        ├── app.py               # Ana pencere, yan menü ve Dashboard
        ├── sahipler_tab.py      # Hasta Sahipleri & Veterinerler ekranı
        ├── hayvanlar_tab.py     # Evcil Hayvanlar ekranı
        ├── asilar_tab.py        # Aşı Takvimi ekranı
        └── randevular_tab.py    # Muayene Randevuları ekranı
```

---

## Kurulum ve Çalıştırma Adımları (PyCharm)

1. Projeyi PyCharm'da açın (veya `Git -> Clone` ile `https://github.com/oguzhanfisek/S3_G10_VeterinerTakip` deposunu klonlayın).
2. Python 3.10+ yorumlayıcısı ile sanal ortam (`venv`) oluşturun.
3. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install -r kod/requirements.txt
   ```
4. PyCharm'da `kod` klasörünü **Mark Directory as -> Sources Root** olarak işaretleyin (veya terminalde `cd kod` yapın) ve `main.py` dosyasını çalıştırın:
   ```bash
   cd kod
   python main.py
   ```
5. Uygulama ilk açıldığında `veteriner_klinik.db` SQLite veri tabanını ve tüm tabloları otomatik olarak oluşturur. İsteğe bağlı olarak `veritabani.sql` dosyasındaki örnek veriler içe aktarılabilir.

---

## Yapay Zekâ Kullanım Beyanı

MBP 207 Dönem Sonu Projesi yönergesindeki yapay zekâ kullanım kurallarına uygun olarak:

- **Arayüz (GUI) tasarımı ve kodu (`kod/gui/`):** Pencere yerleşimi, `CustomTkinter` bileşenleri, tema ve ekran geçişlerinin tasarlanmasında **Google Antigravity (Gemini)** yapay zekâ aracından faydalanılmıştır.
- **Veri tabanı şeması ve SQL (`veritabani.sql`):** Normalize tablo yapısı (`CREATE TABLE`), `PRIMARY KEY` / `FOREIGN KEY` / `CHECK` kısıtları ve örnek `INSERT`/`SELECT` sorgularının tasarımında yapay zekâdan destek alınmıştır.
- **Dokümantasyon (`README.md`, `sinif_diyagrami`):** Belge düzeni ve UML diyagram şablonunun oluşturulmasında yapay zekâdan yararlanılmıştır.
- **Python OOP iş mantığı (`kod/models/*.py` ve `kod/veritabani.py` CRUD metotları):** Sınıflar, kalıtım ilişkileri, `@property` kapsülleme/doğrulama kuralları ve iş mantığı metotları **yapay zekâ kullanılmadan** tamamen grup üyeleri (**Oğuzhan Fişek** ve **Tuğra Ege Ses**) tarafından yazılmıştır.
