-- ============================================================================
-- MBP 207 Donem Sonu Projesi - Veteriner Klinik ve Asi Takip Sistemi
-- Grup: S3_G10 (Oguzhan Fisek, Tugra Ege Ses)
-- Veri Tabani: SQLite 3
-- ============================================================================

PRAGMA foreign_keys = ON;

-- ----------------------------------------------------------------------------
-- 1. TABLO OLUSTURMA (CREATE TABLE)
-- ----------------------------------------------------------------------------

-- 1.1 Hasta Sahipleri Tablosu
CREATE TABLE IF NOT EXISTS hasta_sahipleri (
    sahip_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    ad          TEXT    NOT NULL,
    soyad       TEXT    NOT NULL,
    telefon     TEXT    NOT NULL UNIQUE,
    eposta      TEXT,
    adres       TEXT    NOT NULL
);

-- 1.2 Veterinerler Tablosu
CREATE TABLE IF NOT EXISTS veterinerler (
    veteriner_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad           TEXT    NOT NULL,
    soyad        TEXT    NOT NULL,
    telefon      TEXT    NOT NULL UNIQUE,
    eposta       TEXT,
    uzmanlik     TEXT    NOT NULL,
    diploma_no   TEXT    NOT NULL UNIQUE
);

-- 1.3 Evcil Hayvanlar Tablosu (hasta_sahipleri ile 1-N iliski)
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

-- 1.4 Asi Kayitlari Tablosu (evcil_hayvanlar ile 1-N iliski)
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

-- 1.5 Muayene Randevulari Tablosu (evcil_hayvanlar ve veterinerler ile iliski)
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

-- ----------------------------------------------------------------------------
-- 2. ORNEK VERILER (INSERT)
-- ----------------------------------------------------------------------------

INSERT OR IGNORE INTO hasta_sahipleri (sahip_id, ad, soyad, telefon, eposta, adres) VALUES
(1, 'Ahmet',  'Yilmaz', '05321112233', 'ahmet.yilmaz@ornek.com',  'Karsiyaka, Izmir'),
(2, 'Selin',  'Kaya',   '05334445566', 'selin.kaya@ornek.com',    'Bornova, Izmir'),
(3, 'Mert',   'Demir',  '05357778899', 'mert.demir@ornek.com',    'Buca, Izmir');

INSERT OR IGNORE INTO veterinerler (veteriner_id, ad, soyad, telefon, eposta, uzmanlik, diploma_no) VALUES
(1, 'Dr. Elif',  'Aydin',  '05412223344', 'elif.aydin@vetklinik.com',  'Ic Hastaliklari', 'VET-2019-1042'),
(2, 'Dr. Kerem', 'Celik',  '05423334455', 'kerem.celik@vetklinik.com', 'Cerrahi',         'VET-2021-2087');

INSERT OR IGNORE INTO evcil_hayvanlar (hayvan_id, sahip_id, ad, tur, irk, dogum_tarihi, cinsiyet, kilo) VALUES
(1, 1, 'Pamuk', 'Kedi',  'British Shorthair', '2023-04-12', 'Disi',  4.2),
(2, 1, 'Karabas', 'Kopek', 'Golden Retriever', '2021-09-03', 'Erkek', 28.5),
(3, 2, 'Boncuk', 'Kedi',  'Tekir',            '2024-01-20', 'Disi',  3.4),
(4, 3, 'Pasa',   'Kopek', 'Alman Kurdu',      '2022-06-15', 'Erkek', 32.0);

INSERT OR IGNORE INTO asi_kayitlari (asi_id, hayvan_id, asi_adi, uygulama_tarihi, sonraki_tarih, durum, notlar) VALUES
(1, 1, 'Kuduz Asisi',      '2026-01-15', '2027-01-15', 'Yapildi',   'Sorunsuz uygulandi.'),
(2, 1, 'Karma Asi (FVRCP)','2026-12-24', '2027-12-24', 'Planlandi', 'Yillik tekrar dozu.'),
(3, 2, 'Kuduz Asisi',      '2025-11-10', '2026-11-10', 'Gecikti',   'Sahibine hatirlatma yapilmali.'),
(4, 3, 'Ic-Dis Parazit',   '2026-12-20', '2027-03-20', 'Planlandi', '3 aylik periyodik doz.');

INSERT OR IGNORE INTO muayene_randevulari (randevu_id, hayvan_id, veteriner_id, tarih_saat, sikayet, tani, tedavi, ucret, durum) VALUES
(1, 1, 1, '2026-12-10 10:30', 'Istahsizlik ve halsizlik', 'Hafif mide usutmesi', 'Vitamin takviyesi ve diyet mama', 850.0,  'Tamamlandi'),
(2, 2, 2, '2026-12-18 14:00', 'Sag arka ayakta topallama', 'Bag zorlanmasi',      'Istirahat ve agri kesici',        1250.0, 'Planlandi'),
(3, 4, 1, '2026-12-22 11:00', 'Rutin genel kontrol',       '',                    '',                                600.0,  'Planlandi');

-- ----------------------------------------------------------------------------
-- 3. UYGULAMANIN KULLANDIGI TEMEL SORGULAR
-- ----------------------------------------------------------------------------

-- 3.1 Hasta sahiplerini listeleme
SELECT sahip_id, ad, soyad, telefon, eposta, adres
FROM hasta_sahipleri
ORDER BY ad, soyad;

-- 3.2 Evcil hayvanlari sahip adiyla birlikte listeleme (JOIN)
SELECT h.hayvan_id, h.sahip_id, s.ad || ' ' || s.soyad AS sahip_adi,
       h.ad, h.tur, h.irk, h.dogum_tarihi, h.cinsiyet, h.kilo
FROM evcil_hayvanlar h
INNER JOIN hasta_sahipleri s ON h.sahip_id = s.sahip_id
ORDER BY h.hayvan_id DESC;

-- 3.3 Asi kayitlarini hayvan ve sahip bilgisiyle listeleme
SELECT a.asi_id, a.hayvan_id, h.ad AS hayvan_adi,
       s.ad || ' ' || s.soyad AS sahip_adi,
       a.asi_adi, a.uygulama_tarihi, a.sonraki_tarih, a.durum, a.notlar
FROM asi_kayitlari a
INNER JOIN evcil_hayvanlar h ON a.hayvan_id = h.hayvan_id
INNER JOIN hasta_sahipleri s ON h.sahip_id = s.sahip_id
ORDER BY a.uygulama_tarihi DESC;

-- 3.4 Muayene randevularini hayvan ve veteriner bilgisiyle listeleme
SELECT r.randevu_id, r.hayvan_id, h.ad AS hayvan_adi,
       r.veteriner_id, v.ad || ' ' || v.soyad AS veteriner_adi,
       r.tarih_saat, r.sikayet, r.tani, r.tedavi, r.ucret, r.durum
FROM muayene_randevulari r
INNER JOIN evcil_hayvanlar h ON r.hayvan_id = h.hayvan_id
INNER JOIN veterinerler v ON r.veteriner_id = v.veteriner_id
ORDER BY r.tarih_saat DESC;

-- 3.5 Ozet istatistikler (Dashboard)
SELECT
    (SELECT COUNT(*) FROM hasta_sahipleri) AS toplam_sahip,
    (SELECT COUNT(*) FROM evcil_hayvanlar) AS toplam_hayvan,
    (SELECT COUNT(*) FROM asi_kayitlari WHERE durum IN ('Planlandi', 'Gecikti')) AS bekleyen_asi,
    (SELECT COUNT(*) FROM muayene_randevulari WHERE durum = 'Planlandi') AS bekleyen_randevu;
