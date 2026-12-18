"""
Model siniflari paketi.
Her grup uyesi kendi sorumlulugundaki OOP siniflarini ilgili dosyada yazar.
"""

from .kisi import Kisi, HastaSahibi, Veteriner
from .hayvan import EvcilHayvan
from .asi import AsiKaydi
from .randevu import MuayeneRandevusu

__all__ = [
    "Kisi",
    "HastaSahibi",
    "Veteriner",
    "EvcilHayvan",
    "AsiKaydi",
    "MuayeneRandevusu",
]
