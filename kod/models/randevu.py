"""
MuayeneRandevusu OOP sinifi.
Sorumlu Uye: Tugra Ege Ses (@Tuugr4)

NOT: MBP 207 yonergesi geregi Python OOP is mantigi tamamen ogrenci
tarafindan yazilmalidir.
"""


class MuayeneRandevusu:
    """
    Bir evcil hayvan icin olusturulan muayene randevusunu ve gecmis kaydini temsil eder.

    TODO (Tugra):
    - __init__ icinde randevu_id, hayvan_id, veteriner_id, tarih_saat,
      sikayet, tani, tedavi, ucret, durum alanlarini kapsulleyerek ata.
    - @property ve @*.setter tanimla:
      * sikayet bos olamaz (ValueError).
      * tarih_saat 'YYYY-AA-GG SS:DD' formatinda olmali (ValueError).
      * ucret 0 veya daha buyuk bir sayi olmali (ValueError).
      * durum yalnizca 'Planlandi', 'Tamamlandi' veya 'Iptal' olabilir (ValueError).
    - tamamla(tani, tedavi, ucret) metodunu yaz (durumu 'Tamamlandi' yapip
      tani, tedavi ve ucreti guncellesin).
    - __str__() metodunu yaz.
    """

    GECERLI_DURUMLAR = ("Planlandi", "Tamamlandi", "Iptal")

    def __init__(
        self,
        hayvan_id: int,
        veteriner_id: int,
        tarih_saat: str,
        sikayet: str,
        tani: str = "",
        tedavi: str = "",
        ucret: float = 0.0,
        durum: str = "Planlandi",
        randevu_id: int | None = None,
    ):
        raise NotImplementedError("MuayeneRandevusu.__init__ henuz yazilmadi (Tugra).")

    def tamamla(self, tani: str, tedavi: str, ucret: float) -> None:
        raise NotImplementedError("MuayeneRandevusu.tamamla henuz yazilmadi (Tugra).")
