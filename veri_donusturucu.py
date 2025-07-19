import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import xml.etree.ElementTree as ET
import json
import csv
import pandas as pd
import os
from typing import List, Dict, Any, Optional


class VeriDonusturucu:
    """
    XML ve JSON dosyalarını CSV veya Excel formatına dönüştüren bir Tkinter GUI uygulaması.
    Kullanıcıların kaynak ve hedef dosyaları seçmelerine, formatları belirlemelerine
    ve dönüşüm işlemini gerçekleştirmelerine olanak tanır.
    """
    def __init__(self):
        """Ana uygulama sınıfı başlatıcısı. Pencereyi ve widget'ları ayarlar."""
        self.root = tk.Tk()
        self.kaynak_dosya_yolu = ""  # Seçilen kaynak dosyanın tam yolu
        self.hedef_dosya_yolu = ""   # Kaydedilecek hedef dosyanın tam yolu
        self.setup_pencere()
        self.olustur_widgets()
        
    def setup_pencere(self):
        """Ana pencere ayarlarını yapılandırır"""
        self.root.title("Veri Dönüştürücü")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Pencereyi ekranda ortala
        self.root.update_idletasks()
        genislik = self.root.winfo_width()
        yukseklik = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (genislik // 2)
        y = (self.root.winfo_screenheight() // 2) - (yukseklik // 2)
        self.root.geometry(f"{genislik}x{yukseklik}+{x}+{y}")
        
        # Grid yapılandırması
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        
    def olustur_widgets(self):
        """Kullanıcı arayüzü bileşenlerini oluşturur"""
        # Ana başlık
        baslik = tk.Label(self.root, text="XML/JSON Veri Dönüştürücü", 
                         font=("Arial", 16, "bold"))
        baslik.grid(row=0, column=0, columnspan=2, pady=20)
        
        # Kaynak dosya seçimi
        tk.Label(self.root, text="Kaynak Dosya:", font=("Arial", 10, "bold")).grid(
            row=1, column=0, columnspan=2, sticky="w", padx=20, pady=(10, 5))
        
        self.kaynak_sec_btn = tk.Button(self.root, text="Kaynak Dosya Seç", 
                                       command=self.kaynak_dosya_sec, 
                                       bg="#4CAF50", fg="white", font=("Arial", 10))
        self.kaynak_sec_btn.grid(row=2, column=0, columnspan=2, pady=5)
        
        self.kaynak_yol_label = tk.Label(self.root, text="Henüz dosya seçilmedi", 
                                        fg="gray", font=("Arial", 9))
        self.kaynak_yol_label.grid(row=3, column=0, columnspan=2, pady=5)
        
        # Format seçimi
        format_frame = tk.Frame(self.root)
        format_frame.grid(row=4, column=0, columnspan=2, pady=20)
        format_frame.grid_columnconfigure(0, weight=1)
        format_frame.grid_columnconfigure(1, weight=1)
        
        # Kaynak format
        tk.Label(format_frame, text="Kaynak Format:", font=("Arial", 10, "bold")).grid(
            row=0, column=0, sticky="w", padx=10)
        
        self.kaynak_format_var = tk.StringVar(value="XML")
        self.kaynak_format_combo = ttk.Combobox(format_frame, 
                                               textvariable=self.kaynak_format_var,
                                               values=["XML", "JSON"], 
                                               state="readonly", width=15)
        self.kaynak_format_combo.grid(row=1, column=0, padx=10, pady=5)
        
        # Hedef format
        tk.Label(format_frame, text="Hedef Format:", font=("Arial", 10, "bold")).grid(
            row=0, column=1, sticky="w", padx=10)
        
        self.hedef_format_var = tk.StringVar(value="CSV")
        self.hedef_format_combo = ttk.Combobox(format_frame, 
                                              textvariable=self.hedef_format_var,
                                              values=["CSV", "Excel (XLSX)"], 
                                              state="readonly", width=15)
        self.hedef_format_combo.grid(row=1, column=1, padx=10, pady=5)
        
        # Hedef dosya seçimi
        tk.Label(self.root, text="Hedef Dosya:", font=("Arial", 10, "bold")).grid(
            row=5, column=0, columnspan=2, sticky="w", padx=20, pady=(20, 5))
        
        self.hedef_sec_btn = tk.Button(self.root, text="Hedef Dosya Kaydet", 
                                      command=self.hedef_dosya_sec, 
                                      bg="#2196F3", fg="white", font=("Arial", 10))
        self.hedef_sec_btn.grid(row=6, column=0, columnspan=2, pady=5)
        
        self.hedef_yol_label = tk.Label(self.root, text="Henüz dosya seçilmedi", 
                                       fg="gray", font=("Arial", 9))
        self.hedef_yol_label.grid(row=7, column=0, columnspan=2, pady=5)
        
        # Dönüştür butonu
        self.donustur_btn = tk.Button(self.root, text="Dönüştür", 
                                     command=self.donustur, 
                                     bg="#FF9800", fg="white", 
                                     font=("Arial", 12, "bold"), 
                                     width=20, height=2)
        self.donustur_btn.grid(row=8, column=0, columnspan=2, pady=20)
        
        # Durum mesajı
        self.durum_label = tk.Label(self.root, text="", fg="black", font=("Arial", 10))
        self.durum_label.grid(row=9, column=0, columnspan=2, pady=10)
        
    def kaynak_dosya_sec(self):
        """Kaynak dosya seçim dialogunu açar"""
        dosya_yolu = filedialog.askopenfilename(
            title="Kaynak Dosya Seç",
            filetypes=[
                ("XML ve JSON Dosyaları", "*.xml *.json"),
                ("XML Dosyaları", "*.xml"),
                ("JSON Dosyaları", "*.json"),
                ("Tüm Dosyalar", "*.*")
            ]
        )
        
        if dosya_yolu:
            self.kaynak_dosya_yolu = dosya_yolu
            self.kaynak_yol_label.config(text=os.path.basename(dosya_yolu), fg="black")
            
            # Dosya uzantısına göre format seçimini otomatik ayarla
            dosya_uzantisi = os.path.splitext(dosya_yolu)[1].lower()
            if dosya_uzantisi == '.xml':
                self.kaynak_format_var.set("XML")
            elif dosya_uzantisi == '.json':
                self.kaynak_format_var.set("JSON")
                
    def hedef_dosya_sec(self):
        """Hedef dosya seçim dialogunu açar"""
        hedef_format = self.hedef_format_var.get()
        
        if hedef_format == "CSV":
            dosya_yolu = filedialog.asksaveasfilename(
                title="CSV Dosyası Kaydet",
                defaultextension=".csv",
                filetypes=[("CSV Dosyaları", "*.csv"), ("Tüm Dosyalar", "*.*")]
            )
        else:  # Excel
            dosya_yolu = filedialog.asksaveasfilename(
                title="Excel Dosyası Kaydet",
                defaultextension=".xlsx",
                filetypes=[("Excel Dosyaları", "*.xlsx"), ("Tüm Dosyalar", "*.*")]
            )
            
        if dosya_yolu:
            self.hedef_dosya_yolu = dosya_yolu
            self.hedef_yol_label.config(text=os.path.basename(dosya_yolu), fg="black")
            
    def donustur(self):
        """Ana dönüştürme fonksiyonu"""
        # Dosya seçimi kontrolü
        if not self.kaynak_dosya_yolu or not self.hedef_dosya_yolu:
            self.durum_guncelle("Lütfen kaynak ve hedef dosyayı seçin!", "error")
            return
            
        # Seçilen formatları al
        kaynak_format = self.kaynak_format_var.get()
        hedef_format = self.hedef_format_var.get()
        
        try:
            basarili = False
            
            # Kaynak ve hedef formata göre uygun fonksiyonu çağır
            if kaynak_format == "XML":
                if hedef_format == "CSV":
                    basarili = self.xml_to_csv(self.kaynak_dosya_yolu, self.hedef_dosya_yolu)
                else:  # Excel
                    basarili = self.xml_to_excel(self.kaynak_dosya_yolu, self.hedef_dosya_yolu)
            else:  # JSON
                if hedef_format == "CSV":
                    basarili = self.json_to_csv(self.kaynak_dosya_yolu, self.hedef_dosya_yolu)
                else:  # Excel
                    basarili = self.json_to_excel(self.kaynak_dosya_yolu, self.hedef_dosya_yolu)
                    
            # Sonucu kullanıcıya bildir
            if basarili:
                self.durum_guncelle("Dönüştürme Başarılı!", "success")
            else:
                # Bu kısım genellikle özel hatalar tarafından yakalandığı için nadiren çalışır
                self.durum_guncelle("Dönüştürme sırasında bilinmeyen bir hata oluştu!", "error")
                
        except Exception as e:
            # Dönüşüm sırasında oluşabilecek tüm hataları yakala ve göster
            self.durum_guncelle(f"Hata: {str(e)}", "error")
            
    def durum_guncelle(self, mesaj: str, tip: str):
        """Durum mesajını günceller ve CSV için Türkçe karakter uyarısı ekler"""
        if tip == "success":
            if self.hedef_format_var.get() == "CSV":
                mesaj += "\nNot: Türkçe karakterler için dosyayı Excel'de açarken UTF-8 olarak içe aktarın veya doğrudan Excel (XLSX) formatını kullanın."
            self.durum_label.config(text=mesaj, fg="green")
        elif tip == "error":
            self.durum_label.config(text=mesaj, fg="red")
        else:
            self.durum_label.config(text=mesaj, fg="black")
            
    def xml_to_csv(self, kaynak_dosya: str, hedef_dosya: str) -> bool:
        """XML dosyasını CSV formatına dönüştürür (dinamik veri etiketi ve tüm alanları toplama)"""
        try:
            tree = ET.parse(kaynak_dosya)
            root = tree.getroot()
            veri_listesi = []

            # XML içindeki ana veri kayıtlarını içeren etiketi dinamik olarak bulur.
            # Örneğin, <evraklar><evrak>...</evrak></evraklar> yapısında 'evrak' etiketini bulur.
            ilk_veri_etiketi = None
            for child in root:
                if not isinstance(child.tag, str):
                    continue
                ilk_veri_etiketi = child.tag
                break
            if not ilk_veri_etiketi:
                raise ValueError("XML dosyasında veri bulunamadı")

            # Farklı kayıtlarda farklı alanlar olabileceği için tüm olası alan adlarını toplar.
            # Bu, CSV/Excel'de tüm sütunların oluşturulmasını sağlar.
            tum_alanlar = set()
            for item in root.findall(f'.//{ilk_veri_etiketi}'):
                for child in item:
                    tum_alanlar.add(child.tag)
            tum_alanlar = sorted(list(tum_alanlar)) # Sütunları alfabetik sırala

            # Her bir XML kaydını bir sözlük (dictionary) olarak işler.
            # Eğer bir kayıtta bir alan eksikse, değeri boş string olarak atanır.
            for item in root.findall(f'.//{ilk_veri_etiketi}'):
                item_dict = {alan: "" for alan in tum_alanlar}
                for child in item:
                    item_dict[child.tag] = child.text or ""
                veri_listesi.append(item_dict)

            if not veri_listesi:
                raise ValueError("XML dosyasında veri bulunamadı")

            # UTF-8-SIG, Excel'in Türkçe karakterleri doğru açmasını sağlar (BOM ekler)
            with open(hedef_dosya, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=tum_alanlar)
                writer.writeheader()
                writer.writerows(veri_listesi)
            return True
        except ET.ParseError:
            raise ValueError("Geçersiz XML dosyası")
        except Exception as e:
            raise e
            
    def xml_to_excel(self, kaynak_dosya: str, hedef_dosya: str) -> bool:
        """XML dosyasını Excel formatına dönüştürür (dinamik veri etiketi ve tüm alanları toplama)"""
        try:
            tree = ET.parse(kaynak_dosya)
            root = tree.getroot()
            veri_listesi = []

            # XML içindeki ana veri kayıtlarını içeren etiketi dinamik olarak bulur.
            ilk_veri_etiketi = None
            for child in root:
                if not isinstance(child.tag, str):
                    continue
                ilk_veri_etiketi = child.tag
                break
            if not ilk_veri_etiketi:
                raise ValueError("XML dosyasında veri bulunamadı")

            # Tüm olası alan adlarını toplar
            tum_alanlar = set()
            for item in root.findall(f'.//{ilk_veri_etiketi}'):
                for child in item:
                    tum_alanlar.add(child.tag)
            tum_alanlar = sorted(list(tum_alanlar)) # Sütunları alfabetik sırala

            # Her bir XML kaydını bir sözlük (dictionary) olarak işler
            for item in root.findall(f'.//{ilk_veri_etiketi}'):
                item_dict = {alan: "" for alan in tum_alanlar}
                for child in item:
                    item_dict[child.tag] = child.text or ""
                veri_listesi.append(item_dict)

            if not veri_listesi:
                raise ValueError("XML dosyasında veri bulunamadı")

            # Pandas DataFrame kullanarak veriyi Excel'e yazar
            df = pd.DataFrame(veri_listesi)
            df = df.reindex(columns=tum_alanlar) # Sütun sırasını garantile
            df.to_excel(hedef_dosya, index=False)
            return True
        except ET.ParseError:
            raise ValueError("Geçersiz XML dosyası")
        except Exception as e:
            raise e
            
    def json_to_csv(self, kaynak_dosya: str, hedef_dosya: str) -> bool:
        """JSON dosyasını CSV formatına dönüştürür (UTF-8 BOM ile)"""
        try:
            # JSON dosyasını 'utf-8' encoding ile oku
            with open(kaynak_dosya, 'r', encoding='utf-8') as jsonfile:
                veri = json.load(jsonfile)
                
            # JSON'un en üst seviyesinin bir liste olup olmadığını kontrol et
            if not isinstance(veri, list):
                raise ValueError("JSON dosyası bir liste içermelidir")
                
            if not veri:
                raise ValueError("JSON dosyasında veri bulunamadı")
                
            # Tüm olası alan adlarını topla (farklı objelerde farklı key'ler olabilir)
            fieldnames = set()
            for item in veri:
                fieldnames.update(item.keys())
            fieldnames = sorted(list(fieldnames))

            # CSV dosyasına yaz (UTF-8-SIG, Excel'de Türkçe karakterler için)
            with open(hedef_dosya, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction='ignore')
                writer.writeheader()
                writer.writerows(veri)
                
            return True
        except json.JSONDecodeError:
            raise ValueError("Geçersiz JSON dosyası")
        except Exception as e:
            raise e
            
    def json_to_excel(self, kaynak_dosya: str, hedef_dosya: str) -> bool:
        """JSON dosyasını Excel formatına dönüştürür"""
        try:
            # Pandas, JSON dosyasını doğrudan okuyabilir
            df = pd.read_json(kaynak_dosya, encoding='utf-8')

            if df.empty:
                raise ValueError("JSON dosyasında veri bulunamadı")
                
            # DataFrame'i Excel'e yaz, index sütununu dahil etme
            df.to_excel(hedef_dosya, index=False)
            
            return True
            
        except json.JSONDecodeError:
            raise ValueError("Geçersiz JSON dosyası")
        except ValueError as ve: # Pandas'ın okuma hatalarını yakala
            raise ValueError(f"JSON okuma hatası: {ve}")
        except Exception as e:
            raise e
            
    def calistir(self):
        """Uygulamayı başlatır"""
        self.root.mainloop()


if __name__ == "__main__":
    # Bu blok, betik doğrudan çalıştırıldığında uygulamanın başlatılmasını sağlar.
    # Eğer bu betik başka bir modül tarafından import edilirse, bu kısım çalışmaz.
    app = VeriDonusturucu()
    app.calistir()
