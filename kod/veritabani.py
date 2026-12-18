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
    # HASTA SAHIPLERI CRUD  (Oguzhan)
    # ------------------------------------------------------------------
    def sahip_ekle(self, sahip: HastaSahibi) -> int:
        with self._baglanti_al() as conn:
            cur = conn.execute(
                """
                INSERT INTO hasta_sahipleri (ad, soyad, telefon, eposta, adres)
                VALUES (?, ?, ?, ?, ?)
                """,
                (sahip.ad, sahip.soyad, sahip.telefon, sahip.eposta, sahip.adres),
            )
            return int(cur.lastrowid)

    def sahipleri_listele(self, arama: str = "") -> list[dict]:
        """Donus dict anahtarlari: sahip_id, ad, soyad, telefon, eposta, adres"""
        temiz = arama.strip()
        with self._baglanti_al() as conn:
            if temiz:
                desen = f"%{temiz}%"
                rows = conn.execute(
                    """
                    SELECT sahip_id, ad, soyad, telefon, eposta, adres
                    FROM hasta_sahipleri
                    WHERE ad LIKE ? OR soyad LIKE ? OR (ad || ' ' || soyad) LIKE ?
                       OR telefon LIKE ? OR eposta LIKE ? OR adres LIKE ?
                    ORDER BY sahip_id DESC
                    """,
                    (desen, desen, desen, desen, desen, desen),
                ).fetchall()
            else:
                rows = conn.execute(
                    """
                    SELECT sahip_id, ad, soyad, telefon, eposta, adres
                    FROM hasta_sahipleri
                    ORDER BY sahip_id DESC
                    """
                ).fetchall()
        return [dict(row) for row in rows]

    def sahip_guncelle(self, sahip: HastaSahibi) -> None:
        if sahip.sahip_id is None:
            raise ValueError("Guncelleme icin gecerli bir sahip_id gereklidir.")
        with self._baglanti_al() as conn:
            conn.execute(
                """
                UPDATE hasta_sahipleri
                SET ad = ?, soyad = ?, telefon = ?, eposta = ?, adres = ?
                WHERE sahip_id = ?
                """,
                (
                    sahip.ad,
                    sahip.soyad,
                    sahip.telefon,
                    sahip.eposta,
                    sahip.adres,
                    sahip.sahip_id,
                ),
            )

    def sahip_sil(self, sahip_id: int) -> None:
        with self._baglanti_al() as conn:
            conn.execute(
                "DELETE FROM hasta_sahipleri WHERE sahip_id = ?",
                (sahip_id,),
            )

    # ------------------------------------------------------------------
    # VETERINERLER CRUD  (Oguzhan)
    # ------------------------------------------------------------------
    def veteriner_ekle(self, veteriner: Veteriner) -> int:
        with self._baglanti_al() as conn:
            cur = conn.execute(
                """
                INSERT INTO veterinerler (ad, soyad, telefon, eposta, uzmanlik, diploma_no)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    veteriner.ad,
                    veteriner.soyad,
                    veteriner.telefon,
                    veteriner.eposta,
                    veteriner.uzmanlik,
                    veteriner.diploma_no,
                ),
            )
            return int(cur.lastrowid)

    def veterinerleri_listele(self, arama: str = "") -> list[dict]:
        """Donus dict anahtarlari: veteriner_id, ad, soyad, telefon, eposta, uzmanlik, diploma_no"""
        temiz = arama.strip()
        with self._baglanti_al() as conn:
            if temiz:
                desen = f"%{temiz}%"
                rows = conn.execute(
                    """
                    SELECT veteriner_id, ad, soyad, telefon, eposta, uzmanlik, diploma_no
                    FROM veterinerler
                    WHERE ad LIKE ? OR soyad LIKE ? OR (ad || ' ' || soyad) LIKE ?
                       OR telefon LIKE ? OR uzmanlik LIKE ? OR diploma_no LIKE ?
                    ORDER BY veteriner_id DESC
                    """,
                    (desen, desen, desen, desen, desen, desen),
                ).fetchall()
            else:
                rows = conn.execute(
                    """
                    SELECT veteriner_id, ad, soyad, telefon, eposta, uzmanlik, diploma_no
                    FROM veterinerler
                    ORDER BY veteriner_id DESC
                    """
                ).fetchall()
        return [dict(row) for row in rows]

    def veteriner_guncelle(self, veteriner: Veteriner) -> None:
        if veteriner.veteriner_id is None:
            raise ValueError("Guncelleme icin gecerli bir veteriner_id gereklidir.")
        with self._baglanti_al() as conn:
            conn.execute(
                """
                UPDATE veterinerler
                SET ad = ?, soyad = ?, telefon = ?, eposta = ?, uzmanlik = ?, diploma_no = ?
                WHERE veteriner_id = ?
                """,
                (
                    veteriner.ad,
                    veteriner.soyad,
                    veteriner.telefon,
                    veteriner.eposta,
                    veteriner.uzmanlik,
                    veteriner.diploma_no,
                    veteriner.veteriner_id,
                ),
            )

    def veteriner_sil(self, veteriner_id: int) -> None:
        with self._baglanti_al() as conn:
            conn.execute(
                "DELETE FROM veterinerler WHERE veteriner_id = ?",
                (veteriner_id,),
            )

    # ------------------------------------------------------------------
    # EVCIL HAYVANLAR CRUD  (Oguzhan)
    # ------------------------------------------------------------------
    def hayvan_ekle(self, hayvan: EvcilHayvan) -> int:
        with self._baglanti_al() as conn:
            cur = conn.execute(
                """
                INSERT INTO evcil_hayvanlar
                    (sahip_id, ad, tur, irk, dogum_tarihi, cinsiyet, kilo)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    hayvan.sahip_id,
                    hayvan.ad,
                    hayvan.tur,
                    hayvan.irk,
                    hayvan.dogum_tarihi,
                    hayvan.cinsiyet,
                    hayvan.kilo,
                ),
            )
            return int(cur.lastrowid)

    def hayvanlari_listele(self, arama: str = "") -> list[dict]:
        """Donus dict anahtarlari: hayvan_id, sahip_id, sahip_adi, ad, tur, irk, dogum_tarihi, cinsiyet, kilo"""
        temiz = arama.strip()
        with self._baglanti_al() as conn:
            if temiz:
                desen = f"%{temiz}%"
                rows = conn.execute(
                    """
                    SELECT
                        h.hayvan_id,
                        h.sahip_id,
                        (s.ad || ' ' || s.soyad) AS sahip_adi,
                        h.ad,
                        h.tur,
                        h.irk,
                        h.dogum_tarihi,
                        h.cinsiyet,
                        h.kilo
                    FROM evcil_hayvanlar h
                    INNER JOIN hasta_sahipleri s ON h.sahip_id = s.sahip_id
                    WHERE h.ad LIKE ? OR h.tur LIKE ? OR h.irk LIKE ?
                       OR (s.ad || ' ' || s.soyad) LIKE ?
                    ORDER BY h.hayvan_id DESC
                    """,
                    (desen, desen, desen, desen),
                ).fetchall()
            else:
                rows = conn.execute(
                    """
                    SELECT
                        h.hayvan_id,
                        h.sahip_id,
                        (s.ad || ' ' || s.soyad) AS sahip_adi,
                        h.ad,
                        h.tur,
                        h.irk,
                        h.dogum_tarihi,
                        h.cinsiyet,
                        h.kilo
                    FROM evcil_hayvanlar h
                    INNER JOIN hasta_sahipleri s ON h.sahip_id = s.sahip_id
                    ORDER BY h.hayvan_id DESC
                    """
                ).fetchall()
        return [dict(row) for row in rows]

    def hayvan_guncelle(self, hayvan: EvcilHayvan) -> None:
        if hayvan.hayvan_id is None:
            raise ValueError("Guncelleme icin gecerli bir hayvan_id gereklidir.")
        with self._baglanti_al() as conn:
            conn.execute(
                """
                UPDATE evcil_hayvanlar
                SET sahip_id = ?, ad = ?, tur = ?, irk = ?, dogum_tarihi = ?, cinsiyet = ?, kilo = ?
                WHERE hayvan_id = ?
                """,
                (
                    hayvan.sahip_id,
                    hayvan.ad,
                    hayvan.tur,
                    hayvan.irk,
                    hayvan.dogum_tarihi,
                    hayvan.cinsiyet,
                    hayvan.kilo,
                    hayvan.hayvan_id,
                ),
            )

    def hayvan_sil(self, hayvan_id: int) -> None:
        with self._baglanti_al() as conn:
            conn.execute(
                "DELETE FROM evcil_hayvanlar WHERE hayvan_id = ?",
                (hayvan_id,),
            )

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