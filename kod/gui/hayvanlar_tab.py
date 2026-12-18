"""
Evcil Hayvanlar yonetim ekrani (CRUD).
"""

import customtkinter as ctk

from models.hayvan import EvcilHayvan
from gui.widgets import (
    VeriTablosu,
    bilgi_goster,
    hata_goster,
    onay_sor,
    ozellik_hazir_degil_uyar,
)


class HayvanlarEkrani(ctk.CTkFrame):
    """Evcil hayvan ekleme, listeleme, guncelleme ve silme ekrani."""

    def __init__(self, master, db, veri_degisti_callback=None):
        super().__init__(master, fg_color="transparent")
        self.db = db
        self.veri_degisti_callback = veri_degisti_callback

        self._secili_hayvan_id: int | None = None
        self._sahip_haritasi: dict[str, int] = {}

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=0, minsize=320)
        self.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            self,
            text="Evcil Hayvan Kayitlari",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=(12, 8))

        # Sol form paneli
        form = ctk.CTkFrame(self)
        form.grid(row=1, column=0, sticky="nsew", padx=(16, 10), pady=(0, 16))

        ctk.CTkLabel(
            form, text="Evcil Hayvan Bilgileri", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", padx=14, pady=(14, 6))

        ctk.CTkLabel(form, text="Hasta Sahibi *", anchor="w").pack(fill="x", padx=14, pady=(4, 2))
        self.sahip_secim = ctk.CTkOptionMenu(form, values=["Kayitli sahip yok"])
        self.sahip_secim.pack(fill="x", padx=14, pady=(0, 4))

        self.h_ad = self._alan_ekle(form, "Hayvan Adi *")
        self.h_tur = self._alan_ekle(form, "Tur * (Kedi, Kopek, Kus...)")
        self.h_irk = self._alan_ekle(form, "Irk *")
        self.h_dogum = self._alan_ekle(form, "Dogum Tarihi * (YYYY-AA-GG)")

        ctk.CTkLabel(form, text="Cinsiyet *", anchor="w").pack(fill="x", padx=14, pady=(6, 2))
        self.h_cinsiyet = ctk.CTkOptionMenu(form, values=["Erkek", "Disi"])
        self.h_cinsiyet.pack(fill="x", padx=14, pady=(0, 4))

        self.h_kilo = self._alan_ekle(form, "Kilo (kg) *")

        btn1 = ctk.CTkFrame(form, fg_color="transparent")
        btn1.pack(fill="x", padx=14, pady=(14, 4))
        ctk.CTkButton(btn1, text="Ekle", command=self._hayvan_ekle).pack(
            side="left", expand=True, fill="x", padx=(0, 4)
        )
        ctk.CTkButton(
            btn1,
            text="Guncelle",
            fg_color="#d97706",
            hover_color="#b45309",
            command=self._hayvan_guncelle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        btn2 = ctk.CTkFrame(form, fg_color="transparent")
        btn2.pack(fill="x", padx=14, pady=4)
        ctk.CTkButton(
            btn2,
            text="Sil",
            fg_color="#dc2626",
            hover_color="#991b1b",
            command=self._hayvan_sil,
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

        arama_bar = ctk.CTkFrame(sag, fg_color="transparent")
        arama_bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        self.arama = ctk.CTkEntry(arama_bar, placeholder_text="Hayvan adi, tur, irk veya sahip ara...")
        self.arama.pack(side="left", fill="x", expand=True, padx=(0, 8))
        ctk.CTkButton(arama_bar, text="Ara", width=80, command=self.yenile).pack(
            side="left", padx=(0, 6)
        )
        ctk.CTkButton(
            arama_bar, text="Tumu", width=70, fg_color="#4b5563", command=self._arama_sifirla
        ).pack(side="left")

        self.tablo = VeriTablosu(
            sag,
            sutunlar=[
                ("hayvan_id", "ID", 45),
                ("ad", "Ad", 100),
                ("sahip_adi", "Hasta Sahibi", 140),
                ("tur", "Tur", 80),
                ("irk", "Irk", 120),
                ("dogum_tarihi", "Dogum Tarihi", 100),
                ("cinsiyet", "Cinsiyet", 75),
                ("kilo", "Kilo (kg)", 75),
            ],
            secim_callback=self._hayvan_secildi,
        )
        self.tablo.grid(row=1, column=0, sticky="nsew")

    def _sahipleri_doldur(self) -> None:
        self._sahip_haritasi.clear()
        try:
            sahipler = self.db.sahipleri_listele()
        except Exception:
            sahipler = []

        if not sahipler:
            self.sahip_secim.configure(values=["Kayitli sahip yok"])
            self.sahip_secim.set("Kayitli sahip yok")
            return

        etiketler = []
        for s in sahipler:
            etiket = f"{s['sahip_id']} - {s['ad']} {s['soyad']}"
            self._sahip_haritasi[etiket] = s["sahip_id"]
            etiketler.append(etiket)

        self.sahip_secim.configure(values=etiketler)
        if self.sahip_secim.get() not in self._sahip_haritasi:
            self.sahip_secim.set(etiketler[0])

    def _secili_sahip_id_al(self) -> int:
        secim = self.sahip_secim.get()
        if secim not in self._sahip_haritasi:
            raise ValueError("Lutfen once gecerli bir hasta sahibi secin.")
        return self._sahip_haritasi[secim]

    def _kilo_cevir(self) -> float:
        metin = self.h_kilo.get().strip().replace(",", ".")
        if not metin:
            raise ValueError("Kilo alani bos birakilamaz.")
        try:
            return float(metin)
        except ValueError as exc:
            raise ValueError("Kilo gecerli bir sayi olmalidir (orn. 4.5).") from exc

    def _hayvan_secildi(self, kayit: dict) -> None:
        self._secili_hayvan_id = kayit.get("hayvan_id")
        sahip_id = kayit.get("sahip_id")
        for etiket, sid in self._sahip_haritasi.items():
            if sid == sahip_id:
                self.sahip_secim.set(etiket)
                break
        self._deger_yaz(self.h_ad, kayit.get("ad", ""))
        self._deger_yaz(self.h_tur, kayit.get("tur", ""))
        self._deger_yaz(self.h_irk, kayit.get("irk", ""))
        self._deger_yaz(self.h_dogum, kayit.get("dogum_tarihi", ""))
        if kayit.get("cinsiyet") in ("Erkek", "Disi"):
            self.h_cinsiyet.set(kayit["cinsiyet"])
        self._deger_yaz(self.h_kilo, kayit.get("kilo", ""))

    def _form_temizle(self) -> None:
        self._secili_hayvan_id = None
        for entry in (self.h_ad, self.h_tur, self.h_irk, self.h_dogum, self.h_kilo):
            entry.delete(0, "end")
        self.tablo.secimi_temizle()

    def _arama_sifirla(self) -> None:
        self.arama.delete(0, "end")
        self.yenile()

    def yenile(self) -> None:
        self._sahipleri_doldur()
        try:
            kayitlar = self.db.hayvanlari_listele(self.arama.get().strip())
            self.tablo.yukle(kayitlar)
        except NotImplementedError:
            self.tablo.yukle([])
        except Exception as exc:
            hata_goster("Listeleme Hatasi", f"Evcil hayvanlar yuklenemedi:\n{exc}")

    def _hayvan_ekle(self) -> None:
        try:
            hayvan = EvcilHayvan(
                sahip_id=self._secili_sahip_id_al(),
                ad=self.h_ad.get().strip(),
                tur=self.h_tur.get().strip(),
                irk=self.h_irk.get().strip(),
                dogum_tarihi=self.h_dogum.get().strip(),
                cinsiyet=self.h_cinsiyet.get(),
                kilo=self._kilo_cevir(),
            )
            self.db.hayvan_ekle(hayvan)
            bilgi_goster("Basarili", "Evcil hayvan kaydi eklendi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except Exception as exc:
            hata_goster("Hata", f"Hayvan eklenirken hata olustu:\n{exc}")

    def _hayvan_guncelle(self) -> None:
        if self._secili_hayvan_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan guncellenecek hayvani secin.")
            return
        try:
            hayvan = EvcilHayvan(
                sahip_id=self._secili_sahip_id_al(),
                ad=self.h_ad.get().strip(),
                tur=self.h_tur.get().strip(),
                irk=self.h_irk.get().strip(),
                dogum_tarihi=self.h_dogum.get().strip(),
                cinsiyet=self.h_cinsiyet.get(),
                kilo=self._kilo_cevir(),
                hayvan_id=self._secili_hayvan_id,
            )
            self.db.hayvan_guncelle(hayvan)
            bilgi_goster("Basarili", "Evcil hayvan bilgileri guncellendi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except Exception as exc:
            hata_goster("Hata", f"Guncelleme hatasi:\n{exc}")

    def _hayvan_sil(self) -> None:
        if self._secili_hayvan_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan silinecek hayvani secin.")
            return
        if not onay_sor(
            "Silme Onayi",
            "Secili hayvani ve ona ait asi/randevu gecmisini silmek istiyor musunuz?",
        ):
            return
        try:
            self.db.hayvan_sil(self._secili_hayvan_id)
            bilgi_goster("Basarili", "Evcil hayvan kaydi silindi.")
            self._form_temizle()
            self.yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except Exception as exc:
            hata_goster("Silme Hatasi", f"Kayit silinemedi:\n{exc}")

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
