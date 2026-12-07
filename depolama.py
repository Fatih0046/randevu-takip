"""JSON dosyasına kaydetme / dosyadan okuma."""
import json
import os

from models import Randevu

DOSYA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "randevular.json")


def yukle(dosya=DOSYA):
    """Randevuları dosyadan okur. Dosya yoksa/bozuksa boş liste döner."""
    try:
        with open(dosya, "r", encoding="utf-8") as f:
            veriler = json.load(f)
        return [Randevu.from_dict(v) for v in veriler]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, ValueError) as hata:
        print(f"Uyarı: Kayıt dosyası okunamadı ({hata}). Boş liste ile devam ediliyor.")
        return []


def kaydet(randevular, dosya=DOSYA):
    """Randevuları JSON dosyasına yazar."""
    try:
        with open(dosya, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in randevular], f, ensure_ascii=False, indent=2)
    except OSError as hata:
        print(f"Uyarı: Dosyaya kaydedilemedi: {hata}")
