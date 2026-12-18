# UML Sınıf Diyagramı — Veteriner Klinik ve Aşı Takip Sistemi

> Teslim için bu diyagramı https://mermaid.live adresine yapıştırıp **PNG** veya **PDF** olarak indirerek `sinif_diyagrami.pdf` (veya `sinif_diyagrami.png`) adıyla zip kök dizinine ekleyin.

```mermaid
classDiagram
    direction TB

    class Kisi {
        #_ad : str
        #_soyad : str
        #_telefon : str
        #_eposta : str
        +__init__(ad, soyad, telefon, eposta)
        +ad() str
        +soyad() str
        +telefon() str
        +tam_ad() str
        +__str__() str
    }

    class HastaSahibi {
        +sahip_id : int
        #_adres : str
        +__init__(ad, soyad, telefon, adres, eposta, sahip_id)
        +adres() str
        +to_dict() dict
    }

    class Veteriner {
        +veteriner_id : int
        #_uzmanlik : str
        #_diploma_no : str
        +__init__(ad, soyad, telefon, uzmanlik, diploma_no, eposta, veteriner_id)
        +uzmanlik() str
        +diploma_no() str
        +to_dict() dict
    }

    class EvcilHayvan {
        +hayvan_id : int
        +sahip_id : int
        #_ad : str
        #_tur : str
        #_irk : str
        #_dogum_tarihi : str
        #_cinsiyet : str
        #_kilo : float
        +__init__(sahip_id, ad, tur, irk, dogum_tarihi, cinsiyet, kilo, hayvan_id)
        +kilo() float
        +cinsiyet() str
        +yas_hesapla() int
        +__str__() str
    }

    class AsiKaydi {
        +asi_id : int
        +hayvan_id : int
        #_asi_adi : str
        #_uygulama_tarihi : str
        #_sonraki_tarih : str
        #_durum : str
        +notlar : str
        +__init__(hayvan_id, asi_adi, uygulama_tarihi, sonraki_tarih, durum, notlar, asi_id)
        +durum() str
        +gecikti_mi() bool
        +__str__() str
    }

    class MuayeneRandevusu {
        +randevu_id : int
        +hayvan_id : int
        +veteriner_id : int
        #_tarih_saat : str
        #_sikayet : str
        +tani : str
        +tedavi : str
        #_ucret : float
        #_durum : str
        +__init__(hayvan_id, veteriner_id, tarih_saat, sikayet, tani, tedavi, ucret, durum, randevu_id)
        +ucret() float
        +durum() str
        +tamamla(tani, tedavi, ucret) None
        +__str__() str
    }

    class VeriTabani {
        +db_yolu : str
        +__init__(db_yolu)
        -_baglanti_al() Connection
        -_tablolari_olustur() None
        +sahip_ekle(sahip) int
        +sahipleri_listele(arama) list
        +sahip_guncelle(sahip) None
        +sahip_sil(sahip_id) None
        +veteriner_ekle(veteriner) int
        +veterinerleri_listele(arama) list
        +veteriner_guncelle(veteriner) None
        +veteriner_sil(veteriner_id) None
        +hayvan_ekle(hayvan) int
        +hayvanlari_listele(arama) list
        +hayvan_guncelle(hayvan) None
        +hayvan_sil(hayvan_id) None
        +asi_ekle(asi) int
        +asilari_listele(durum_filtresi) list
        +asi_guncelle(asi) None
        +asi_sil(asi_id) None
        +randevu_ekle(randevu) int
        +randevulari_listele(durum_filtresi) list
        +randevu_guncelle(randevu) None
        +randevu_sil(randevu_id) None
        +ozet_istatistikler() dict
    }

    Kisi <|-- HastaSahibi : kalıtım
    Kisi <|-- Veteriner : kalıtım
    HastaSahibi "1" --> "0..*" EvcilHayvan : sahip olur
    EvcilHayvan "1" --> "0..*" AsiKaydi : aşı geçmişi
    EvcilHayvan "1" --> "0..*" MuayeneRandevusu : muayene olur
    Veteriner "1" --> "0..*" MuayeneRandevusu : muayene eder
    VeriTabani ..> HastaSahibi : yönetir
    VeriTabani ..> Veteriner : yönetir
    VeriTabani ..> EvcilHayvan : yönetir
    VeriTabani ..> AsiKaydi : yönetir
    VeriTabani ..> MuayeneRandevusu : yönetir
```
