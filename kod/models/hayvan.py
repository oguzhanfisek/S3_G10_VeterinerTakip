"""
EvcilHayvan OOP sinifi.
Sorumlu Uye: Oguzhan Fisek (@oguzhanfisek)

NOT: MBP 207 yonergesi geregi Python OOP is mantigi tamamen ogrenci
tarafindan yazilmalidir.
"""


class EvcilHayvan:
    """
    Klinige kayitli bir evcil hayvani temsil eder.

    TODO (Oguzhan):
    - __init__ icinde hayvan_id, sahip_id, ad, tur, irk, dogum_tarihi,
      cinsiyet, kilo alanlarini kapsulleyerek ata.
    - @property ve @*.setter tanimla:
      * ad, tur, irk bos olamaz (ValueError).
      * cinsiyet yalnizca 'Erkek' veya 'Disi' olabilir (ValueError).
      * kilo 0'dan buyuk bir sayi olmali (ValueError).
      * dogum_tarihi 'YYYY-AA-GG' formatinda olmali (datetime.strptime ile dogrula).
    - yas_hesapla() metodunu yaz (dogum_tarihi'nden yasi yil olarak hesaplasin).
    - __str__() metodunu yaz.
    """

    def __init__(
        self,
        sahip_id: int,
        ad: str,
        tur: str,
        irk: str,
        dogum_tarihi: str,
        cinsiyet: str,
        kilo: float,
        hayvan_id: int | None = None,
    ):
        raise NotImplementedError("EvcilHayvan.__init__ henuz yazilmadi (Oguzhan).")

    def yas_hesapla(self) -> int:
        raise NotImplementedError("EvcilHayvan.yas_hesapla henuz yazilmadi (Oguzhan).")
