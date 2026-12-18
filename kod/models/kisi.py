"""
Kisi, HastaSahibi ve Veteriner OOP siniflari.
Sorumlu Uye: Oguzhan Fisek (@oguzhanfisek)

NOT: MBP 207 yonergesi geregi Python OOP is mantigi (siniflar, kalitim,
kapsulleme, dogrulama) tamamen ogrenci tarafindan yazilmalidir.
Asagidaki iskelet yalnizca GUI ile uyumlu arayuz imzalarini gosterir.
"""


class Kisi:
    """
    HastaSahibi ve Veteriner siniflarinin ortak ebeveyn (parent) sinifi.

    TODO (Oguzhan):
    - __init__ icinde ad, soyad, telefon, eposta ozelliklerini kapsulleyerek ata
      (ornegin _ad, _soyad, _telefon, _eposta).
    - ad, soyad, telefon icin @property ve @*.setter tanimla:
      * ad ve soyad bos olamaz (ValueError firlat).
      * telefon en az 10 haneli ve rakamlardan olusmali (ValueError firlat).
    - tam_ad() metodunu yaz ("Ad Soyad" dondursun).
    - __str__() metodunu yaz.
    """

    def __init__(self, ad: str, soyad: str, telefon: str, eposta: str = ""):
        raise NotImplementedError("Kisi.__init__ henuz yazilmadi (Oguzhan).")

    def tam_ad(self) -> str:
        raise NotImplementedError("Kisi.tam_ad henuz yazilmadi (Oguzhan).")


class HastaSahibi(Kisi):
    """
    Kisi sinifindan kalitim alan HastaSahibi sinifi.

    TODO (Oguzhan):
    - super().__init__(ad, soyad, telefon, eposta) cagir.
    - sahip_id (int | None) ve adres (str) ozelliklerini ata.
    - adres icin @property ve @adres.setter yaz (bos olamaz -> ValueError).
    - to_dict() metodunu yaz (GUI/DB islemlerinde kolaylik saglar).
    """

    def __init__(
        self,
        ad: str,
        soyad: str,
        telefon: str,
        adres: str,
        eposta: str = "",
        sahip_id: int | None = None,
    ):
        raise NotImplementedError("HastaSahibi.__init__ henuz yazilmadi (Oguzhan).")


class Veteriner(Kisi):
    """
    Kisi sinifindan kalitim alan Veteriner sinifi.

    TODO (Oguzhan):
    - super().__init__(ad, soyad, telefon, eposta) cagir.
    - veteriner_id (int | None), uzmanlik (str), diploma_no (str) ozelliklerini ata.
    - uzmanlik ve diploma_no bos olamaz (ValueError firlat).
    - to_dict() metodunu yaz.
    """

    def __init__(
        self,
        ad: str,
        soyad: str,
        telefon: str,
        uzmanlik: str,
        diploma_no: str,
        eposta: str = "",
        veteriner_id: int | None = None,
    ):
        raise NotImplementedError("Veteriner.__init__ henuz yazilmadi (Oguzhan).")
