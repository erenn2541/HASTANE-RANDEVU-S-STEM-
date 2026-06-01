def sozluk_yukle(dosya_adi, varsayilan):
    sozluk = varsayilan
    try:
        dosya = open(dosya_adi, "r", encoding="utf-8")
        satirlar = dosya.readlines()
        if len(satirlar) > 0:
            sozluk = {}
            for satir in satirlar:
                if satir.strip() != "":
                    parcalar = satir.strip().split("|")
                    sozluk[parcalar[0]] = parcalar[1]
        dosya.close()
    except FileNotFoundError:
        pass
    return sozluk

def sozluk_kaydet(dosya_adi, sozluk):
    dosya = open(dosya_adi, "w", encoding="utf-8")
    for anahtar, deger in sozluk.items():
        dosya.write(str(anahtar) + "|" + str(deger) + "\n")
    dosya.close()

def personel_yukle():
    personeller = {
        "101": ["doc123", "doktor"]
    }
    try:
        dosya = open("personeller.txt", "r", encoding="utf-8")
        satirlar = dosya.readlines()
        if len(satirlar) > 0:
            personeller = {}
            for satir in satirlar:
                if satir.strip() != "":
                    parcalar = satir.strip().split("|")
                    personeller[parcalar[0]] = [parcalar[1], parcalar[2]]
        dosya.close()
    except FileNotFoundError:
        pass
    return personeller

HASTA_DOSYASI = "hastalar.txt"
RANDEVU_DOSYASI = "randevular.txt"

hastalar = sozluk_yukle(HASTA_DOSYASI, {"12345678910": "sifre123"})
randevu_defteri = sozluk_yukle(RANDEVU_DOSYASI, {})
personeller = personel_yukle()

def randevu_al_fonksiyonu(tc_numarasi):
    print("\n--- RANDEVU ALMA EKRANI ---")
    gun = input("Hangi gün için randevu istiyorsunuz? : ")
    saat = input("Saat kaçta olsun? : ")

    randevu_bilgisi = gun + " gunu saat " + saat
    randevu_defteri[tc_numarasi] = randevu_bilgisi
    
    sozluk_kaydet(RANDEVU_DOSYASI, randevu_defteri)

    print("\nBaşarılı! Randevunuz alındı.")
    print("Sistemdeki tüm randevular :", randevu_defteri)

def ana_program():
    while True:
        print("\n=== HASTANE RANDEVU SİSTEMİNE HOŞ GELDİNİZ ===")
        print("1 - Hasta Girişi")
        print("2 - Personel Girişi")
        print("3 - Çıkış Yap")
        ana_secim = input("Lütfen işlem türünü seçiniz (1, 2 veya 3): ")

        if ana_secim == "1":
            print("\n--- HASTA GİRİŞ PANELİ ---")
            kayit_sorusu = input("Daha önceden kaydınız var mı? (E/H): ").upper()

            if kayit_sorusu == "E":
                tc = input("T.C. Kimlik No: ")
                sifre = input("Şifre: ")

                if tc in hastalar and hastalar[tc] == sifre:
                    print("\nGiriş Başarılı! Randevu alma ekranına yönlendiriliyorsunuz")
                    randevu_al_fonksiyonu(tc)
                else:
                    print("Hata: T.C. Kimlik No veya Şifre yanlış!")

            elif kayit_sorusu == "H":
                print("\n--- YENİ HASTA KAYDI ---")
                yeni_tc = input("Yeni T.C. Kimlik No belirleyin: ")
                yeni_sifre = input("Yeni şifre belirleyin: ")

                if "|" in yeni_tc or "|" in yeni_sifre:
                    print("Hata: Kimlik no veya şifre içerisinde '|' karakteri kullanılamaz!")
                else:
                    hastalar[yeni_tc] = yeni_sifre
                    sozluk_kaydet(HASTA_DOSYASI, hastalar)
                    print("Kaydınız başarıyla oluşturuldu! Lütfen ana menüden giriş yapınız.")

            else:
                print("Hatalı giriş yaptınız. Lütfen sadece 'E' veya 'H' harflerini kullanın.")

        elif ana_secim == "2":
            print("\n--- PERSONEL GİRİŞ PANELİ ---")
            p_kodu = input("Personel Kodunuz: ")
            p_sifre = input("Şifreniz: ")

            if p_kodu in personeller:
                dogru_sifre = personeller[p_kodu][0]
                rol = personeller[p_kodu][1]

                if p_sifre == dogru_sifre:
                    if rol == "doktor":
                        print(f"\nHoş geldiniz Doktor, {p_kodu}")
                        print("Yetki: Hasta randevularını görüntüleme ve hasta bilgisi düzenleme aktif.")
                        print(f"Mevcut Randevular: {randevu_defteri}")
                    elif rol == "teknik_servis":
                        print(f"\nHoş geldiniz Teknik Servis Personeli, {p_kodu}")
                        print("Yetki: Sistem bakımı modülü açıldı.")
                        print("UYARI: Gizlilik ihlali! Hasta kişisel verilerine erişim hakkınız YOKTUR.")
                else:
                    print("Hata: Personel şifresi yanlış!")
            else:
                print("Hata: Sistemde böyle bir personel kodu bulunamadı!")

        elif ana_secim == "3":
            print("\nSistemden çıkılıyor. Sağlıklı günler dileriz!")
            break 
        
        else:
            print("Geçersiz seçim yaptınız. Lütfen 1, 2 veya 3 tuşlayınız.")

if __name__ == "__main__":
    ana_program()