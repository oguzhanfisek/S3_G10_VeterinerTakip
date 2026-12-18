"""
EvcilHayvan OOP sinifi.
Sorumlu Uye: Oguzhan Fisek (@oguzhanfisek)
"""

from datetime import date, datetime


class EvcilHayvan:
    """
    Klinige kayitli bir evcil hayvani temsil eder.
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
        self.hayvan_id = hayvan_id
        self.sahip_id = sahip_id
        self.ad = ad
        self.tur = tur
        self.irk = irk
        self.dogum_tarihi = dogum_tarihi
        self.cinsiyet = cinsiyet
        self.kilo = kilo

    @property
    def hayvan_id(self) -> int | None:
        return self._hayvan_id

    @hayvan_id.setter
    def hayvan_id(self, deger: int | None) -> None:
        self._hayvan_id = deger

    @property
    def sahip_id(self) -> int:
        return self._sahip_id

    @sahip_id.setter
    def sahip_id(self, deger: int) -> None:
        if isinstance(deger, bool) or not isinstance(deger, int) or deger <= 0:
            raise ValueError("Gecerli bir sahip_id girilmelidir.")
        self._sahip_id = deger

    @property
    def ad(self) -> str:
        return self._ad

    @ad.setter
    def ad(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Ad bos olamaz.")
        self._ad = deger.strip()

    @property
    def tur(self) -> str:
        return self._tur

    @tur.setter
    def tur(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Tur bos olamaz.")
        self._tur = deger.strip()

    @property
    def irk(self) -> str:
        return self._irk

    @irk.setter
    def irk(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Irk bos olamaz.")
        self._irk = deger.strip()

    @property
    def dogum_tarihi(self) -> str:
        return self._dogum_tarihi

    @dogum_tarihi.setter
    def dogum_tarihi(self, deger: str) -> None:
        if not isinstance(deger, str):
            raise ValueError("Dogum tarihi metin (str) formatinda olmalidir.")
        temiz = deger.strip()
        try:
            tarih = datetime.strptime(temiz, "%Y-%m-%d").date()
        except ValueError as err:
            raise ValueError("Dogum tarihi 'YYYY-AA-GG' formatinda gecerli bir tarih olmalidir.") from err
        if tarih.strftime("%Y-%m-%d") != temiz:
            raise ValueError("Dogum tarihi 'YYYY-AA-GG' formatinda olmalidir.")
        if tarih > date.today():
            raise ValueError("Dogum tarihi bugunden ileri olamaz.")
        self._dogum_tarihi = temiz

    @property
    def cinsiyet(self) -> str:
        return self._cinsiyet

    @cinsiyet.setter
    def cinsiyet(self, deger: str) -> None:
        if not isinstance(deger, str):
            raise ValueError("Cinsiyet 'Erkek' veya 'Disi' olmalidir.")
        temiz = deger.strip()
        if temiz not in ("Erkek", "Disi"):
            raise ValueError("Cinsiyet yalnizca 'Erkek' veya 'Disi' olabilir.")
        self._cinsiyet = temiz

    @property
    def kilo(self) -> float:
        return self._kilo

    @kilo.setter
    def kilo(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or deger <= 0:
            raise ValueError("Kilo 0'dan buyuk bir sayi olmalidir.")
        self._kilo = float(deger)

    def yas_hesapla(self) -> int:
        dogum = datetime.strptime(self._dogum_tarihi, "%Y-%m-%d").date()
        bugun = date.today()
        yas = bugun.year - dogum.year - ((bugun.month, bugun.day) < (dogum.month, dogum.day))
        return max(0, yas)

    def to_dict(self) -> dict:
        return {
            "hayvan_id": self.hayvan_id,
            "sahip_id": self.sahip_id,
            "ad": self.ad,
            "tur": self.tur,
            "irk": self.irk,
            "dogum_tarihi": self.dogum_tarihi,
            "cinsiyet": self.cinsiyet,
            "kilo": self.kilo,
        }

    def __str__(self) -> str:
        return f"{self._ad} ({self._tur} - {self._irk}, {self._cinsiyet}, {self.yas_hesapla()} yas, {self._kilo} kg)"