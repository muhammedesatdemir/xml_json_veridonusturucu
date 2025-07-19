# XML/JSON Veri Dönüştürücü

Bu proje, yapısal veri formatları olan XML ve JSON dosyalarını, daha yaygın kullanılan CSV ve Excel (XLSX) formatlarına dönüştürmek için geliştirilmiş bir masaüstü uygulamasıdır. Kullanıcı dostu bir arayüz (GUI) sayesinde teknik bilgisi olmayan kullanıcıların bile kolayca veri dönüşümü yapabilmesini hedefler.

---

## Projenin Amacı

Bu aracın temel amacı, farklı sistemler arasında veri alışverişi yaparken karşılaşılan format uyumsuzluğu sorununu çözmektir. Özellikle kamu kurumları veya farklı departmanlar arasında veri paylaşımı yapılırken, bir sistemin ürettiği XML veya JSON çıktısını, Excel gibi ofis programlarında analiz etmek veya başka bir sisteme CSV olarak aktarmak gerekebilir. Bu dönüştürücü, bu süreci otomatikleştirerek zaman kazandırır ve manuel hataları önler.

---


## Temel Özellikler

- **Format Desteği:** XML ve JSON kaynak dosyalarını CSV ve Excel (XLSX) hedeflerine dönüştürür.
- **Dinamik Alan Tespiti:** XML ve JSON dosyalarındaki tüm veri alanlarını (sütunları) otomatik olarak algılar ve tabloya ekler. Eksik alanlar boş bırakılır.
- **Kullanıcı Dostu Arayüz:** Tkinter ile oluşturulmuş basit ve anlaşılır bir grafik arayüze sahiptir.
- **Otomatik Format Algılama:** Seçilen dosyanın uzantısına (.xml veya .json) göre kaynak formatı otomatik olarak ayarlar.
- **Hata Yönetimi:** Geçersiz dosya formatı, boş dosya veya eksik seçim gibi durumlarda kullanıcıyı bilgilendirir.
- **Türkçe Karakter Desteği:** Çıktı dosyalarında (özellikle Excel) Türkçe karakterlerin doğru görüntülenmesini sağlar.

---

## Kurulum ve Çalıştırma

1.  **Depoyu Klonlayın:**
    ```bash
    git clone https://ciblab.dev/muhammedesat_demir/xml-json_veridonusturucu.git
    cd xml-json_veridonusturucu
    ```

2.  **Gerekli Kütüphaneleri Yükleyin:**
    Projenin ihtiyaç duyduğu kütüphaneleri `requirements.txt` dosyasını kullanarak yükleyin.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Uygulamayı Çalıştırın:**
    ```bash
    python veri_donusturucu.py
    ```

---

## Nasıl Kullanılır?

1.  **Kaynak Dosyayı Seçin:** "Kaynak Dosya Seç" butonuna tıklayarak dönüştürmek istediğiniz `.xml` veya `.json` uzantılı dosyayı seçin.
2.  **Hedef Formatı Belirleyin:** Hangi formata (`CSV` veya `Excel`) dönüştürmek istediğinizi seçin.
3.  **Hedef Dosyayı Kaydedin:** "Hedef Dosya Kaydet" butonuna tıklayarak dönüştürülmüş verinin nereye ve hangi isimle kaydedileceğini belirtin.
4.  **Dönüştürün:** "Dönüştür" butonuna basarak işlemi başlatın. İşlem durumu arayüzdeki mesaj alanında görüntülenecektir.

---

## Desteklenen Veri Yapıları

Dönüştürücünün doğru çalışması için kaynak dosyalarınızın aşağıdaki gibi yapılandırılmış olması beklenir:

### XML Örneği
Veri kayıtları bir kök etiket altında listelenmelidir. Kayıt etiketi (`<evrak>`) dinamik olarak algılanır.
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
Veri, bir dizi (liste) içinde yer alan nesnelerden (sözlüklerden) oluşmalıdır.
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

---

## Sorun Giderme ve İpuçları

-   **Türkçe Karakter Sorunları:** Eğer CSV dosyasını Excel'de açtığınızda Türkçe karakterler bozuk görünüyorsa, Excel'in "Veri > Metinden/CSV'den" seçeneğini kullanarak dosyayı `UTF-8` kodlamasıyla içe aktarın. En sorunsuz deneyim için doğrudan **Excel (XLSX)** formatını tercih edin.
-   **"Veri Bulunamadı" Hatası:** Bu hata, XML dosyasında veri kayıtları bulunamadığında veya JSON dosyasının içi boş olduğunda ortaya çıkar. Dosya yapılarınızı kontrol edin.
-   **Büyük Dosyalar:** Çok büyük dosyaların dönüştürülmesi biraz zaman alabilir. Lütfen işlem tamamlanana kadar bekleyin.

---

## Gereksinimler

-   Python 3.7+
-   pandas
-   openpyxl
-   tkinter (Python standart kütüphanesi)

---

## Lisans

Bu proje MIT Lisansı ile lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakınız.

## İletişim
- ai@iletisim.gov.tr
- demirmuhammedesat@gmail.com
