# XML/JSON Veri Dönüştürücü

Bu uygulama, XML veya JSON formatındaki dosyaları CSV veya Excel (XLSX) formatına dönüştürmek için kullanılan bir Tkinter tabanlı grafik kullanıcı arayüzü uygulamasıdır.

## Özellikler

- XML dosyalarını CSV veya Excel formatına dönüştürme
- JSON dosyalarını CSV veya Excel formatına dönüştürme
- Kullanıcı dostu grafik arayüz
- Hata yönetimi ve kullanıcı geri bildirimi
- Dosya formatı doğrulama
- Türkçe karakter desteği (Excel için doğrudan, CSV için UTF-8 BOM ile)

## Kurulum

1. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

2. Uygulamayı çalıştırın:
```bash
python veri_donusturucu.py
```

## Kullanım Adımları

1. **Kaynak Dosya Seç:** "Kaynak Dosya Seç" butonuna tıklayın ve dönüştürmek istediğiniz XML veya JSON dosyasını seçin.
2. **Format Seçimi:** Kaynak ve hedef formatları seçin (XML/JSON → CSV/Excel).
3. **Hedef Dosya Kaydet:** "Hedef Dosya Kaydet" butonuna tıklayın ve çıktı dosyasının konumunu belirleyin.
4. **Dönüştür:** "Dönüştür" butonuna tıklayarak dönüşümü başlatın. Durum mesajını ekranda görebilirsiniz.

## Desteklenen Formatlar

### Kaynak Formatlar
- **XML:** `<root><item><field1>value</field1></item></root>` veya benzeri yapılar (veri etiketi dinamik olarak algılanır)
- **JSON:** Liste içinde dictionary'ler (örn. `[ {"field1": "val"}, ... ]`)

### Hedef Formatlar
- **CSV:** UTF-8 BOM ile kaydedilir, Excel'de Türkçe karakterler doğru görünür.
- **Excel (XLSX):** Modern Excel formatı, sütun başlıkları otomatik eklenir.

## Örnek Dosya Yapıları

### XML Örneği
```xml
<?xml version="1.0" encoding="UTF-8"?>
<evraklar>
    <evrak>
        <id>1</id>
        <ad>Ahmet Yılmaz</ad>
        <yas>25</yas>
    </evrak>
    <evrak>
        <id>2</id>
        <ad>Ayşe Demir</ad>
        <yas>30</yas>
    </evrak>
</evraklar>
```

### JSON Örneği
```json
[
    {
        "id": 1,
        "ad": "Ahmet Yılmaz",
        "yas": 25
    },
    {
        "id": 2,
        "ad": "Ayşe Demir",
        "yas": 30
    }
]
```

## Önemli Notlar ve İpuçları

- **Türkçe karakterler için:** CSV çıktısı Excel'de bozuk görünüyorsa, dosya UTF-8 BOM ile kaydedildiği için Excel'de "Veri Al" veya "Metni Sütunlara Dönüştür" ile UTF-8 olarak içe aktarın. En sorunsuz deneyim için doğrudan Excel (XLSX) formatını kullanın.
- **XML dosyalarında:** Veri etiketi (ör. `<item>`, `<evrak>`) otomatik algılanır. Tüm kayıtlar için tüm alanlar başlık olarak alınır, eksik alanlar boş bırakılır.
- **JSON dosyalarında:** Tüm kayıtlar aynı anahtarlara sahip olmalı, eksik alanlar otomatik olarak boş bırakılır.
- **Büyük dosyalar:** Dönüştürme işlemi büyük dosyalarda zaman alabilir. Sabırlı olun ve uygulamayı kapatmayın.
- **Hata mesajları:** Hatalı dosya veya formatlarda ekranda kırmızı uyarı mesajı görürsünüz.

## Sorun Giderme

### Yaygın Hatalar ve Çözümleri

- **"Geçersiz XML dosyası":** XML dosyasının yapısını ve encoding'ini kontrol edin.
- **"Geçersiz JSON dosyası":** JSON dosyasının bir liste içerdiğinden ve geçerli olduğundan emin olun.
- **"Dosyada veri bulunamadı":** XML'de veri etiketi yoksa veya JSON boşsa bu hata alınır.
- **"Lütfen kaynak ve hedef dosyayı seçin!":** Her iki dosya da seçilmiş olmalı.
- **Türkçe karakterler bozuk çıkıyor:** CSV'yi Excel'de açarken UTF-8 ile içe aktarın veya doğrudan Excel formatını kullanın.

## Örnek Kullanım Senaryoları

### Senaryo 1: XML'den CSV'ye
1. XML dosyası seç → Format otomatik "XML" olur
2. Hedef format "CSV" seç
3. CSV dosyası kaydet
4. Dönüştür

### Senaryo 2: JSON'dan Excel'e
1. JSON dosyası seç → Format otomatik "JSON" olur
2. Hedef format "Excel (XLSX)" seç
3. Excel dosyası kaydet
4. Dönüştür

### Senaryo 3: Farklı Formatlar
1. Herhangi bir kaynak dosya seç
2. Formatları manuel olarak değiştir
3. Hedef dosya belirle
4. Dönüştür

## Gereksinimler

- Python 3.7+
- pandas
- openpyxl
- tkinter (Python ile birlikte gelir)

## Lisans

Bu proje MIT lisansı ile lisanslanmıştır. 

## İletişim
- ai@iletisim.gov.tr
- demirmuhammedesat@gmail.com