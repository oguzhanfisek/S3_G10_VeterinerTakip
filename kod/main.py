"""
MBP 207 Donem Sonu Projesi - Veteriner Klinik ve Asi Takip Sistemi
Grup: S3_G10 (Oguzhan Fisek, Tugra Ege Ses)

Uygulama giris noktasi: PyCharm'da bu dosya (main.py) calistirilir.
"""

from gui.app import VeterinerApp


def main() -> None:
    uygulama = VeterinerApp()
    uygulama.mainloop()


if __name__ == "__main__":
    main()
