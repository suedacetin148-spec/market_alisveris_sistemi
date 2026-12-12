import time

# MARKET ALISVERIS SISTEMI
""" Bu program urun ekleme, listeleme, arama, silme,
fiyat ve adet guncelleme, indirim ve fis islemlerini yapar.
"""
urunler = [
    {"ad": "Ekmek", "fiyat": 15.0, "adet": 2},
    {"ad": "Sut", "fiyat": 35.0, "adet": 1},
    {"ad": "Yumurta", "fiyat": 90.0, "adet": 1},
    {"ad": "Peynir", "fiyat": 180.0, "adet": 1},
    {"ad": "Makarna", "fiyat": 25.0, "adet": 3}
]

"""Ekran başlığı"""

def baslik():
    print("\n" + "=" * 40)
    print("       MARKET ALISVERIS SISTEMI")
    print("=" * 40)


"""Ana menü"""

def menu():
    print("\n1 - Urun ekle")
    print("2 - Urunleri listele")
    print("3 - Toplam tutari hesapla")
    print("4 - Alisveris fisini yazdir")
    print("5 - Urun ara")
    print("6 - Urun sil")
    print("7 - Urun fiyatini guncelle")
    print("8 - Urun adedini guncelle")
    print("9 - Sepeti temizle")
    print("10 - En pahali urunu goster")
    print("11 - En ucuz urunu goster")
    print("12 - Urun sayisini goster")
    print("13 - Indirim oranlarini goster")
    print("14 - Program hakkinda bilgi")
    print("15 - Cikis")


"""Ürün ekleme yapmak için kullanılır"""

def urun_ekle():
    print("\n--- URUN EKLEME ---")

    ad = input("Urun adi: ")

    if ad == "":
        print("Urun adi bos birakilamaz.")
        return

    try:
        fiyat = float(input("Urun fiyati: "))
        adet = int(input("Urun adedi: "))

        if fiyat <= 0:
            print("Fiyat sifirdan buyuk olmali.")

        elif adet <= 0:
            print("Adet sifirdan buyuk olmali.")

        else:
            urunler.append({
                "ad": ad,
                "fiyat": fiyat,
                "adet": adet
            })
            print(ad, "sepete eklendi.")

    except ValueError:
        print("Lutfen fiyat icin sayi, adet icin tam sayi giriniz.")


"""Ürünleri listeler"""

def urunleri_listele():
    print("\n--- SEPETTEKI URUNLER ---")

    if len(urunler) == 0:
        print("Sepet bos.")

    else:
        for urun in urunler:
            print("------------------------------")
            print("Urun adi:", urun["ad"])
            print("Birim fiyat:", urun["fiyat"], "TL")
            print("Urun adedi:", urun["adet"])
            print("Urun toplami:",
                  urun["fiyat"] * urun["adet"], "TL")

        print("------------------------------")
        print("Sepetteki urun cesidi:", len(urunler))


"""Toplam tutar hesaplar"""

def toplam_hesapla():
    toplam = 0

    for urun in urunler:
        toplam = toplam + urun["fiyat"] * urun["adet"]

    return toplam


"""İndirim hesaplar"""

def indirim_hesapla(toplam):
    if toplam >= 1000:
        indirim = toplam * 0.20

    elif toplam >= 500:
        indirim = toplam * 0.10

    elif toplam >= 200:
        indirim = toplam * 0.05

    else:
        indirim = 0

    return indirim


"""Alışveriş fişi"""

def fis_yazdir():
    print("\n--- ALISVERIS FISI ---")

    if len(urunler) == 0:
        print("Fis yazdirilamadi. Sepet bos.")

    else:
        toplam = toplam_hesapla()
        indirim = indirim_hesapla(toplam)
        odenecek = toplam - indirim

        print("\nMARKET ALISVERIS FISI")
        print("-" * 35)

        for urun in urunler:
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


"""Ürün arama"""

def urun_ara():
    print("\n--- URUN ARAMA ---")

    if len(urunler) == 0:
        print("Sepette urun bulunmuyor.")
        return

    ad = input("Aranacak urun adi: ")
    bulundu = False

    for urun in urunler:
        if urun["ad"] == ad:
            print("Urun bulundu.")
            print("Adi:", urun["ad"])
            print("Fiyati:", urun["fiyat"], "TL")
            print("Adedi:", urun["adet"])
            bulundu = True

    if bulundu == False:
        print("Aradiginiz urun sepette yok.")


"""Ürün silme yapar"""

def urun_sil():
    print("\n--- URUN SILME ---")

    if len(urunler) == 0:
        print("Silinecek urun yok.")
        return

    ad = input("Silinecek urunun adi: ")
    bulundu = False

    for urun in urunler:
        if urun["ad"] == ad:
            urunler.remove(urun)
            print(ad, "sepetten silindi.")
            bulundu = True
            break

    if bulundu == False:
        print("Urun bulunamadi.")

"""Ürün fiyat günceller"""

def fiyat_guncelle():
    print("\n--- FIYAT GUNCELLEME ---")

    if len(urunler) == 0:
        print("Guncellenecek urun yok.")
        return

    ad = input("Fiyati degisecek urun: ")
    bulundu = False

    for urun in urunler:
        if urun["ad"] == ad:
            try:
                fiyat = float(input("Yeni fiyat: "))

                if fiyat > 0:
                    urun["fiyat"] = fiyat
                    print("Urun fiyati guncellendi.")
                else:
                    print("Fiyat sifirdan buyuk olmali.")

                bulundu = True
                break

            except ValueError:
                print("Gecerli bir fiyat giriniz.")
                bulundu = True
                break

    if bulundu == False:
        print("Urun bulunamadi.")


""" Ürün adedi günceller"""

def adet_guncelle():
    print("\n--- ADET GUNCELLEME ---")

    if len(urunler) == 0:
        print("Guncellenecek urun yok.")
        return

    ad = input("Adedi degisecek urun: ")
    bulundu = False

    for urun in urunler:
        if urun["ad"] == ad:
            try:
                adet = int(input("Yeni adet: "))

                if adet > 0:
                    urun["adet"] = adet
                    print("Urun adedi guncellendi.")
                else:
                    print("Adet sifirdan buyuk olmali.")

                bulundu = True
                break

            except ValueError:
                print("Adet icin tam sayi giriniz.")
                bulundu = True
                break

    if bulundu == False:
        print("Urun bulunamadi.")

"""Sepet temizleme"""

def sepeti_temizle():
    print("\n--- SEPETI TEMIZLE ---")

    if len(urunler) == 0:
        print("Sepet zaten bos.")

    else:
        ad = input("Sepeti temizlemek istiyor musunuz? (e/h): ")

        if ad == "e":
            urunler.clear()
            print("Sepet temizlendi.")

        elif ad == "h":
            print("Islem iptal edildi.")

        else:
            print("Gecersiz cevap.")


"""En pahalı ürün bulma"""

def en_pahali_urun():
    print("\n--- EN PAHALI URUN ---")

    if len(urunler) == 0:
        print("Sepette urun yok.")

    else:
        fiyat = urunler[0]["fiyat"]
        ad = urunler[0]["ad"]

        for urun in urunler:
            if urun["fiyat"] > fiyat:
                fiyat = urun["fiyat"]
                ad = urun["ad"]

        print("En pahali urun:", ad)
        print("Fiyati:", fiyat, "TL")


""" En ucuz ürün bulma"""

def en_ucuz_urun():
    print("\n--- EN UCUZ URUN ---")

    if len(urunler) == 0:
        print("Sepette urun yok.")

    else:
        fiyat = urunler[0]["fiyat"]
        ad = urunler[0]["ad"]

        for urun in urunler:
            if urun["fiyat"] < fiyat:
                fiyat = urun["fiyat"]
                ad = urun["ad"]

        print("En ucuz urun:", ad)
        print("Fiyati:", fiyat, "TL")

"""Ürün sayısı"""

def urun_sayisi():
    print("\n--- URUN SAYISI ---")

    print("Sepetteki urun cesidi:", len(urunler))

    adet = 0

    for urun in urunler:
        adet = adet + urun["adet"]

    print("Toplam urun adedi:", adet)


""" İndirim bilgileri"""

def indirim_bilgisi():
    print("\n--- INDIRIM BILGILERI ---")
    print("1000 TL ve uzeri alisveriste %20 indirim.")
    print("500 TL ve uzeri alisveriste %10 indirim.")
    print("200 TL ve uzeri alisveriste %5 indirim.")
    print("200 TL altinda indirim uygulanmaz.")


"""Program bilgisi"""

def program_bilgisi():
    print("\n--- PROGRAM HAKKINDA ---")
    print("Bu program basit bir market sepeti olusturur.")
    print("Urun ekleyebilir ve urunleri silebilirsiniz.")
    print("Urun fiyatlarini ve adetlerini degistirebilirsiniz.")
    print("Sepet toplam tutarini hesaplayabilirsiniz.")
    print("Alisveris fisini ekranda gorebilirsiniz.")
    print("Indirim tutari otomatik hesaplanir.")
    print("Program temel Python konulariyla hazirlanmistir.")


"""Ana program"""

def main():
    print("Market programina hos geldiniz.")
    time.sleep(1)

    while True:
        baslik()
        menu()

        try:
            secim = int(input("\nSeciminizi giriniz: "))

            if secim == 1:
                urun_ekle()

            elif secim == 2:
                urunleri_listele()

            elif secim == 3:
                if len(urunler) == 0:
                    print("Sepet bos.")
                else:
                    toplam = toplam_hesapla()
                    print("Toplam tutar:", toplam, "TL")

            elif secim == 4:
                fis_yazdir()

            elif secim == 5:
                urun_ara()

            elif secim == 6:
                urun_sil()

            elif secim == 7:
                fiyat_guncelle()

            elif secim == 8:
                adet_guncelle()

            elif secim == 9:
                sepeti_temizle()

            elif secim == 10:
                en_pahali_urun()

            elif secim == 11:
                en_ucuz_urun()

            elif secim == 12:
                urun_sayisi()

            elif secim == 13:
                indirim_bilgisi()

            elif secim == 14:
                program_bilgisi()

            elif secim == 15:
                print("Program kapatiliyor.")
                time.sleep(1)
                break

            else:
                print("1 ile 15 arasinda secim yapiniz.")

        except ValueError:
            print("Hatali giris yaptiniz.")
            print("Menu icin sayi girmeniz gerekiyor.")

        input("\nDevam etmek icin Enter tusuna basin.")


# Programi baslat
main()
# Bu satir aciklama satiridir.
# Aciklama satirlari programin calisma sonucunu degistirmez.
# Urun bilgileri urunler listesinde saklanir.
# Her urun icin ad, fiyat ve adet bilgisi tutulur.
# Fiyat bilgisi ondalikli sayi olabilir.
# Adet bilgisi tam sayi olarak girilir.
# Sepete urun eklemek icin ana menu kullanilir.
# Urunleri listele secenegi sepetteki urunleri gosterir.
# Toplam hesaplama fonksiyonu butun urunleri toplar.
# Indirim hesaplama fonksiyonu toplam tutari kullanir.
# Fis fonksiyonu alisveris bilgilerini ekrana yazdirir.
# Arama islemi urun adina gore yapilir.
# Buyuk ve kucuk harf farki aramada dikkate alinmaz.