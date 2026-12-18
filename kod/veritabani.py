"""
Veri tabani erisim sinifi (SQLite 3).
Sorumlu Uyeler: Oguzhan Fisek (Sahipler, Veterinerler, Hayvanlar)
                Tugra Ege Ses (Asilar, Randevular, Dashboard ozet)

NOT: Tum SQL islemleri bu tek sinifta toplanir ve SQL injection'a karsi
parametreli sorgular (?) kullanilir. Tablo semasi ../veritabani.sql
dosyasinda tanimlidir.
"""

from pathlib import Path
import sqlite3

from models.kisi import HastaSahibi, Veteriner
from models.hayvan import EvcilHayvan
from models.asi import AsiKaydi
from models.randevu import MuayeneRandevusu


class VeriTabani:
    """SQLite veri tabani baglantisi ve CRUD islemlerini yoneten sinif."""

    def __init__(self, db_yolu: str | None = None):
        if db_yolu is None:
            db_yolu = str(Path(__file__).resolve().parent / "veteriner_klinik.db")
        self.db_yolu = db_yolu
        self._tablolari_olustur()

    def _baglanti_al(self) -> sqlite3.Connection:
        """Foreign key destegi acik bir SQLite baglantisi dondurur."""
        conn = sqlite3.connect(self.db_yolu)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _tablolari_olustur(self) -> None:
        """Tablolari yoksa olusturur (veritabani.sql ile birebir uyumlu)."""
        with self._baglanti_al() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS hasta_sahipleri (
                    sahip_id    INTEGER PRIMARY KEY AUTOINCREMENT,
                    ad          TEXT    NOT NULL,
                    soyad       TEXT    NOT NULL,
                    telefon     TEXT    NOT NULL UNIQUE,
                    eposta      TEXT,
                    adres       TEXT    NOT NULL
                );

                CREATE TABLE IF NOT EXISTS veterinerler (
                    veteriner_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ad           TEXT    NOT NULL,
                    soyad        TEXT    NOT NULL,
                    telefon      TEXT    NOT NULL UNIQUE,
                    eposta       TEXT,
                    uzmanlik     TEXT    NOT NULL,
                    diploma_no   TEXT    NOT NULL UNIQUE
                );

                CREATE TABLE IF NOT EXISTS evcil_hayvanlar (
                    hayvan_id    INTEGER PRIMARY KEY AUTOINCREMENT,
                    sahip_id     INTEGER NOT NULL,
                    ad           TEXT    NOT NULL,
                    tur          TEXT    NOT NULL,
                    irk          TEXT    NOT NULL,
                    dogum_tarihi TEXT    NOT NULL,
                    cinsiyet     TEXT    NOT NULL CHECK (cinsiyet IN ('Erkek', 'Disi')),
                    kilo         REAL    NOT NULL CHECK (kilo > 0),
                    FOREIGN KEY (sahip_id) REFERENCES hasta_sahipleri(sahip_id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS asi_kayitlari (
                    asi_id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    hayvan_id       INTEGER NOT NULL,
                    asi_adi         TEXT    NOT NULL,
                    uygulama_tarihi TEXT    NOT NULL,
                    sonraki_tarih   TEXT,
                    durum           TEXT    NOT NULL DEFAULT 'Planlandi'
                                    CHECK (durum IN ('Planlandi', 'Yapildi', 'Gecikti')),
                    notlar          TEXT,
                    FOREIGN KEY (hayvan_id) REFERENCES evcil_hayvanlar(hayvan_id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS muayene_randevulari (
                    randevu_id   INTEGER PRIMARY KEY AUTOINCREMENT,
                    hayvan_id    INTEGER NOT NULL,
                    veteriner_id INTEGER NOT NULL,
                    tarih_saat   TEXT    NOT NULL,
                    sikayet      TEXT    NOT NULL,
                    tani         TEXT,
                    tedavi       TEXT,
                    ucret        REAL    NOT NULL DEFAULT 0 CHECK (ucret >= 0),
                    durum        TEXT    NOT NULL DEFAULT 'Planlandi'
                                 CHECK (durum IN ('Planlandi', 'Tamamlandi', 'Iptal')),
                    FOREIGN KEY (hayvan_id) REFERENCES evcil_hayvanlar(hayvan_id) ON DELETE CASCADE,
                    FOREIGN KEY (veteriner_id) REFERENCES veterinerler(veteriner_id) ON DELETE RESTRICT
                );
                """
            )

    # ------------------------------------------------------------------
    # HASTA SAHIPLERI CRUD  (TODO: Oguzhan)
    # ------------------------------------------------------------------
    def sahip_ekle(self, sahip: HastaSahibi) -> int:
        raise NotImplementedError("VeriTabani.sahip_ekle henuz yazilmadi (Oguzhan).")

    def sahipleri_listele(self, arama: str = "") -> list[dict]:
        """Donus dict anahtarlari: sahip_id, ad, soyad, telefon, eposta, adres"""
        raise NotImplementedError("VeriTabani.sahipleri_listele henuz yazilmadi (Oguzhan).")

    def sahip_guncelle(self, sahip: HastaSahibi) -> None:
        raise NotImplementedError("VeriTabani.sahip_guncelle henuz yazilmadi (Oguzhan).")

    def sahip_sil(self, sahip_id: int) -> None:
        raise NotImplementedError("VeriTabani.sahip_sil henuz yazilmadi (Oguzhan).")

    # ------------------------------------------------------------------
    # VETERINERLER CRUD  (TODO: Oguzhan)
    # ------------------------------------------------------------------
    def veteriner_ekle(self, veteriner: Veteriner) -> int:
        raise NotImplementedError("VeriTabani.veteriner_ekle henuz yazilmadi (Oguzhan).")

    def veterinerleri_listele(self, arama: str = "") -> list[dict]:
        """Donus dict anahtarlari: veteriner_id, ad, soyad, telefon, eposta, uzmanlik, diploma_no"""
        raise NotImplementedError("VeriTabani.veterinerleri_listele henuz yazilmadi (Oguzhan).")

    def veteriner_guncelle(self, veteriner: Veteriner) -> None:
        raise NotImplementedError("VeriTabani.veteriner_guncelle henuz yazilmadi (Oguzhan).")

    def veteriner_sil(self, veteriner_id: int) -> None:
        raise NotImplementedError("VeriTabani.veteriner_sil henuz yazilmadi (Oguzhan).")

    # ------------------------------------------------------------------
    # EVCIL HAYVANLAR CRUD  (TODO: Oguzhan)
    # ------------------------------------------------------------------
    def hayvan_ekle(self, hayvan: EvcilHayvan) -> int:
        raise NotImplementedError("VeriTabani.hayvan_ekle henuz yazilmadi (Oguzhan).")

    def hayvanlari_listele(self, arama: str = "") -> list[dict]:
        """Donus dict anahtarlari: hayvan_id, sahip_id, sahip_adi, ad, tur, irk, dogum_tarihi, cinsiyet, kilo"""
        raise NotImplementedError("VeriTabani.hayvanlari_listele henuz yazilmadi (Oguzhan).")

    def hayvan_guncelle(self, hayvan: EvcilHayvan) -> None:
        raise NotImplementedError("VeriTabani.hayvan_guncelle henuz yazilmadi (Oguzhan).")

    def hayvan_sil(self, hayvan_id: int) -> None:
        raise NotImplementedError("VeriTabani.hayvan_sil henuz yazilmadi (Oguzhan).")

    # ------------------------------------------------------------------
    # ASI KAYITLARI CRUD  (TODO: Tugra)
    # ------------------------------------------------------------------
    def asi_ekle(self, asi: AsiKaydi) -> int:
        raise NotImplementedError("VeriTabani.asi_ekle henuz yazilmadi (Tugra).")

    def asilari_listele(self, durum_filtresi: str = "Tumu") -> list[dict]:
        """Donus dict anahtarlari: asi_id, hayvan_id, hayvan_adi, sahip_adi, asi_adi, uygulama_tarihi, sonraki_tarih, durum, notlar"""
        raise NotImplementedError("VeriTabani.asilari_listele henuz yazilmadi (Tugra).")

    def asi_guncelle(self, asi: AsiKaydi) -> None:
        raise NotImplementedError("VeriTabani.asi_guncelle henuz yazilmadi (Tugra).")

    def asi_sil(self, asi_id: int) -> None:
        raise NotImplementedError("VeriTabani.asi_sil henuz yazilmadi (Tugra).")

    # ------------------------------------------------------------------
    # MUAYENE RANDEVULARI CRUD  (TODO: Tugra)
    # ------------------------------------------------------------------
    def randevu_ekle(self, randevu: MuayeneRandevusu) -> int:
        raise NotImplementedError("VeriTabani.randevu_ekle henuz yazilmadi (Tugra).")

    def randevulari_listele(self, durum_filtresi: str = "Tumu") -> list[dict]:
        """Donus dict anahtarlari: randevu_id, hayvan_id, hayvan_adi, veteriner_id, veteriner_adi, tarih_saat, sikayet, tani, tedavi, ucret, durum"""
        raise NotImplementedError("VeriTabani.randevulari_listele henuz yazilmadi (Tugra).")

    def randevu_guncelle(self, randevu: MuayeneRandevusu) -> None:
        raise NotImplementedError("VeriTabani.randevu_guncelle henuz yazilmadi (Tugra).")

    def randevu_sil(self, randevu_id: int) -> None:
        raise NotImplementedError("VeriTabani.randevu_sil henuz yazilmadi (Tugra).")

    # ------------------------------------------------------------------
    # OZET ISTATISTIKLER (DASHBOARD)  (TODO: Tugra)
    # ------------------------------------------------------------------
    def ozet_istatistikler(self) -> dict:
        """Donus dict anahtarlari: toplam_sahip, toplam_hayvan, bekleyen_asi, bekleyen_randevu"""
        raise NotImplementedError("VeriTabani.ozet_istatistikler henuz yazilmadi (Tugra).")
