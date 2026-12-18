#!/usr/bin/env python3
# Sonsuz Gecikme Makinesi v1.0
# Ciddi bir bilimsel araçtır. Şaka değildir.

import time
import random

def sonsuz_gecikme(islem):
    print(f"\nİşlem alındı: '{islem}'")
    print("Hesaplamalar başlatılıyor... (bu biraz sürebilir)")
    
    gecikme = 1
    mesajlar = [
        "Lütfen bekleyiniz...",
        "Sistem yükleniyor...",
        "Bürokratik onay bekleniyor...",
        "Kuantum durumları çözülüyor...",
        "Bir dakika sonra tekrar deneyiniz...",
        "Hala çalışıyor, merak etmeyin...",
        "Sonuçlar neredeyse hazır..."
    ]
    
    while True:
        print(f"[{gecikme} saniye geçti] {random.choice(mesajlar)}")
        time.sleep(gecikme)
        gecikme *= 2  # her seferinde iki katına çıkar
        if gecikme > 1000000:
            print("Uyari: Gecikme evrenin yasini asti. Devam ediliyor...")

if __name__ == "__main__":
    print("=== SONSUZ GECİKME MAKİNESİ ===")
    print("Herhangi bir şey yazın. Asla bitmeyecek.")
    islem = input("Ne yapmak istiyorsunuz? ")
    sonsuz_gecikme(islem)

# gizli not: kayyumlar da asla acele etmez
