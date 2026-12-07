"""Gelir / kâr hesapları (NumPy + Pandas)."""
import numpy as np
import pandas as pd

from models import TAMAMLANDI


def tamamlananlar(randevular):
    return [r for r in randevular if r.durum == TAMAMLANDI]


def genel_ozet(randevular):
    """Toplam gelir, toplam kâr, kâr yüzdesi ve NumPy ile ortalama ücret."""
    bitenler = tamamlananlar(randevular)
    if not bitenler:
        return None
    ucretler = np.array([r.ucret for r in bitenler])
    maliyetler = np.array([r.maliyet for r in bitenler])
    gelir = float(ucretler.sum())
    kar = float((ucretler - maliyetler).sum())
    return {
        "adet": len(bitenler),
        "gelir": gelir,
        "kar": kar,
        "kar_yuzdesi": kar / gelir * 100 if gelir else 0.0,
        "ortalama_ucret": float(np.mean(ucretler)),  # NumPy
    }


def hizmet_tablosu(randevular):
    """Hizmet türüne göre tamamlanan adet, gelir ve kâr (Pandas)."""
    bitenler = tamamlananlar(randevular)
    if not bitenler:
        return None
    df = pd.DataFrame([
        {"hizmet": r.hizmet, "ucret": r.ucret, "maliyet": r.maliyet} for r in bitenler
    ])
    tablo = df.groupby("hizmet").agg(
        tamamlanan=("ucret", "count"),
        gelir=("ucret", "sum"),
        maliyet=("maliyet", "sum"),
    )
    tablo["kar"] = tablo["gelir"] - tablo["maliyet"]
    tablo["kar_yuzdesi"] = (tablo["kar"] / tablo["gelir"] * 100).round(1)
    return tablo.drop(columns="maliyet").sort_values("gelir", ascending=False)
