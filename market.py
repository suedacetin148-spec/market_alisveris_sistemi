""""Market alışveriş sistemi
Urun ekleme,silmeve guncelleme işlemleri
Market clssı burda tanımlanmıştır
"""


class Market:

    def __init__(self):
        self.urunler = [
            {"ad": "Ekmek", "fiyat": 15.0, "adet": 2},
            {"ad": "Sut", "fiyat": 35.0, "adet": 1},
            {"ad": "Yumurta", "fiyat": 90.0, "adet": 1},
            {"ad": "Peynir", "fiyat": 180.0, "adet": 1},
            {"ad": "Makarna", "fiyat": 25.0, "adet": 3}
        ]

    def urun_ekle(self):
        print("\n--- URUN EKLEME ---")
        ad = input("Urun adi: ")

        if ad == "":
            print("Urun adi bos birakilamaz.")
            return

        fiyat = float(input("Urun fiyati: "))
        adet = int(input("Urun adedi: "))

        if fiyat <= 0:
            print("Fiyat sifirdan buyuk olmali.")

        elif adet <= 0:
            print("Adet sifirdan buyuk olmali.")

        else:
            self.urunler.append({
                "ad": ad,
                "fiyat": fiyat,
                "adet": adet
            })
            print(ad, "sepete eklendi.")

    def urunleri_listele(self):
        print("\n--- SEPETTEKI URUNLER ---")

        if len(self.urunler) == 0:
            print("Sepet bos.")

        else:
            for urun in self.urunler:
                print("------------------------------")
                print("Urun adi:", urun["ad"])
                print("Birim fiyat:", urun["fiyat"], "TL")
                print("Urun adedi:", urun["adet"])
                print("Urun toplami:",
                      urun["fiyat"] * urun["adet"], "TL")

            print("------------------------------")
            print("Sepetteki urun cesidi:", len(self.urunler))

    def toplam_hesapla(self):
        toplam = 0

        for urun in self.urunler:
            toplam = toplam + urun["fiyat"] * urun["adet"]

        return toplam

    def indirim_hesapla(self, toplam):
        if toplam >= 1000:
            indirim = toplam * 0.20

        elif toplam >= 500:
            indirim = toplam * 0.10

        elif toplam >= 200:
            indirim = toplam * 0.05

        else:
            indirim = 0

        return indirim

    def fis_yazdir(self):
        print("\n--- ALISVERIS FISI ---")

        if len(self.urunler) == 0:
            print("Fis yazdirilamadi. Sepet bos.")

        else:
            toplam = self.toplam_hesapla()
            indirim = self.indirim_hesapla(toplam)
            odenecek = toplam - indirim

            print("\nMARKET ALISVERIS FISI")
            print("-" * 35)

            for urun in self.urunler:
                print(urun["ad"])
                print("Adet:", urun["adet"])
                print("Birim fiyat:", urun["fiyat"], "TL")
                print("Tutar:",
                      urun["fiyat"] * urun["adet"], "TL")
                print("-" * 35)

            print("Ara toplam:", toplam, "TL")
            print("Indirim:", indirim, "TL")
            print("Odenecek tutar:", odenecek, "TL")
            print("=" * 35)
            print("Alisverisiniz icin tesekkurler.")

    def urun_ara(self):
        print("\n--- URUN ARAMA ---")

        if len(self.urunler) == 0:
            print("Sepette urun bulunmuyor.")
            return

        ad = input("Aranacak urun adi: ")
        bulundu = False

        for urun in self.urunler:
            if urun["ad"] == ad:
                print("Urun bulundu.")
                print("Adi:", urun["ad"])
                print("Fiyati:", urun["fiyat"], "TL")
                print("Adedi:", urun["adet"])
                bulundu = True

        if bulundu == False:
            print("Aradiginiz urun sepette yok.")

    def urun_sil(self):
        print("\n--- URUN SILME ---")

        if len(self.urunler) == 0:
            print("Silinecek urun yok.")
            return

        ad = input("Silinecek urunun adi: ")
        bulundu = False

        for urun in self.urunler:
            if urun["ad"] == ad:
                self.urunler.remove(urun)
                print(ad, "sepetten silindi.")
                bulundu = True
                break

        if bulundu == False:
            print("Urun bulunamadi.")

    def fiyat_guncelle(self):
        print("\n--- FIYAT GUNCELLEME ---")

        if len(self.urunler) == 0:
            print("Guncellenecek urun yok.")
            return

        ad = input("Fiyati degisecek urun: ")
        bulundu = False

        for urun in self.urunler:
            if urun["ad"] == ad:
                fiyat = float(input("Yeni fiyat: "))

                if fiyat > 0:
                    urun["fiyat"] = fiyat
                    print("Urun fiyati guncellendi.")
                else:
                    print("Fiyat sifirdan buyuk olmali.")

                bulundu = True
                break

        if bulundu == False:
            print("Urun bulunamadi.")

    def adet_guncelle(self):
        print("\n--- ADET GUNCELLEME ---")

        if len(self.urunler) == 0:
            print("Guncellenecek urun yok.")
            return

        ad = input("Adedi degisecek urun: ")
        bulundu = False

        for urun in self.urunler:
            if urun["ad"] == ad:
                adet = int(input("Yeni adet: "))

                if adet > 0:
                    urun["adet"] = adet
                    print("Urun adedi guncellendi.")
                else:
                    print("Adet sifirdan buyuk olmali.")

                bulundu = True
                break

        if bulundu == False:
            print("Urun bulunamadi.")

    def sepeti_temizle(self):
        print("\n--- SEPETI TEMIZLE ---")

        if len(self.urunler) == 0:
            print("Sepet zaten bos.")

        else:
            ad = input("Sepeti temizlemek istiyor musunuz? (e/h): ")

            if ad == "e":
                self.urunler.clear()
                print("Sepet temizlendi.")

            elif ad == "h":
                print("Islem iptal edildi.")

            else:
                print("Gecersiz cevap.")

    def en_pahali_urun(self):
        print("\n--- EN PAHALI URUN ---")

        if len(self.urunler) == 0:
            print("Sepette urun yok.")

        else:
            fiyat = self.urunler[0]["fiyat"]
            ad = self.urunler[0]["ad"]

            for urun in self.urunler:
                if urun["fiyat"] > fiyat:
                    fiyat = urun["fiyat"]
                    ad = urun["ad"]

            print("En pahali urun:", ad)
            print("Fiyati:", fiyat, "TL")

    def en_ucuz_urun(self):
        print("\n--- EN UCUZ URUN ---")

        if len(self.urunler) == 0:
            print("Sepette urun yok.")

        else:
            fiyat = self.urunler[0]["fiyat"]
            ad = self.urunler[0]["ad"]

            for urun in self.urunler:
                if urun["fiyat"] < fiyat:
                    fiyat = urun["fiyat"]
                    ad = urun["ad"]

            print("En ucuz urun:", ad)
            print("Fiyati:", fiyat, "TL")

    def urun_sayisi(self):
        print("\n--- URUN SAYISI ---")
        print("Sepetteki urun cesidi:", len(self.urunler))

        adet = 0

        for urun in self.urunler:
            adet = adet + urun["adet"]

        print("Toplam urun adedi:", adet)

    def indirim_bilgisi(self):
        print("\n--- INDIRIM BILGILERI ---")
        print("1000 TL ve uzeri alisveriste %20 indirim.")
        print("500 TL ve uzeri alisveriste %10 indirim.")
        print("200 TL ve uzeri alisveriste %5 indirim.")
        print("200 TL altinda indirim uygulanmaz.")

    def program_bilgisi(self):
        print("\n--- PROGRAM HAKKINDA ---")
        print("Bu program basit bir market sepeti olusturur.")
        print("Urun ekleyebilir ve urunleri silebilirsiniz.")
        print("Urun fiyatlarini ve adetlerini degistirebilirsiniz.")
        print("Sepet toplam tutarini hesaplayabilirsiniz.")
        print("Alisveris fisini ekranda gorebilirsiniz.")
        print("Indirim tutari otomatik hesaplanir.")
        print("Program temel Python konulariyla hazirlanmistir.")