"""
Ortak CustomTkinter / Tkinter arayuz bilesenleri ve yardimci fonksiyonlar.
"""

from tkinter import messagebox, ttk
import customtkinter as ctk


def hata_goster(baslik: str, mesaj: str) -> None:
    messagebox.showerror(baslik, mesaj)


def bilgi_goster(baslik: str, mesaj: str) -> None:
    messagebox.showinfo(baslik, mesaj)


def onay_sor(baslik: str, mesaj: str) -> bool:
    return messagebox.askyesno(baslik, mesaj)


def ozellik_hazir_degil_uyar(hata: NotImplementedError) -> None:
    messagebox.showwarning(
        "Back-end Metodu Eksik",
        f"Bu islem icin ilgili OOP / VeriTabani metodu henuz tamamlanmamis:\n\n{hata}",
    )


class VeriTablosu(ctk.CTkFrame):
    """Kaydirma cubuklu, temaya uyumlu yeniden kullanilabilir tablo bileseni."""

    def __init__(
        self,
        master,
        sutunlar: list[tuple[str, str, int]],
        secim_callback=None,
        **kwargs,
    ):
        super().__init__(master, **kwargs)
        self.sutunlar = sutunlar
        self.secim_callback = secim_callback
        self._veriler: dict[str, dict] = {}

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        stil = ttk.Style()
        stil.theme_use("clam")
        stil.configure(
            "Vet.Treeview",
            background="#2b2b2b",
            foreground="#f2f2f2",
            fieldbackground="#2b2b2b",
            rowheight=28,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        stil.configure(
            "Vet.Treeview.Heading",
            background="#1f538d",
            foreground="#ffffff",
            relief="flat",
            font=("Segoe UI", 10, "bold"),
        )
        stil.map("Vet.Treeview", background=[("selected", "#144870")])

        sutun_idleri = [s[0] for s in sutunlar]
        self.tree = ttk.Treeview(
            self,
            columns=sutun_idleri,
            show="headings",
            style="Vet.Treeview",
            selectmode="browse",
        )

        for anahtar, baslik, genislik in sutunlar:
            self.tree.heading(anahtar, text=baslik)
            self.tree.column(anahtar, width=genislik, minwidth=60, anchor="w")

        y_scroll = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        x_scroll = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")

        self.tree.bind("<<TreeviewSelect>>", self._secim_degisti)

    def _secim_degisti(self, _event=None) -> None:
        if not self.secim_callback:
            return
        secili = self.secili_kayit()
        if secili is not None:
            self.secim_callback(secili)

    def yukle(self, kayitlar: list[dict]) -> None:
        """Tabloyu temizler ve verilen dict listesini doldurur."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        self._veriler.clear()

        for indeks, kayit in enumerate(kayitlar):
            degerler = [kayit.get(s[0], "") for s in self.sutunlar]
            iid = str(indeks)
            self.tree.insert("", "end", iid=iid, values=degerler)
            self._veriler[iid] = kayit

    def secili_kayit(self) -> dict | None:
        secim = self.tree.selection()
        if not secim:
            return None
        return self._veriler.get(secim[0])

    def secimi_temizle(self) -> None:
        for item in self.tree.selection():
            self.tree.selection_remove(item)
