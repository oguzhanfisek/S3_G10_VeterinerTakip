"""
Muayene Randevulari ve Gecmis Kayitlar yonetim ekrani (CRUD).
"""

import customtkinter as ctk

from models.randevu import MuayeneRandevusu
from gui.widgets import (
    VeriTablosu,
    bilgi_goster,
    hata_goster,
    onay_sor,
    ozellik_hazir_degil_uyar,
)


class RandevularEkrani(ctk.CTkFrame):
    """Muayene randevusu olusturma, listeleme, guncelleme ve silme ekrani."""

    def __init__(self, master, db, veri_degisti_callback=None):
        super().__init__(master, fg_color="transparent")
        self.db = db
        self.veri_degisti_callback = veri_degisti_callback

        self._secili_randevu_id: int | None = None
        self._hayvan_haritasi: dict[str, int] = {}
        self._vet_haritasi: dict[str, int] = {}

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=0, minsize=330)
        self.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            self,
            text="Muayene Randevulari ve Gecmis Kayitlar",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=(12, 8))

        # Sol kaydirilabilir form paneli
        form = ctk.CTkScrollableFrame(self)
        form.grid(row=1, column=0, sticky="nsew", padx=(16, 10), pady=(0, 16))

        ctk.CTkLabel(
            form, text="Randevu / Muayene Bilgileri", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", padx=10, pady=(8, 6))

        ctk.CTkLabel(form, text="Evcil Hayvan *", anchor="w").pack(fill="x", padx=10, pady=(4, 2))
        self.hayvan_secim = ctk.CTkOptionMenu(form, values=["Kayitli hayvan yok"])
        self.hayvan_secim.pack(fill="x", padx=10, pady=(0, 4))

        ctk.CTkLabel(form, text="Veteriner *", anchor="w").pack(fill="x", padx=10, pady=(4, 2))
        self.vet_secim = ctk.CTkOptionMenu(form, values=["Kayitli veteriner yok"])
        self.vet_secim.pack(fill="x", padx=10, pady=(0, 4))

        self.r_tarih = self._alan_ekle(form, "Tarih ve Saat * (YYYY-AA-GG SS:DD)")
        self.r_sikayet = self._alan_ekle(form, "Sikayet *")
        self.r_tani = self._alan_ekle(form, "Tani")
        self.r_tedavi = self._alan_ekle(form, "Tedavi / Recete")
        self.r_ucret = self._alan_ekle(form, "Muayene Ucreti (TL)")

        ctk.CTkLabel(form, text="Durum *", anchor="w").pack(fill="x", padx=10, pady=(6, 2))
        self.r_durum = ctk.CTkOptionMenu(form, values=["Planlandi", "Tamamlandi", "Iptal"])
        self.r_durum.pack(fill="x", padx=10, pady=(0, 6))

        btn1 = ctk.CTkFrame(form, fg_color="transparent")
        btn1.pack(fill="x", padx=10, pady=(10, 4))
        ctk.CTkButton(btn1, text="Ekle", command=self._randevu_ekle).pack(
            side="left", expand=True, fill="x", padx=(0, 4)
        )
        ctk.CTkButton(
            btn1,
            text="Guncelle",
            fg_color="#d97706",
            hover_color="#b45309",
            command=self._randevu_guncelle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        btn2 = ctk.CTkFrame(form, fg_color="transparent")
        btn2.pack(fill="x", padx=10, pady=4)
        ctk.CTkButton(
            btn2,
            text="Sil",
            fg_color="#dc2626",
            hover_color="#991b1b",
            command=self._randevu_sil,
        ).pack(side="left", expand=True, fill="x", padx=(0, 4))
        ctk.CTkButton(
            btn2,
            text="Temizle",
            fg_color="#4b5563",
            hover_color="#374151",
            command=self._form_temizle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        # Sag liste paneli
        sag = ctk.CTkFrame(self, fg_color="transparent")
        sag.grid(row=1, column=1, sticky="nsew", padx=(0, 16), pady=(0, 16))
        sag.grid_rowconfigure(1, weight=1)
        sag.grid_columnconfigure(0, weight=1)

        filtre_bar = ctk.CTkFrame(sag, fg_color="transparent")
        filtre_bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ctk.CTkLabel(filtre_bar, text="Durum Filtresi:").pack(side="left", padx=(0, 8))
        self.durum_filtresi = ctk.CTkSegmentedButton(
            filtre_bar,
            values=["Tumu", "Planlandi", "Tamamlandi", "Iptal"],
            command=lambda _v: self.yenile(),
        )
        self.durum_filtresi.set("Tumu")
        self.durum_filtresi.pack(side="left")

        self.tablo = VeriTablosu(
            sag,
            sutunlar=[
                ("randevu_id", "ID", 45),
                ("tarih_saat", "Tarih / Saat", 125),
                ("hayvan_adi", "Evcil Hayvan", 100),
                ("veteriner_adi", "Veteriner", 120),
                ("sikayet", "Sikayet", 145),
                ("tani", "Tani", 125),
                ("ucret", "Ucret (TL)", 80),
                ("durum", "Durum", 85),
            ],
            secim_callback=self._randevu_secildi,
        )
        self.tablo.grid(row=1, column=0, sticky="nsew")

    def _secimleri_doldur(self) -> None:
        # Hayvanlar
        self._hayvan_haritasi.clear()
        try:
            hayvanlar = self.db.hayvanlari_listele()
        except Exception:
            hayvanlar = []

        if not hayvanlar:
            self.hayvan_secim.configure(values=["Kayitli hayvan yok"])
            self.hayvan_secim.set("Kayitli hayvan yok")
        else:
            h_etiketler = []
            for h in hayvanlar:
                et = f"{h['hayvan_id']} - {h['ad']}"
                self._hayvan_haritasi[et] = h["hayvan_id"]
                h_etiketler.append(et)
            self.hayvan_secim.configure(values=h_etiketler)
            if self.hayvan_secim.get() not in self._hayvan_haritasi:
                self.hayvan_secim.set(h_etiketler[0])

        # Veterinerler
        self._vet_haritasi.clear()
        try:
            vetler = self.db.veterinerleri_listele()
        except Exception:
            vetler = []

        if not vetler:
            self.vet_secim.configure(values=["Kayitli veteriner yok"])
            self.vet_secim.set("Kayitli veteriner yok")
        else:
            v_etiketler = []
            for v in vetler:
                et = f"{v['veteriner_id']} - {v['ad']} {v['soyad']}"
                self._vet_haritasi[et] = v["veteriner_id"]
                v_etiketler.append(et)
            self.vet_secim.configure(values=v_etiketler)
            if self.vet_secim.get() not in self._vet_haritasi:
                self.vet_secim.set(v_etiketler[0])

    def _ucret_cevir(self) -> float:
        metin = self.r_ucret.get().strip().replace(",", ".")
        if not metin:
            return 0.0
        try:
            return float(metin)
        except ValueError as exc:
            raise ValueError("Ucret alani gecerli bir sayi olmalidir (orn. 750).") from exc

    def _secili_idler(self) -> tuple[int, int]:
        h_secim = self.hayvan_secim.get()
        v_secim = self.vet_secim.get()
        if h_secim not in self._hayvan_haritasi:
            raise ValueError("Lutfen gecerli bir evcil hayvan secin.")
        if v_secim not in self._vet_haritasi:
            raise ValueError("Lutfen gecerli bir veteriner secin.")
        return self._hayvan_haritasi[h_secim], self._vet_haritasi[v_secim]

    def _randevu_secildi(self, kayit: dict) -> None:
        self._secili_randevu_id = kayit.get("randevu_id")
        for etiket, hid in self._hayvan_haritasi.items():
            if hid == kayit.get("hayvan_id"):
                self.hayvan_secim.set(etiket)
                break
        for etiket, vid in self._vet_haritasi.items():
            if vid == kayit.get("veteriner_id"):
                self.vet_secim.set(etiket)
                break

        self._deger_yaz(self.r_tarih, kayit.get("tarih_saat", ""))
        self._deger_yaz(self.r_sikayet, kayit.get("sikayet", ""))
        self._deger_yaz(self.r_tani, kayit.get("tani", ""))
        self._deger_yaz(self.r_tedavi, kayit.get("tedavi", ""))
        self._deger_yaz(self.r_ucret, kayit.get("ucret", 0))
        if kayit.get("durum") in ("Planlandi", "Tamamlandi", "Iptal"):
            self.r_durum.set(kayit["durum"])

    def _form_temizle(self) -> None:
        self._secili_randevu_id = None
        for entry in (self.r_tarih, self.r_sikayet, self.r_tani, self.r_tedavi, self.r_ucret):
            entry.delete(0, "end")
        self.r_durum.set("Planlandi")
        self.tablo.secimi_temizle()

    def yenile(self) -> None:
        self._secimleri_doldur()
        try:
            kayitlar = self.db.randevulari_listele(self.durum_filtresi.get())
            self.tablo.yukle(kayitlar)
        except NotImplementedError:
            self.tablo.yukle([])
        except Exception as exc:
            hata_goster("Listeleme Hatasi", f"Randevular yuklenemedi:\n{exc}")

    def _randevu_ekle(self) -> None:
        try:
            hayvan_id, vet_id = self._secili_idler()
            randevu = MuayeneRandevusu(
                hayvan_id=hayvan_id,
                veteriner_id=vet_id,
                tarih_saat=self.r_tarih.get().strip(),
                sikayet=self.r_sikayet.get().strip(),
                tani=self.r_tani.get().strip(),
                tedavi=self.r_tedavi.get().strip(),
                ucret=self._ucret_cevir(),
                durum=self.r_durum.get(),
            )
            self.db.randevu_ekle(randevu)
            bilgi_goster("Basarili", "Muayene randevusu olusturuldu.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except Exception as exc:
            hata_goster("Hata", f"Randevu eklenirken hata olustu:\n{exc}")

    def _randevu_guncelle(self) -> None:
        if self._secili_randevu_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan guncellenecek randevuyu secin.")
            return
        try:
            hayvan_id, vet_id = self._secili_idler()
            randevu = MuayeneRandevusu(
                hayvan_id=hayvan_id,
                veteriner_id=vet_id,
                tarih_saat=self.r_tarih.get().strip(),
                sikayet=self.r_sikayet.get().strip(),
                tani=self.r_tani.get().strip(),
                tedavi=self.r_tedavi.get().strip(),
                ucret=self._ucret_cevir(),
                durum=self.r_durum.get(),
                randevu_id=self._secili_randevu_id,
            )
            self.db.randevu_guncelle(randevu)
            bilgi_goster("Basarili", "Randevu bilgileri guncellendi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except Exception as exc:
            hata_goster("Hata", f"Guncelleme hatasi:\n{exc}")

    def _randevu_sil(self) -> None:
        if self._secili_randevu_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan silinecek randevuyu secin.")
            return
        if not onay_sor("Silme Onayi", "Secili randevu kaydini silmek istiyor musunuz?"):
            return
        try:
            self.db.randevu_sil(self._secili_randevu_id)
            bilgi_goster("Basarili", "Randevu kaydi silindi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except Exception as exc:
            hata_goster("Silme Hatasi", f"Randevu silinemedi:\n{exc}")

    def _bildir(self) -> None:
        if self.veri_degisti_callback:
            self.veri_degisti_callback()

    @staticmethod
    def _alan_ekle(ebeveyn, etiket: str) -> ctk.CTkEntry:
        ctk.CTkLabel(ebeveyn, text=etiket, anchor="w").pack(fill="x", padx=10, pady=(6, 2))
        entry = ctk.CTkEntry(ebeveyn)
        entry.pack(fill="x", padx=10, pady=(0, 2))
        return entry

    @staticmethod
    def _deger_yaz(entry: ctk.CTkEntry, deger) -> None:
        entry.delete(0, "end")
        if deger is not None:
            entry.insert(0, str(deger))
