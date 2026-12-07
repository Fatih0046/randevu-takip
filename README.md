# Sağlıklı Yaşam Kompleksi - Randevu Takip Sistemi

İleri Yazılım Teknikleri dersi ödevi. Terminal üzerinden çalışan, Python ile yazılmış basit bir randevu ve gelir/kâr takip programıdır.

## Özellikler
1. **Randevu ekle** – müşteri adı, tarih, saat, hizmet (ve VIP durumu) kaydedilir.
2. **Randevuları listele** – tüm kayıtlar tarih/saate göre sıralı gösterilir.
3. **Randevu ara** – müşteri adına göre arama (büyük/küçük harf ve Türkçe karakter duyarsız).
4. **Randevu iptal et** – aktif randevu iptal edilir.
5. **Randevu tamamla** – aktif randevu "tamamlandı" olarak işaretlenir.
6. **Gelir / kâr hesapla** – toplam gelir, toplam kâr, kâr yüzdesi, ortalama ücret (NumPy) ve hizmet türüne göre tablo (Pandas).

**Kurallar:** Aynı gün ve aynı saatte iki *aktif* randevu oluşturulamaz. Her randevu 1 saat sürer; çalışma saatleri 09:00–20:00 (tam saatler).

## Hizmetler ve Ücretler
| Hizmet | Ücret (TL) | Maliyet (TL) |
|---|---|---|
| Masaj | 500 | 200 |
| Sauna | 300 | 100 |
| Yoga Dersi | 250 | 80 |
| Pilates | 350 | 120 |
| Cilt Bakımı | 600 | 250 |
| Diyetisyen Görüşmesi | 400 | 100 |
| Hamam | 450 | 150 |

VIP müşterilere %20 indirim uygulanır (kâr hesabında maliyet değişmez). Kâr yüzdesi = (gelir − maliyet) / gelir × 100.

## Dosya Yapısı
| Dosya | Açıklama |
|---|---|
| `main.py` | Menü ve işlem fonksiyonları (giriş noktası) |
| `models.py` | `Randevu` (temel sınıf) ve `VipRandevu` (kalıtım) sınıfları, hizmet listesi |
| `depolama.py` | JSON okuma/yazma |
| `analiz.py` | NumPy ve Pandas ile gelir/kâr analizi |
| `randevular.json` | 24 örnek randevu kaydı (16 tamamlanmış, 2 iptal, 6 aktif) |
| `requirements.txt` | Gerekli kütüphaneler |

## Kullanılan Konular
- **Fonksiyonlar:** her işlem için ayrı fonksiyon (`randevu_ekle`, `randevu_ara`, ...)
- **OOP + Kalıtım:** `VipRandevu`, `Randevu` sınıfından türetilmiştir.
- **Hata kontrolü:** `try/except` ile geçersiz tarih, saat, ID, menü seçimi ve bozuk JSON dosyası durumlarında program kapanmaz, uyarı verir.
- **JSON:** her değişiklikte `randevular.json` güncellenir; program yeniden açılınca kayıtlar yüklenir.
- **NumPy:** tamamlanan hizmetlerin ortalama ücreti.
- **Pandas:** hizmet türüne göre tamamlanan adet, gelir, kâr ve kâr yüzdesi.

## Çalıştırma
```bash
pip install -r requirements.txt
python main.py
```
Python 3.8 veya üzeri gereklidir.
