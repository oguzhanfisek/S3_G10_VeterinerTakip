from datetime import date


class AsiKaydi:
    """
    Bir evcil hayvana ait asi takvimi kaydini temsil eder.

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
        self.asi_id = asi_id
        self.hayvan_id = hayvan_id
        self.asi_adi = asi_adi
        self._sonraki_tarih = ""
        self.uygulama_tarihi = uygulama_tarihi
        self.sonraki_tarih = sonraki_tarih
        self.durum = durum
        self.notlar = notlar or ""

    @property
    def asi_adi(self):
        return self._asi_adi

    @asi_adi.setter
    def asi_adi(self, deger):
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Aşı adı boş bırakılamaz.")
        self._asi_adi = deger.strip()

    @staticmethod
    def _tarih_kontrol(deger):
        try:
            tarih = date.fromisoformat(deger)
            if tarih.isoformat() != deger:
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError("Tarihi YYYY-AA-GG biçiminde girin.") from None

    @property
    def uygulama_tarihi(self):
        return self._uygulama_tarihi

    @uygulama_tarihi.setter
    def uygulama_tarihi(self, deger):
        self._tarih_kontrol(deger)
        if self.sonraki_tarih and deger > self.sonraki_tarih:
            raise ValueError("Uygulama tarihi sonraki aşı tarihini geçemez.")
        self._uygulama_tarihi = deger

    @property
    def sonraki_tarih(self):
        return self._sonraki_tarih

    @sonraki_tarih.setter
    def sonraki_tarih(self, deger):
        if deger is None or deger == "":
            self._sonraki_tarih = ""
            return
        self._tarih_kontrol(deger)
        if deger < self.uygulama_tarihi:
            raise ValueError("Sonraki aşı tarihi uygulamadan önce olamaz.")
        self._sonraki_tarih = deger

    @property
    def durum(self):
        return self._durum

    @durum.setter
    def durum(self, deger):
        if deger not in self.GECERLI_DURUMLAR:
            raise ValueError("Geçersiz aşı durumu.")
        self._durum = deger

    def gecikti_mi(self) -> bool:
        return self.durum == "Planlandi" and self.uygulama_tarihi < date.today().isoformat()

    def __str__(self):
        return f"{self.asi_adi} - {self.uygulama_tarihi} ({self.durum})"
