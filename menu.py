"""ana menu işlemleri
Kullanıcı seçimlerini kontrol eder
"""

import time

class Menu:

    def __init__(self, market):
        self.market = market

    def baslik(self):
        print("\n" + "=" * 40)
        print("       MARKET ALISVERIS SISTEMI")
        print("=" * 40)

    def menu(self):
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

    def main(self):
        print("Market programina hos geldiniz.")
        time.sleep(1)

        while True:
            self.baslik()
            self.menu()

            secim = int(input("\nSeciminizi giriniz: "))

            if secim == 1:
                self.market.urun_ekle()

            elif secim == 2:
                self.market.urunleri_listele()

            elif secim == 3:
                if len(self.market.urunler) == 0:
                    print("Sepet bos.")
                else:
                    toplam = self.market.toplam_hesapla()
                    print("Toplam tutar:", toplam, "TL")

            elif secim == 4:
                self.market.fis_yazdir()

            elif secim == 5:
                self.market.urun_ara()

            elif secim == 6:
                self.market.urun_sil()

            elif secim == 7:
                self.market.fiyat_guncelle()

            elif secim == 8:
                self.market.adet_guncelle()

            elif secim == 9:
                self.market.sepeti_temizle()

            elif secim == 10:
                self.market.en_pahali_urun()

            elif secim == 11:
                self.market.en_ucuz_urun()

            elif secim == 12:
                self.market.urun_sayisi()

            elif secim == 13:
                self.market.indirim_bilgisi()

            elif secim == 14:
                self.market.program_bilgisi()

            elif secim == 15:
                print("Program kapatiliyor.")
                time.sleep(1)
                break

            else:
                print("1 ile 15 arasinda secim yapiniz.")

            input("\nDevam etmek icin Enter tusuna basin.")
