"""
Asi Takvimi yonetim ekrani (CRUD).
"""

import customtkinter as ctk

from models.asi import AsiKaydi
from gui.widgets import (
    VeriTablosu,
    bilgi_goster,
    hata_goster,
    onay_sor,
    ozellik_hazir_degil_uyar,
)


class AsilarEkrani(ctk.CTkFrame):
    """Asi kaydi ekleme, listeleme, filtreleme, guncelleme ve silme ekrani."""

    def __init__(self, master, db, veri_degisti_callback=None):
        super().__init__(master, fg_color="transparent")
        self.db = db
        self.veri_degisti_callback = veri_degisti_callback

        self._secili_asi_id: int | None = None
        self._hayvan_haritasi: dict[str, int] = {}

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=0, minsize=320)
        self.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            self,
            text="Asi Takvimi ve Kayitlari",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=(12, 8))

        # Sol form paneli
        form = ctk.CTkFrame(self)
        form.grid(row=1, column=0, sticky="nsew", padx=(16, 10), pady=(0, 16))

        ctk.CTkLabel(
            form, text="Asi Kaydi Bilgileri", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", padx=14, pady=(14, 6))

        ctk.CTkLabel(form, text="Evcil Hayvan *", anchor="w").pack(fill="x", padx=14, pady=(4, 2))
        self.hayvan_secim = ctk.CTkOptionMenu(form, values=["Kayitli hayvan yok"])
        self.hayvan_secim.pack(fill="x", padx=14, pady=(0, 4))

        self.a_adi = self._alan_ekle(form, "Asi Adi * (orn. Kuduz Asisi)")
        self.a_uygulama = self._alan_ekle(form, "Uygulama Tarihi * (YYYY-AA-GG)")
        self.a_sonraki = self._alan_ekle(form, "Sonraki Doz Tarihi (YYYY-AA-GG)")

        ctk.CTkLabel(form, text="Durum *", anchor="w").pack(fill="x", padx=14, pady=(6, 2))
        self.a_durum = ctk.CTkOptionMenu(form, values=["Planlandi", "Yapildi", "Gecikti"])
        self.a_durum.pack(fill="x", padx=14, pady=(0, 4))

        self.a_notlar = self._alan_ekle(form, "Notlar")

        btn1 = ctk.CTkFrame(form, fg_color="transparent")
        btn1.pack(fill="x", padx=14, pady=(14, 4))
        ctk.CTkButton(btn1, text="Ekle", command=self._asi_ekle).pack(
            side="left", expand=True, fill="x", padx=(0, 4)
        )
        ctk.CTkButton(
            btn1,
            text="Guncelle",
            fg_color="#d97706",
            hover_color="#b45309",
            command=self._asi_guncelle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        btn2 = ctk.CTkFrame(form, fg_color="transparent")
        btn2.pack(fill="x", padx=14, pady=4)
        ctk.CTkButton(
            btn2,
            text="Sil",
            fg_color="#dc2626",
            hover_color="#991b1b",
            command=self._asi_sil,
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
            values=["Tumu", "Planlandi", "Yapildi", "Gecikti"],
            command=lambda _v: self.yenile(),
        )
        self.durum_filtresi.set("Tumu")
        self.durum_filtresi.pack(side="left")

        self.tablo = VeriTablosu(
            sag,
            sutunlar=[
                ("asi_id", "ID", 45),
                ("hayvan_adi", "Evcil Hayvan", 105),
                ("sahip_adi", "Sahibi", 125),
                ("asi_adi", "Asi Adi", 130),
                ("uygulama_tarihi", "Uygulama", 95),
                ("sonraki_tarih", "Sonraki Doz", 95),
                ("durum", "Durum", 85),
                ("notlar", "Notlar", 140),
            ],
            secim_callback=self._asi_secildi,
        )
        self.tablo.grid(row=1, column=0, sticky="nsew")

    def _hayvanlari_doldur(self) -> None:
        self._hayvan_haritasi.clear()
        try:
            hayvanlar = self.db.hayvanlari_listele()
        except Exception:
            hayvanlar = []

        if not hayvanlar:
            self.hayvan_secim.configure(values=["Kayitli hayvan yok"])
            self.hayvan_secim.set("Kayitli hayvan yok")
            return

        etiketler = []
        for h in hayvanlar:
            etiket = f"{h['hayvan_id']} - {h['ad']} ({h.get('sahip_adi', '')})"
            self._hayvan_haritasi[etiket] = h["hayvan_id"]
            etiketler.append(etiket)

        self.hayvan_secim.configure(values=etiketler)
        if self.hayvan_secim.get() not in self._hayvan_haritasi:
            self.hayvan_secim.set(etiketler[0])

    def _secili_hayvan_id_al(self) -> int:
        secim = self.hayvan_secim.get()
        if secim not in self._hayvan_haritasi:
            raise ValueError("Lutfen once gecerli bir evcil hayvan secin.")
        return self._hayvan_haritasi[secim]

    def _asi_secildi(self, kayit: dict) -> None:
        self._secili_asi_id = kayit.get("asi_id")
        hid = kayit.get("hayvan_id")
        for etiket, val in self._hayvan_haritasi.items():
            if val == hid:
                self.hayvan_secim.set(etiket)
                break
        self._deger_yaz(self.a_adi, kayit.get("asi_adi", ""))
        self._deger_yaz(self.a_uygulama, kayit.get("uygulama_tarihi", ""))
        self._deger_yaz(self.a_sonraki, kayit.get("sonraki_tarih", ""))
        if kayit.get("durum") in ("Planlandi", "Yapildi", "Gecikti"):
            self.a_durum.set(kayit["durum"])
        self._deger_yaz(self.a_notlar, kayit.get("notlar", ""))

    def _form_temizle(self) -> None:
        self._secili_asi_id = None
        for entry in (self.a_adi, self.a_uygulama, self.a_sonraki, self.a_notlar):
            entry.delete(0, "end")
        self.a_durum.set("Planlandi")
        self.tablo.secimi_temizle()

    def yenile(self) -> None:
        self._hayvanlari_doldur()
        try:
            kayitlar = self.db.asilari_listele(self.durum_filtresi.get())
            self.tablo.yukle(kayitlar)
        except NotImplementedError:
            self.tablo.yukle([])
        except Exception as exc:
            hata_goster("Listeleme Hatasi", f"Asi kayitlari yuklenemedi:\n{exc}")

    def _asi_ekle(self) -> None:
        try:
            asi = AsiKaydi(
                hayvan_id=self._secili_hayvan_id_al(),
                asi_adi=self.a_adi.get().strip(),
                uygulama_tarihi=self.a_uygulama.get().strip(),
                sonraki_tarih=self.a_sonraki.get().strip(),
                durum=self.a_durum.get(),
                notlar=self.a_notlar.get().strip(),
            )
            self.db.asi_ekle(asi)
            bilgi_goster("Basarili", "Asi kaydi eklendi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except Exception as exc:
            hata_goster("Hata", f"Asi eklenirken hata olustu:\n{exc}")

    def _asi_guncelle(self) -> None:
        if self._secili_asi_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan guncellenecek asi kaydini secin.")
            return
        try:
            asi = AsiKaydi(
                hayvan_id=self._secili_hayvan_id_al(),
                asi_adi=self.a_adi.get().strip(),
                uygulama_tarihi=self.a_uygulama.get().strip(),
                sonraki_tarih=self.a_sonraki.get().strip(),
                durum=self.a_durum.get(),
                notlar=self.a_notlar.get().strip(),
                asi_id=self._secili_asi_id,
            )
            self.db.asi_guncelle(asi)
            bilgi_goster("Basarili", "Asi kaydi guncellendi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except Exception as exc:
            hata_goster("Hata", f"Guncelleme hatasi:\n{exc}")

    def _asi_sil(self) -> None:
        if self._secili_asi_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan silinecek asi kaydini secin.")
            return
        if not onay_sor("Silme Onayi", "Secili asi kaydini silmek istiyor musunuz?"):
            return
        try:
            self.db.asi_sil(self._secili_asi_id)
            bilgi_goster("Basarili", "Asi kaydi silindi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except Exception as exc:
            hata_goster("Silme Hatasi", f"Asi kaydi silinemedi:\n{exc}")

    def _bildir(self) -> None:
        if self.veri_degisti_callback:
            self.veri_degisti_callback()

    @staticmethod
    def _alan_ekle(ebeveyn, etiket: str) -> ctk.CTkEntry:
        ctk.CTkLabel(ebeveyn, text=etiket, anchor="w").pack(fill="x", padx=14, pady=(6, 2))
        entry = ctk.CTkEntry(ebeveyn)
        entry.pack(fill="x", padx=14, pady=(0, 2))
        return entry

    @staticmethod
    def _deger_yaz(entry: ctk.CTkEntry, deger) -> None:
        entry.delete(0, "end")
        if deger is not None:
            entry.insert(0, str(deger))
