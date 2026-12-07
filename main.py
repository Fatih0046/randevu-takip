"""Sağlıklı Yaşam Kompleksi - Randevu Takip Sistemi (terminal uygulaması)."""
from datetime import datetime

import analiz
import depolama
from models import AKTIF, HIZMETLER, Randevu, VipRandevu

CALISMA_BASLANGIC, CALISMA_BITIS = 9, 20  # son randevu 20:00'de başlar


# ---------- Yardımcı fonksiyonlar ----------
def turkce_kucult(metin):
    """Türkçe harflere uygun küçük harfe çevirme (İ/I sorunu için)."""
    return metin.replace("İ", "i").replace("I", "ı").lower()


def tarih_dogrula(metin):
    """'YYYY-MM-DD' biçimini kontrol eder, geçersizse ValueError fırlatır."""
    return datetime.strptime(metin.strip(), "%Y-%m-%d").strftime("%Y-%m-%d")


def saat_dogrula(metin):
    """'HH:00' biçimini ve çalışma saatlerini kontrol eder."""
    metin = metin.strip()
    if ":" not in metin:
        metin += ":00"
    saat = datetime.strptime(metin, "%H:%M")
    if saat.minute != 0:
        raise ValueError("Randevular tam saatlerde başlar (örn. 14:00).")
    if not CALISMA_BASLANGIC <= saat.hour <= CALISMA_BITIS:
        raise ValueError(f"Çalışma saatleri {CALISMA_BASLANGIC:02d}:00 - {CALISMA_BITIS:02d}:00 arasıdır.")
    return saat.strftime("%H:%M")


def cakisma_var_mi(randevular, tarih, saat):
    """Aynı gün ve saatte başka bir AKTİF randevu var mı?"""
    return any(r.aktif_mi() and r.tarih == tarih and r.saat == saat for r in randevular)


def yeni_id(randevular):
    return max((r.id for r in randevular), default=0) + 1


def id_sor(mesaj):
    try:
        return int(input(mesaj).strip())
    except ValueError:
        print("Uyarı: Lütfen geçerli bir sayı girin.")
        return None


def bul(randevular, id):
    return next((r for r in randevular if r.id == id), None)


# ---------- Menü işlemleri ----------
def randevu_ekle(randevular):
    musteri = input("Müşteri adı: ").strip()
    if not musteri:
        print("Uyarı: Müşteri adı boş olamaz.")
        return
    try:
        tarih = tarih_dogrula(input("Tarih (YYYY-MM-DD): "))
        saat = saat_dogrula(input("Saat (örn. 14:00): "))
    except ValueError as hata:
        print(f"Uyarı: Geçersiz giriş -> {hata}")
        return
    if cakisma_var_mi(randevular, tarih, saat):
        print("Uyarı: Bu gün ve saatte zaten aktif bir randevu var!")
        return

    hizmet_adlari = list(HIZMETLER)
    print("Hizmetler:")
    for i, ad in enumerate(hizmet_adlari, 1):
        print(f"  {i}) {ad} - {HIZMETLER[ad]['ucret']} TL")
    try:
        hizmet = hizmet_adlari[int(input("Hizmet numarası: ")) - 1]
    except (ValueError, IndexError):
        print("Uyarı: Geçersiz hizmet seçimi.")
        return

    vip = input("VIP müşteri mi? (e/h): ").strip().lower() == "e"
    sinif = VipRandevu if vip else Randevu
    r = sinif(yeni_id(randevular), musteri, tarih, saat, hizmet)
    randevular.append(r)
    depolama.kaydet(randevular)
    print(f"Randevu eklendi: {r}")


def randevulari_listele(randevular):
    if not randevular:
        print("Kayıtlı randevu yok.")
        return
    for r in sorted(randevular, key=lambda x: (x.tarih, x.saat)):
        print(r)


def randevu_ara(randevular):
    aranan = turkce_kucult(input("Aranacak müşteri adı: ").strip())
    if not aranan:
        print("Uyarı: Arama metni boş olamaz.")
        return
    bulunanlar = [r for r in randevular if aranan in turkce_kucult(r.musteri)]
    if not bulunanlar:
        print("Eşleşen randevu bulunamadı.")
    for r in bulunanlar:
        print(r)


def _durum_degistir(randevular, islem_adi, islem):
    id = id_sor(f"{islem_adi} edilecek randevu ID: ")
    if id is None:
        return
    r = bul(randevular, id)
    if r is None:
        print("Uyarı: Bu ID ile randevu bulunamadı.")
    elif not r.aktif_mi():
        print(f"Uyarı: Bu randevu zaten '{r.durum}' durumunda, işlem yapılamaz.")
    else:
        islem(r)
        depolama.kaydet(randevular)
        print(f"Randevu {islem_adi.lower()} edildi: {r}")


def randevu_iptal_et(randevular):
    _durum_degistir(randevular, "İptal", lambda r: r.iptal_et())


def randevu_tamamla(randevular):
    _durum_degistir(randevular, "Tamamla", lambda r: r.tamamla())


def gelir_kar_hesapla(randevular):
    ozet = analiz.genel_ozet(randevular)
    if ozet is None:
        print("Henüz tamamlanan hizmet yok.")
        return
    print("\n=== GENEL ÖZET ===")
    print(f"Tamamlanan hizmet sayısı : {ozet['adet']}")
    print(f"Toplam gelir             : {ozet['gelir']:.2f} TL")
    print(f"Toplam kâr               : {ozet['kar']:.2f} TL")
    print(f"Kâr yüzdesi              : %{ozet['kar_yuzdesi']:.1f}")
    print(f"Ortalama ücret (NumPy)   : {ozet['ortalama_ucret']:.2f} TL")
    print("\n=== HİZMET TÜRÜNE GÖRE (Pandas) ===")
    print(analiz.hizmet_tablosu(randevular).to_string())


MENU = """
===== RANDEVU TAKİP SİSTEMİ =====
1) Randevu ekle
2) Randevuları listele
3) Randevu ara
4) Randevu iptal et
5) Randevu tamamla
6) Gelir / kâr hesapla
0) Çıkış
"""


def main():
    randevular = depolama.yukle()
    islemler = {
        "1": randevu_ekle, "2": randevulari_listele, "3": randevu_ara,
        "4": randevu_iptal_et, "5": randevu_tamamla, "6": gelir_kar_hesapla,
    }
    while True:
        print(MENU)
        try:
            secim = input("Seçiminiz: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nÇıkılıyor...")
            break
        if secim == "0":
            print("Güle güle!")
            break
        islem = islemler.get(secim)
        if islem is None:
            print("Uyarı: Geçersiz seçim, 0-6 arası bir sayı girin.")
            continue
        try:
            islem(randevular)
        except Exception as hata:  # program hiçbir koşulda çökmesin
            print(f"Beklenmeyen hata: {hata}")


if __name__ == "__main__":
    main()
