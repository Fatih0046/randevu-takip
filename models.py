"""Randevu ve hizmet sınıfları (OOP + kalıtım)."""

# Hizmet türleri: ücret (müşteriden alınan) ve maliyet (işletmenin gideri), TL cinsinden
HIZMETLER = {
    "Masaj": {"ucret": 500, "maliyet": 200},
    "Sauna": {"ucret": 300, "maliyet": 100},
    "Yoga Dersi": {"ucret": 250, "maliyet": 80},
    "Pilates": {"ucret": 350, "maliyet": 120},
    "Cilt Bakımı": {"ucret": 600, "maliyet": 250},
    "Diyetisyen Görüşmesi": {"ucret": 400, "maliyet": 100},
    "Hamam": {"ucret": 450, "maliyet": 150},
}

AKTIF = "aktif"
TAMAMLANDI = "tamamlandi"
IPTAL = "iptal"


class Randevu:
    """Standart müşteri randevusu (temel sınıf)."""

    TIP = "standart"
    INDIRIM_ORANI = 0.0

    def __init__(self, id, musteri, tarih, saat, hizmet, durum=AKTIF):
        if hizmet not in HIZMETLER:
            raise ValueError(f"Geçersiz hizmet: {hizmet}")
        if durum not in (AKTIF, TAMAMLANDI, IPTAL):
            raise ValueError(f"Geçersiz durum: {durum}")
        self.id = id
        self.musteri = musteri
        self.tarih = tarih      # "YYYY-MM-DD"
        self.saat = saat        # "HH:00"
        self.hizmet = hizmet
        self.durum = durum

    @property
    def ucret(self):
        return HIZMETLER[self.hizmet]["ucret"] * (1 - self.INDIRIM_ORANI)

    @property
    def maliyet(self):
        return HIZMETLER[self.hizmet]["maliyet"]

    @property
    def kar(self):
        return self.ucret - self.maliyet

    def aktif_mi(self):
        return self.durum == AKTIF

    def iptal_et(self):
        self.durum = IPTAL

    def tamamla(self):
        self.durum = TAMAMLANDI

    def to_dict(self):
        return {
            "id": self.id,
            "musteri": self.musteri,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "tip": self.TIP,
            "durum": self.durum,
        }

    @staticmethod
    def from_dict(veri):
        """Sözlükten doğru alt sınıfı seçerek nesne üretir."""
        sinif = VipRandevu if veri.get("tip") == "vip" else Randevu
        return sinif(
            veri["id"], veri["musteri"], veri["tarih"],
            veri["saat"], veri["hizmet"], veri.get("durum", AKTIF),
        )

    def __str__(self):
        return (f"#{self.id:<3} {self.tarih} {self.saat}  {self.musteri:<18} "
                f"{self.hizmet:<22} {self.ucret:>7.2f} TL  [{self.TIP}] ({self.durum})")


class VipRandevu(Randevu):
    """VIP müşteri randevusu: %20 indirimli ücret (kalıtım)."""

    TIP = "vip"
    INDIRIM_ORANI = 0.20
