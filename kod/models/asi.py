"""
AsiKaydi OOP sinifi.
Sorumlu Uye: Tugra Ege Ses (@Tuugr4)

NOT: MBP 207 yonergesi geregi Python OOP is mantigi tamamen ogrenci
tarafindan yazilmalidir.
"""


class AsiKaydi:
    """
    Bir evcil hayvana ait asi takvimi kaydini temsil eder.

    TODO (Tugra):
    - __init__ icinde asi_id, hayvan_id, asi_adi, uygulama_tarihi,
      sonraki_tarih, durum, notlar alanlarini kapsulleyerek ata.
    - @property ve @*.setter tanimla:
      * asi_adi bos olamaz (ValueError).
      * uygulama_tarihi 'YYYY-AA-GG' formatinda olmali (ValueError).
      * sonraki_tarih bos degilse 'YYYY-AA-GG' formatinda olmali ve
        uygulama_tarihi'nden once olmamali (ValueError).
      * durum yalnizca 'Planlandi', 'Yapildi' veya 'Gecikti' olabilir (ValueError).
    - gecikti_mi() metodunu yaz (durum 'Planlandi' ise ve uygulama_tarihi
      bugunun tarihinden onceyse True dondursun).
    - __str__() metodunu yaz.
    """

    GECERLI_DURUMLAR = ("Planlandi", "Yapildi", "Gecikti")

    def __init__(
        self,
        hayvan_id: int,
        asi_adi: str,
        uygulama_tarihi: str,
        sonraki_tarih: str = "",
        durum: str = "Planlandi",
        notlar: str = "",
        asi_id: int | None = None,
    ):
        raise NotImplementedError("AsiKaydi.__init__ henuz yazilmadi (Tugra).")

    def gecikti_mi(self) -> bool:
        raise NotImplementedError("AsiKaydi.gecikti_mi henuz yazilmadi (Tugra).")
