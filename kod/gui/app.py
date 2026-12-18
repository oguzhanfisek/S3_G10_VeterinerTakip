"""
Ana uygulama penceresi, yan menu navigasyonu ve Genel Bakis (Dashboard) ekrani.
"""

import customtkinter as ctk

from veritabani import VeriTabani
from gui.sahipler_tab import SahiplerVeVeterinerlerEkrani
from gui.hayvanlar_tab import HayvanlarEkrani
from gui.asilar_tab import AsilarEkrani
from gui.randevular_tab import RandevularEkrani
from gui.widgets import VeriTablosu


class DashboardEkrani(ctk.CTkFrame):
    """Klinik ozet kartlari ve bekleyen asi / randevu listesi."""

    def __init__(self, master, db: VeriTabani):
        super().__init__(master, fg_color="transparent")
        self.db = db

        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure(3, weight=1)

        ust = ctk.CTkFrame(self, fg_color="transparent")
        ust.grid(row=0, column=0, columnspan=4, sticky="ew", padx=16, pady=(12, 8))
        ctk.CTkLabel(
            ust,
            text="Klinik Genel Bakis",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).pack(side="left")
        ctk.CTkButton(ust, text="Yenile", width=90, command=self.yenile).pack(side="right")

        # 4 Ozet KPI Karti
        self.lbl_sahip = self._kart_olustur(0, "Hasta Sahipleri", "#1f538d")
        self.lbl_hayvan = self._kart_olustur(1, "Evcil Hayvanlar", "#0f766e")
        self.lbl_asi = self._kart_olustur(2, "Bekleyen Asilar", "#b45309")
        self.lbl_randevu = self._kart_olustur(3, "Planli Randevular", "#6d28d9")

        # Alt ozet tablolar
        ctk.CTkLabel(
            self,
            text="Yaklasan / Bekleyen Asilar",
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=2, column=0, columnspan=2, sticky="w", padx=16, pady=(14, 4))

        ctk.CTkLabel(
            self,
            text="Planli Muayene Randevulari",
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=2, column=2, columnspan=2, sticky="w", padx=16, pady=(14, 4))

        self.asi_ozet_tablo = VeriTablosu(
            self,
            sutunlar=[
                ("hayvan_adi", "Hayvan", 100),
                ("asi_adi", "Asi", 120),
                ("uygulama_tarihi", "Tarih", 95),
                ("durum", "Durum", 80),
            ],
        )
        self.asi_ozet_tablo.grid(row=3, column=0, columnspan=2, sticky="nsew", padx=(16, 8), pady=(0, 16))

        self.randevu_ozet_tablo = VeriTablosu(
            self,
            sutunlar=[
                ("tarih_saat", "Tarih/Saat", 120),
                ("hayvan_adi", "Hayvan", 95),
                ("veteriner_adi", "Veteriner", 110),
                ("sikayet", "Sikayet", 130),
            ],
        )
        self.randevu_ozet_tablo.grid(row=3, column=2, columnspan=2, sticky="nsew", padx=(8, 16), pady=(0, 16))

    def _kart_olustur(self, sutun: int, baslik: str, renk: str) -> ctk.CTkLabel:
        kart = ctk.CTkFrame(self, fg_color=renk, corner_radius=12)
        kart.grid(row=1, column=sutun, sticky="nsew", padx=10, pady=6)
        ctk.CTkLabel(
            kart,
            text=baslik,
            font=ctk.CTkFont(size=13),
            text_color="#e5e7eb",
        ).pack(anchor="w", padx=16, pady=(14, 2))
        deger = ctk.CTkLabel(
            kart,
            text="0",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="#ffffff",
        )
        deger.pack(anchor="w", padx=16, pady=(0, 14))
        return deger

    def yenile(self) -> None:
        try:
            ozet = self.db.ozet_istatistikler()
            self.lbl_sahip.configure(text=str(ozet.get("toplam_sahip", 0)))
            self.lbl_hayvan.configure(text=str(ozet.get("toplam_hayvan", 0)))
            self.lbl_asi.configure(text=str(ozet.get("bekleyen_asi", 0)))
            self.lbl_randevu.configure(text=str(ozet.get("bekleyen_randevu", 0)))
        except NotImplementedError:
            for lbl in (self.lbl_sahip, self.lbl_hayvan, self.lbl_asi, self.lbl_randevu):
                lbl.configure(text="-")
        except Exception:
            pass

        try:
            asilar = [
                asi for asi in self.db.asilari_listele()
                if asi["durum"] in ("Planlandi", "Gecikti")
            ]
            self.asi_ozet_tablo.yukle(asilar)
        except Exception:
            self.asi_ozet_tablo.yukle([])

        try:
            randevular = self.db.randevulari_listele("Planlandi")
            self.randevu_ozet_tablo.yukle(randevular)
        except Exception:
            self.randevu_ozet_tablo.yukle([])


class VeterinerApp(ctk.CTk):
    """Veteriner Klinik ve Asi Takip Sistemi ana masaustu uygulamasi."""

    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Veteriner Klinik ve Asi Takip Sistemi — S3 G10")
        self.geometry("1260x760")
        self.minsize(1050, 650)

        self.db = VeriTabani()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sol yan menu (Sidebar)
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(7, weight=1)

        ctk.CTkLabel(
            self.sidebar,
            text="VetTakip",
            font=ctk.CTkFont(size=24, weight="bold"),
        ).grid(row=0, column=0, padx=20, pady=(24, 2))

        ctk.CTkLabel(
            self.sidebar,
            text="Klinik & Asi Yonetimi\nMBP 207 • S3 G10",
            font=ctk.CTkFont(size=12),
            text_color="gray70",
        ).grid(row=1, column=0, padx=20, pady=(0, 20))

        self._menu_butonlari: dict[str, ctk.CTkButton] = {}
        menuler = [
            ("dashboard", "Genel Bakis"),
            ("sahipler", "Sahipler & Veterinerler"),
            ("hayvanlar", "Evcil Hayvanlar"),
            ("asilar", "Asi Takvimi"),
            ("randevular", "Muayene Randevulari"),
        ]
        for satir, (anahtar, metin) in enumerate(menuler, start=2):
            btn = ctk.CTkButton(
                self.sidebar,
                text=metin,
                height=40,
                anchor="w",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray75", "gray25"),
                command=lambda k=anahtar: self.ekran_goster(k),
            )
            btn.grid(row=satir, column=0, sticky="ew", padx=12, pady=4)
            self._menu_butonlari[anahtar] = btn

        # Tema degistirme anahtari
        ctk.CTkLabel(self.sidebar, text="Gorunum Modu:", anchor="w").grid(
            row=8, column=0, padx=20, pady=(10, 2), sticky="w"
        )
        self.tema_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=["Dark", "Light", "System"],
            command=lambda m: ctk.set_appearance_mode(m.lower()),
        )
        self.tema_menu.set("Dark")
        self.tema_menu.grid(row=9, column=0, padx=20, pady=(0, 20), sticky="ew")

        # Ana icerik alani
        self.icerik = ctk.CTkFrame(self, fg_color="transparent")
        self.icerik.grid(row=0, column=1, sticky="nsew")
        self.icerik.grid_rowconfigure(0, weight=1)
        self.icerik.grid_columnconfigure(0, weight=1)

        self.ekranlar = {
            "dashboard": DashboardEkrani(self.icerik, self.db),
            "sahipler": SahiplerVeVeterinerlerEkrani(
                self.icerik, self.db, self._tum_ekranlari_yenile
            ),
            "hayvanlar": HayvanlarEkrani(
                self.icerik, self.db, self._tum_ekranlari_yenile
            ),
            "asilar": AsilarEkrani(
                self.icerik, self.db, self._tum_ekranlari_yenile
            ),
            "randevular": RandevularEkrani(
                self.icerik, self.db, self._tum_ekranlari_yenile
            ),
        }

        self.ekran_goster("dashboard")

    def ekran_goster(self, anahtar: str) -> None:
        for k, ekran in self.ekranlar.items():
            if k == anahtar:
                ekran.grid(row=0, column=0, sticky="nsew")
                ekran.yenile()
            else:
                ekran.grid_forget()

        for k, btn in self._menu_butonlari.items():
            if k == anahtar:
                btn.configure(fg_color=("#1f538d", "#1f538d"), text_color="#ffffff")
            else:
                btn.configure(fg_color="transparent", text_color=("gray10", "gray90"))

    def _tum_ekranlari_yenile(self) -> None:
        self.ekranlar["dashboard"].yenile()
