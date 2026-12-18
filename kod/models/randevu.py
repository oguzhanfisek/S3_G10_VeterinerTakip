from datetime import datetime
from math import isfinite


class MuayeneRandevusu:
    """
    Bir evcil hayvan icin olusturulan muayene randevusunu ve gecmis kaydini temsil eder.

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
        self.randevu_id = randevu_id
        self.hayvan_id = hayvan_id
        self.veteriner_id = veteriner_id
        self.tarih_saat = tarih_saat
        self.sikayet = sikayet
        self.tani = tani or ""
        self.tedavi = tedavi or ""
        self.ucret = ucret
        self.durum = durum

    @property
    def tarih_saat(self):
        return self._tarih_saat

    @tarih_saat.setter
    def tarih_saat(self, deger):
        try:
            tarih = datetime.strptime(deger, "%Y-%m-%d %H:%M")
            if tarih.isoformat(" ", timespec="minutes") != deger:
                raise ValueError
        except (ValueError, TypeError):
            raise ValueError("Tarih ve saati YYYY-AA-GG SS:DD biçiminde girin.") from None
        self._tarih_saat = deger

    @property
    def sikayet(self):
        return self._sikayet

    @sikayet.setter
    def sikayet(self, deger):
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Şikâyet boş bırakılamaz.")
        self._sikayet = deger.strip()

    @property
    def ucret(self):
        return self._ucret

    @ucret.setter
    def ucret(self, deger):
        try:
            tutar = float(deger)
        except (TypeError, ValueError, OverflowError):
            raise ValueError("Ücret sayısal olmalı.") from None
        if not isfinite(tutar) or tutar < 0:
            raise ValueError("Geçerli bir sıfır veya pozitif ücret girin.")
        self._ucret = tutar

    @property
    def durum(self):
        return self._durum

    @durum.setter
    def durum(self, deger):
        if deger not in self.GECERLI_DURUMLAR:
            raise ValueError("Geçersiz randevu durumu.")
        self._durum = deger

    def tamamla(self, tani: str, tedavi: str, ucret: float) -> None:
        self.ucret = ucret
        self.tani = tani
        self.tedavi = tedavi
        self.durum = "Tamamlandi"

    def __str__(self):
        return f"{self.tarih_saat} - {self.sikayet} ({self.durum})"
