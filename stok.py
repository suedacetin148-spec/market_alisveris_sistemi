"""Stok yönetimi işlemleri."""


class Stok:

    def __init__(self, market, kritik_sinir=2):
        self.market = market
        self.kritik_sinir = kritik_sinir

    def stok_listele(self):
        print("\n--- STOK DURUMU ---")
        if not self.market.urunler:
            print("Urun bulunamadi.")
            return

        for urun in self.market.urunler:
            print(f"- {urun['ad']}: {urun['adet']} adet")

    def stok_guncelle(self):
        print("\n--- STOK GUNCELLEME ---")
        if not self.market.urunler:
            print("Guncellenecek urun bulunamadi.")
            return

        aranan = input("Stogu guncellenecek urun adi: ").strip().lower()
        for urun in self.market.urunler:
            if urun["ad"].lower() == aranan:
                try:
                    yeni_adet = int(input("Yeni stok miktarini giriniz: "))
                    if yeni_adet < 0:
                        print("Stok miktari negatif olamaz.")
                        return
                    urun["adet"] = yeni_adet
                    print(f"{urun['ad']} stok miktari {yeni_adet} olarak guncellendi.")
                except ValueError:
                    print("Lutfen gecerli bir tam sayi giriniz.")
                return

        print("Urun bulunamadi.")

    def kritik_stok(self):
        print(f"\n--- KRITIK STOKLAR (<= {self.kritik_sinir}) ---")
        if not self.market.urunler:
            print("Urun bulunamadi.")
            return

        bulunan = False
        for urun in self.market.urunler:
            if 0 < urun["adet"] <= self.kritik_sinir:
                print(f"- {urun['ad']}: {urun['adet']} adet")
                bulunan = True

        if not bulunan:
            print("Kritik seviyede urun yok.")

    def stoksuz_urunler(self):
        print("\n--- STOKTA OLMAYAN URUNLER ---")
        if not self.market.urunler:
            print("Urun bulunamadi.")
            return

        bulunan = False
        for urun in self.market.urunler:
            if urun["adet"] == 0:
                print(f"- {urun['ad']}")
                bulunan = True

        if not bulunan:
            print("Stokta olmayan urun yok.")

    def toplam_stok(self):
        print("\n--- TOPLAM STOK ---")
        toplam = sum(urun["adet"] for urun in self.market.urunler)
        print(f"Toplam stok miktari: {toplam} adet")