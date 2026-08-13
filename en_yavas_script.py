#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EVRENİN EN YAVAŞ PYTHON SCRİPTİ
Bu kod, bilinen evrendeki en yavaş ve en felsefi Python scriptidir.
Amacı: Hiçbir şey yapmamak. Ama bunu mümkün olan en yavaş ve en ciddi şekilde yapmak.
"""

import time
import sys

def yavas_yaz(metin, bekleme=2.5):
    """Her harfi evrenin hızına uygun şekilde yazar."""
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(bekleme)
    print()  # satır sonu

def felsefi_bekleme(saniye):
    """Beklerken derin düşünceler üretir."""
    dusunceler = [
        "Zaman... nedir ki zaman?",
        "Belki de bu bekleme aslında bir illüzyon...",
        "Evren genişliyor, ben de bekliyorum...",
        "Bir saniye, sonsuzluğun bir parçasıdır.",
        "Bu script neden bu kadar yavaş? Çünkü öyle olması gerekiyor."
    ]
    for i in range(saniye):
        print(f"[{i+1}/{saniye}] {dusunceler[i % len(dusunceler)]}")
        time.sleep(1)

def main():
    print("=" * 60)
    print("EVRENİN EN YAVAŞ PYTHON SCRİPTİ BAŞLATILIYOR...")
    print("=" * 60)
    time.sleep(3)
    
    yavas_yaz("Merhaba, ben evrendeki en yavaş scriptim.", bekleme=0.8)
    time.sleep(2)
    
    print("\nŞimdi 1 + 1 hesaplayacağım. Lütfen sabırlı olun...")
    felsefi_bekleme(5)
    
    print("\nHesaplama başladı...")
    time.sleep(4)
    print("Hâlâ hesaplıyorum...")
    time.sleep(6)
    print("Neredeyse bitti...")
    time.sleep(3)
    
    yavas_yaz("Sonuç: 2", bekleme=1.5)
    time.sleep(2)
    
    print("\nAma aslında... sonuç 2 miydi? Yoksa 42 miydi?")
    time.sleep(3)
    print("Hayır. Kesinlikle 2. Çünkü matematik yalan söylemez.")
    time.sleep(2)
    
    print("\n" + "=" * 60)
    print("SCRIPT BAŞARIYLA HİÇBİR ŞEY YAPMADAN SONA ERDİ.")
    print("Teşekkürler. Bir daha çalıştırmayın. Lütfen.")
    print("=" * 60)

if __name__ == "__main__":
    main()
