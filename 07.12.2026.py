class NesneAlanCevreHesabi:
    PI=3.14
    """
    Kullanıcı tarafından girilennesne adı ile o 
nesnenin
    alan ve çevre hesaplamaları mevcut metodlar
ile yapılır.
    """

    def __init__(self,nesne="daire"):
        self.nesne=nesne
        self.kullanici_kontrol_et()
        
    def kare_alan(self,uzunluk):
        """
        Karenin alanını hesaplar
        """
        return uzunluk**2
    
    def kare_cevre(self,uzunluk):
        return uzunluk*4
    
    def daire_cevre(self,yari_cap):
        return 2 * self.PI * yari_cap 

    def daire_alan(self,yari_cap):
        return self.PI * yari_cap **2

    def dikdortgen_cevre(self, boy, en):
        return 2 * boy + 2 * en

    def dikdortgen_alan(self, en, boy):
        return en*boy

    def paralelkenar_cevre(self,kenar1,kenar2):
        return 2 *(kenar1+kenar2)

    def paralelkenar_alan(self,taban,yukseklik):
        return taban * yukseklik

    def eskenar_dortgen_cevre(self,kenar):
        return 4 * kenar

    def eskenar_dortgen_alan(self,kosegen1,kosegen2):
        return (kosegen1 * kosegen2)/2

    def kullanici_kontrol_et(self):
        if self.nesne == "kare":
            uzunluk = float(input("Lütfen kare uzunluğunu giriniz: "))
            alan = self.kare_alan(uzunluk)
            cevre = self.kare_cevre(uzunluk)
            print(f"Kare alan ve çevre hesaplandı: Alan:{alan},Çevre:{cevre}")

        elif self.nesne == "daire":
            yari_cap = float(input("Dairenin yarı çapını giriniz...:"))
            alan = self.daire_alan(yari_cap)
            cevre = self.daire_cevre(yari_cap)
            print(f"Dairenin alanı: {alan}, çevresi: {cevre}")

        elif self.nesne == "dikdörtgen":
            en = float(input("Lütfen Dikdörtgen Enini Giriniz: "))
            boy = float(input("Lütfen Dikdörtgen Boyunu Giriniz: "))
            alan = self.dikdortgen_alan(en, boy)
            cevre = self.dikdortgen_cevre(boy, en)

            print(f"Diktörtgen hesaplandı: Alan: {alan} , Çevre: {cevre}")


        elif self.nesne == "paralelkenar":
            kenar1 = float(input("1.Kenari Giriniz: "))
            kenar2 = float(input("2.Kenari Girniz: "))
            taban = float(input("Taban Uzunluğunun Giriniz: "))
            yukseklik = float(input("Yüksekliği Giriniz: "))
            alan = self.paralelkenar_alan(taban, yukseklik)
            cevre = self.paralelkenar_cevre(kenar1, kenar2)
            print(f"Paralelkenar Hesaplandi: Alan {alan}, Çevre {cevre} ")

        elif self.nesne == "eskenar_dortgen":
            kenar = float(input("Kenar Uzunluğunu Giriniz: "))
            kosegen1 = float(input("Lütfen 1.Kosegen Giriniz: "))
            kosegen2 = float(input("Lütfen 2.Kosegen Giriniz: "))
            alan = self.eskenar_dortgen_alan(kosegen1,kosegen2)
            cevre = self.eskenar_dortgen_cevre(kenar)
            print(f"Eşkenar dörtgen hesaplandı: Alan: {alan}, Çevre: {cevre}")

nesne_alan = NesneAlanCevreHesabi(nesne="kare")
nesne_alan = NesneAlanCevreHesabi(nesne="daire")
nesne_alan = NesneAlanCevreHesabi(nesne="dikdörtgen")
nesne_alan = NesneAlanCevreHesabi(nesne="paralelkenar")
nesne_alan = NesneAlanCevreHesabi(nesne="eskenar_dortgen")

print("Nesne oluştu" + "*" * 59)
             
