"""
Kisi, HastaSahibi ve Veteriner OOP siniflari.
Sorumlu Uye: Oguzhan Fisek (@oguzhanfisek)
"""


class Kisi:
    """
    HastaSahibi ve Veteriner siniflarinin ortak ebeveyn (parent) sinifi.
    """

    def __init__(self, ad: str, soyad: str, telefon: str, eposta: str = ""):
        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon
        self.eposta = eposta

    @property
    def ad(self) -> str:
        return self._ad

    @ad.setter
    def ad(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Ad bos olamaz.")
        self._ad = deger.strip()

    @property
    def soyad(self) -> str:
        return self._soyad

    @soyad.setter
    def soyad(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Soyad bos olamaz.")
        self._soyad = deger.strip()

    @property
    def telefon(self) -> str:
        return self._telefon

    @telefon.setter
    def telefon(self, deger: str) -> None:
        if not isinstance(deger, str):
            raise ValueError("Telefon metin (str) formatinda olmalidir.")
        temiz_tel = deger.strip()
        if not temiz_tel.isdigit() or len(temiz_tel) < 10:
            raise ValueError("Telefon en az 10 haneli olmali ve sadece rakamlardan olusmalidir.")
        self._telefon = temiz_tel

    @property
    def eposta(self) -> str:
        return self._eposta

    @eposta.setter
    def eposta(self, deger: str) -> None:
        if not isinstance(deger, str):
            raise ValueError("E-posta metin (str) formatinda olmalidir.")
        temiz = deger.strip()
        if temiz and "@" not in temiz:
            raise ValueError("Gecerli bir e-posta adresi giriniz.")
        self._eposta = temiz

    def tam_ad(self) -> str:
        return f"{self._ad} {self._soyad}"

    def __str__(self) -> str:
        return f"{self.tam_ad()} ({self._telefon})"


class HastaSahibi(Kisi):
    """
    Kisi sinifindan kalitim alan HastaSahibi sinifi.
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
        super().__init__(ad, soyad, telefon, eposta)
        self.sahip_id = sahip_id
        self.adres = adres

    @property
    def adres(self) -> str:
        return self._adres

    @adres.setter
    def adres(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Adres bos olamaz.")
        self._adres = deger.strip()

    def to_dict(self) -> dict:
        return {
            "sahip_id": self.sahip_id,
            "ad": self.ad,
            "soyad": self.soyad,
            "telefon": self.telefon,
            "eposta": self.eposta,
            "adres": self.adres,
        }

    def __str__(self) -> str:
        return f"Hasta Sahibi: {self.tam_ad()} | Tel: {self.telefon} | Adres: {self.adres}"


class Veteriner(Kisi):
    """
    Kisi sinifindan kalitim alan Veteriner sinifi.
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
        super().__init__(ad, soyad, telefon, eposta)
        self.veteriner_id = veteriner_id
        self.uzmanlik = uzmanlik
        self.diploma_no = diploma_no

    @property
    def uzmanlik(self) -> str:
        return self._uzmanlik

    @uzmanlik.setter
    def uzmanlik(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Uzmanlik alani bos olamaz.")
        self._uzmanlik = deger.strip()

    @property
    def diploma_no(self) -> str:
        return self._diploma_no

    @diploma_no.setter
    def diploma_no(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Diploma numarasi bos olamaz.")
        self._diploma_no = deger.strip()

    def to_dict(self) -> dict:
        return {
            "veteriner_id": self.veteriner_id,
            "ad": self.ad,
            "soyad": self.soyad,
            "telefon": self.telefon,
            "eposta": self.eposta,
            "uzmanlik": self.uzmanlik,
            "diploma_no": self.diploma_no,
        }

    def __str__(self) -> str:
        return f"Vet. {self.tam_ad()} - {self.uzmanlik} (Diploma: {self.diploma_no})"