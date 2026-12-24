print("===kod asistan sistemine hoşgeldiniz..===")
kullanici_adi=input("lütfen adınızı giriniz:")
print(kullanici_adi;"giriş başarılı lütfenseçim yapınız")

print("1- siber güvenlik ve kimlik dogrulama")
print("2-kararlı vücut kitle index hesaplama")
print("3-sistem sürüm bilgisi ve çıkıs")

seçim=input("\n seçiminiz 1 /2 /3")
if(seçim==="1"):
    print ("güvenlik modu aktif")
    kullanici_turu=input("kullanıcı türünü giriniz:(yonetici\misafir)
    
    if(kullanici_turu=="yonetici"):
        print("tam yetki sağlandı, tüm kaynaklar açık")
    elif(kullanici_turu=="misafir)":
        print("kısıtlı yetki, okuma modu")
else:
    print("tanımasız giriş,güvenlik devrede..")

elif secim=="2":
    print("vücut kitle indeksi hesaplayıcı aktif")
kilo=float(input("kilonuzu giriniz(kg)"))
boy=float(input(boyunuzu giriniz (örn:1,75))
vki=kilo/(boy**2)

print("hesaplama indeks,vki")
if(vki<18.5):
    print("durum standart")
elif(18.5<=vki<25):
    print("tebrikler,standart değer")
else:
    print("standart değer üzerindesiniz")
elif secim=="3":
    print("sistemden cıkılıyor: github v0.3 kararlı")
else:
    print("hatalı seçim..!")