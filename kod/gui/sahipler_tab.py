"""
Hasta Sahipleri ve Veterinerler yonetim ekrani (CRUD).
"""

import sqlite3
import customtkinter as ctk

from models.kisi import HastaSahibi, Veteriner
from gui.widgets import (
    VeriTablosu,
    bilgi_goster,
    hata_goster,
    onay_sor,
    ozellik_hazir_degil_uyar,
)


class SahiplerVeVeterinerlerEkrani(ctk.CTkFrame):
    """Hasta Sahipleri ve Veterinerler icin iki sekmeli CRUD ekrani."""

    def __init__(self, master, db, veri_degisti_callback=None):
        super().__init__(master, fg_color="transparent")
        self.db = db
        self.veri_degisti_callback = veri_degisti_callback

        self._secili_sahip_id: int | None = None
        self._secili_vet_id: int | None = None

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self,
            text="Hasta Sahipleri ve Veteriner Yonetimi",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=16, pady=(12, 8))

        self.tabview = ctk.CTkTabview(self)
        self.tabview.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 16))

        self.tab_sahipler = self.tabview.add("Hasta Sahipleri")
        self.tab_veterinerler = self.tabview.add("Veterinerler")

        self._sahipler_sekmesini_kur()
        self._veterinerler_sekmesini_kur()

    # ==================================================================
    # HASTA SAHIPLERI SEKMESI
    # ==================================================================
    def _sahipler_sekmesini_kur(self) -> None:
        tab = self.tab_sahipler
        tab.grid_columnconfigure(0, weight=0, minsize=310)
        tab.grid_columnconfigure(1, weight=1)
        tab.grid_rowconfigure(0, weight=1)

        # Sol form paneli
        form = ctk.CTkFrame(tab)
        form.grid(row=0, column=0, sticky="nsew", padx=(4, 10), pady=4)

        ctk.CTkLabel(
            form, text="Hasta Sahibi Bilgileri", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", padx=14, pady=(14, 8))

        self.s_ad = self._alan_ekle(form, "Ad *")
        self.s_soyad = self._alan_ekle(form, "Soyad *")
        self.s_telefon = self._alan_ekle(form, "Telefon * (orn. 05321112233)")
        self.s_eposta = self._alan_ekle(form, "E-posta")
        self.s_adres = self._alan_ekle(form, "Adres *")

        btn_satir1 = ctk.CTkFrame(form, fg_color="transparent")
        btn_satir1.pack(fill="x", padx=14, pady=(14, 4))
        ctk.CTkButton(btn_satir1, text="Ekle", command=self._sahip_ekle).pack(
            side="left", expand=True, fill="x", padx=(0, 4)
        )
        ctk.CTkButton(
            btn_satir1,
            text="Guncelle",
            fg_color="#d97706",
            hover_color="#b45309",
            command=self._sahip_guncelle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        btn_satir2 = ctk.CTkFrame(form, fg_color="transparent")
        btn_satir2.pack(fill="x", padx=14, pady=4)
        ctk.CTkButton(
            btn_satir2,
            text="Sil",
            fg_color="#dc2626",
            hover_color="#991b1b",
            command=self._sahip_sil,
        ).pack(side="left", expand=True, fill="x", padx=(0, 4))
        ctk.CTkButton(
            btn_satir2,
            text="Temizle",
            fg_color="#4b5563",
            hover_color="#374151",
            command=self._sahip_form_temizle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        # Sag liste paneli
        sag = ctk.CTkFrame(tab, fg_color="transparent")
        sag.grid(row=0, column=1, sticky="nsew", padx=(0, 4), pady=4)
        sag.grid_rowconfigure(1, weight=1)
        sag.grid_columnconfigure(0, weight=1)

        arama_bar = ctk.CTkFrame(sag, fg_color="transparent")
        arama_bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        self.s_arama = ctk.CTkEntry(arama_bar, placeholder_text="Ad, soyad veya telefon ara...")
        self.s_arama.pack(side="left", fill="x", expand=True, padx=(0, 8))
        ctk.CTkButton(arama_bar, text="Ara", width=80, command=self.sahipleri_yenile).pack(
            side="left", padx=(0, 6)
        )
        ctk.CTkButton(
            arama_bar, text="Tumu", width=70, fg_color="#4b5563", command=self._sahip_arama_sifirla
        ).pack(side="left")

        self.sahip_tablosu = VeriTablosu(
            sag,
            sutunlar=[
                ("sahip_id", "ID", 45),
                ("ad", "Ad", 100),
                ("soyad", "Soyad", 100),
                ("telefon", "Telefon", 115),
                ("eposta", "E-posta", 150),
                ("adres", "Adres", 180),
            ],
            secim_callback=self._sahip_secildi,
        )
        self.sahip_tablosu.grid(row=1, column=0, sticky="nsew")

    def _sahip_secildi(self, kayit: dict) -> None:
        self._secili_sahip_id = kayit.get("sahip_id")
        self._deger_yaz(self.s_ad, kayit.get("ad", ""))
        self._deger_yaz(self.s_soyad, kayit.get("soyad", ""))
        self._deger_yaz(self.s_telefon, kayit.get("telefon", ""))
        self._deger_yaz(self.s_eposta, kayit.get("eposta", ""))
        self._deger_yaz(self.s_adres, kayit.get("adres", ""))

    def _sahip_form_temizle(self) -> None:
        self._secili_sahip_id = None
        for entry in (self.s_ad, self.s_soyad, self.s_telefon, self.s_eposta, self.s_adres):
            entry.delete(0, "end")
        self.sahip_tablosu.secimi_temizle()

    def _sahip_arama_sifirla(self) -> None:
        self.s_arama.delete(0, "end")
        self.sahipleri_yenile()

    def sahipleri_yenile(self) -> None:
        try:
            kayitlar = self.db.sahipleri_listele(self.s_arama.get().strip())
            self.sahip_tablosu.yukle(kayitlar)
        except NotImplementedError:
            self.sahip_tablosu.yukle([])
        except Exception as exc:
            hata_goster("Listeleme Hatasi", f"Hasta sahipleri yuklenemedi:\n{exc}")

    def _sahip_ekle(self) -> None:
        try:
            sahip = HastaSahibi(
                ad=self.s_ad.get().strip(),
                soyad=self.s_soyad.get().strip(),
                telefon=self.s_telefon.get().strip(),
                adres=self.s_adres.get().strip(),
                eposta=self.s_eposta.get().strip(),
            )
            self.db.sahip_ekle(sahip)
            bilgi_goster("Basarili", "Hasta sahibi basariyla eklendi.")
            self._sahip_form_temizle()
            self.sahipleri_yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except sqlite3.IntegrityError:
            hata_goster("Kayit Hatasi", "Bu telefon numarasi zaten kayitli.")
        except Exception as exc:
            hata_goster("Hata", f"Kayit eklenirken hata olustu:\n{exc}")

    def _sahip_guncelle(self) -> None:
        if self._secili_sahip_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan guncellenecek hasta sahibini secin.")
            return
        try:
            sahip = HastaSahibi(
                ad=self.s_ad.get().strip(),
                soyad=self.s_soyad.get().strip(),
                telefon=self.s_telefon.get().strip(),
                adres=self.s_adres.get().strip(),
                eposta=self.s_eposta.get().strip(),
                sahip_id=self._secili_sahip_id,
            )
            self.db.sahip_guncelle(sahip)
            bilgi_goster("Basarili", "Hasta sahibi bilgileri guncellendi.")
            self._sahip_form_temizle()
            self.sahipleri_yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except sqlite3.IntegrityError:
            hata_goster("Kayit Hatasi", "Bu telefon numarasi baska bir kayitta kullaniliyor.")
        except Exception as exc:
            hata_goster("Hata", f"Guncelleme sirasinda hata olustu:\n{exc}")

    def _sahip_sil(self) -> None:
        if self._secili_sahip_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan silinecek hasta sahibini secin.")
            return
        if not onay_sor(
            "Silme Onayi",
            "Secili hasta sahibini ve ona bagli evcil hayvan kayitlarini silmek istiyor musunuz?",
        ):
            return
        try:
            self.db.sahip_sil(self._secili_sahip_id)
            bilgi_goster("Basarili", "Hasta sahibi silindi.")
            self._sahip_form_temizle()
            self.sahipleri_yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except Exception as exc:
            hata_goster("Silme Hatasi", f"Kayit silinemedi:\n{exc}")

    # ==================================================================
    # VETERINERLER SEKMESI
    # ==================================================================
    def _veterinerler_sekmesini_kur(self) -> None:
        tab = self.tab_veterinerler
        tab.grid_columnconfigure(0, weight=0, minsize=310)
        tab.grid_columnconfigure(1, weight=1)
        tab.grid_rowconfigure(0, weight=1)

        form = ctk.CTkFrame(tab)
        form.grid(row=0, column=0, sticky="nsew", padx=(4, 10), pady=4)

        ctk.CTkLabel(
            form, text="Veteriner Bilgileri", font=ctk.CTkFont(size=15, weight="bold")
        ).pack(anchor="w", padx=14, pady=(14, 8))

        self.v_ad = self._alan_ekle(form, "Ad *")
        self.v_soyad = self._alan_ekle(form, "Soyad *")
        self.v_telefon = self._alan_ekle(form, "Telefon *")
        self.v_eposta = self._alan_ekle(form, "E-posta")
        self.v_uzmanlik = self._alan_ekle(form, "Uzmanlik Alani *")
        self.v_diploma = self._alan_ekle(form, "Diploma No *")

        btn_satir1 = ctk.CTkFrame(form, fg_color="transparent")
        btn_satir1.pack(fill="x", padx=14, pady=(14, 4))
        ctk.CTkButton(btn_satir1, text="Ekle", command=self._vet_ekle).pack(
            side="left", expand=True, fill="x", padx=(0, 4)
        )
        ctk.CTkButton(
            btn_satir1,
            text="Guncelle",
            fg_color="#d97706",
            hover_color="#b45309",
            command=self._vet_guncelle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        btn_satir2 = ctk.CTkFrame(form, fg_color="transparent")
        btn_satir2.pack(fill="x", padx=14, pady=4)
        ctk.CTkButton(
            btn_satir2,
            text="Sil",
            fg_color="#dc2626",
            hover_color="#991b1b",
            command=self._vet_sil,
        ).pack(side="left", expand=True, fill="x", padx=(0, 4))
        ctk.CTkButton(
            btn_satir2,
            text="Temizle",
            fg_color="#4b5563",
            hover_color="#374151",
            command=self._vet_form_temizle,
        ).pack(side="left", expand=True, fill="x", padx=(4, 0))

        sag = ctk.CTkFrame(tab, fg_color="transparent")
        sag.grid(row=0, column=1, sticky="nsew", padx=(0, 4), pady=4)
        sag.grid_rowconfigure(1, weight=1)
        sag.grid_columnconfigure(0, weight=1)

        arama_bar = ctk.CTkFrame(sag, fg_color="transparent")
        arama_bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        self.v_arama = ctk.CTkEntry(arama_bar, placeholder_text="Veteriner adi veya uzmanlik ara...")
        self.v_arama.pack(side="left", fill="x", expand=True, padx=(0, 8))
        ctk.CTkButton(arama_bar, text="Ara", width=80, command=self.veterinerleri_yenile).pack(
            side="left", padx=(0, 6)
        )
        ctk.CTkButton(
            arama_bar, text="Tumu", width=70, fg_color="#4b5563", command=self._vet_arama_sifirla
        ).pack(side="left")

        self.vet_tablosu = VeriTablosu(
            sag,
            sutunlar=[
                ("veteriner_id", "ID", 45),
                ("ad", "Ad", 100),
                ("soyad", "Soyad", 100),
                ("telefon", "Telefon", 110),
                ("uzmanlik", "Uzmanlik", 130),
                ("diploma_no", "Diploma No", 120),
            ],
            secim_callback=self._vet_secildi,
        )
        self.vet_tablosu.grid(row=1, column=0, sticky="nsew")

    def _vet_secildi(self, kayit: dict) -> None:
        self._secili_vet_id = kayit.get("veteriner_id")
        self._deger_yaz(self.v_ad, kayit.get("ad", ""))
        self._deger_yaz(self.v_soyad, kayit.get("soyad", ""))
        self._deger_yaz(self.v_telefon, kayit.get("telefon", ""))
        self._deger_yaz(self.v_eposta, kayit.get("eposta", ""))
        self._deger_yaz(self.v_uzmanlik, kayit.get("uzmanlik", ""))
        self._deger_yaz(self.v_diploma, kayit.get("diploma_no", ""))

    def _vet_form_temizle(self) -> None:
        self._secili_vet_id = None
        for entry in (
            self.v_ad,
            self.v_soyad,
            self.v_telefon,
            self.v_eposta,
            self.v_uzmanlik,
            self.v_diploma,
        ):
            entry.delete(0, "end")
        self.vet_tablosu.secimi_temizle()

    def _vet_arama_sifirla(self) -> None:
        self.v_arama.delete(0, "end")
        self.veterinerleri_yenile()

    def veterinerleri_yenile(self) -> None:
        try:
            kayitlar = self.db.veterinerleri_listele(self.v_arama.get().strip())
            self.vet_tablosu.yukle(kayitlar)
        except NotImplementedError:
            self.vet_tablosu.yukle([])
        except Exception as exc:
            hata_goster("Listeleme Hatasi", f"Veterinerler yuklenemedi:\n{exc}")

    def _vet_ekle(self) -> None:
        try:
            vet = Veteriner(
                ad=self.v_ad.get().strip(),
                soyad=self.v_soyad.get().strip(),
                telefon=self.v_telefon.get().strip(),
                uzmanlik=self.v_uzmanlik.get().strip(),
                diploma_no=self.v_diploma.get().strip(),
                eposta=self.v_eposta.get().strip(),
            )
            self.db.veteriner_ekle(vet)
            bilgi_goster("Basarili", "Veteriner basariyla eklendi.")
            self._vet_form_temizle()
            self.veterinerleri_yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except sqlite3.IntegrityError:
            hata_goster("Kayit Hatasi", "Telefon veya diploma numarasi zaten kayitli.")
        except Exception as exc:
            hata_goster("Hata", f"Veteriner eklenirken hata olustu:\n{exc}")

    def _vet_guncelle(self) -> None:
        if self._secili_vet_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan guncellenecek veterineri secin.")
            return
        try:
            vet = Veteriner(
                ad=self.v_ad.get().strip(),
                soyad=self.v_soyad.get().strip(),
                telefon=self.v_telefon.get().strip(),
                uzmanlik=self.v_uzmanlik.get().strip(),
                diploma_no=self.v_diploma.get().strip(),
                eposta=self.v_eposta.get().strip(),
                veteriner_id=self._secili_vet_id,
            )
            self.db.veteriner_guncelle(vet)
            bilgi_goster("Basarili", "Veteriner bilgileri guncellendi.")
            self._vet_form_temizle()
            self.veterinerleri_yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except ValueError as exc:
            hata_goster("Dogrulama Hatasi", str(exc))
        except sqlite3.IntegrityError:
            hata_goster("Kayit Hatasi", "Telefon veya diploma numarasi baska bir kayitta mevcut.")
        except Exception as exc:
            hata_goster("Hata", f"Guncelleme hatasi:\n{exc}")

    def _vet_sil(self) -> None:
        if self._secili_vet_id is None:
            hata_goster("Secim Gerekli", "Lutfen tablodan silinecek veterineri secin.")
            return
        if not onay_sor("Silme Onayi", "Secili veterineri silmek istiyor musunuz?"):
            return
        try:
            self.db.veteriner_sil(self._secili_vet_id)
            bilgi_goster("Basarili", "Veteriner silindi.")
            self._vet_form_temizle()
            self.veterinerleri_yenile()
            self._bildir()
        except NotImplementedError as exc:
            ozellik_hazir_degil_uyar(exc)
        except sqlite3.IntegrityError:
            hata_goster(
                "Silme Engellendi",
                "Bu veterinere bagli randevu kayitlari oldugu icin silinemez.",
            )
        except Exception as exc:
            hata_goster("Silme Hatasi", f"Veteriner silinemedi:\n{exc}")

    # ==================================================================
    # YARDIMCILAR
    # ==================================================================
    def yenile(self) -> None:
        self.sahipleri_yenile()
        self.veterinerleri_yenile()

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
