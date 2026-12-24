^#siber_ gvenlik katmanı 
sistem_parolası="fatih1435"
dogrulama_kodu=5532

girilen_parola=input("sistem parolasını giriniz..")

if girilen_parola==sistem_parolası
    print("1.aşama doğrulandı..")

girilen_kod=input("telefon kodu:")

   if(girilen_kod==dogrulama_kodu):
    print("2. aşama doğrulandı")
    else:
        print("2.aşama hatası !!")
else        
        print("erişim engellendi..!")
