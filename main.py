import random

# SABİTLER
HIDDEN_NUMBER = random.randint(1, 100)
MAX_LIVES = 5

can = 5

print(f"--- SAYI TAHMİN OYUNU {MAX_LIVES} Hak ---")

while True:
    try:
        guess_input = input("1-100 arası bir sayı girin (Çıkış 'q'): ").strip().lower()

        # Çıkış kontrolü
        if guess_input == "q":
            print("Pes Ettin. Oyun Bitti.")
            break

        guess = int(guess_input)

        # KAZANMA DURUMU (En başa koyduk, en temiz yol)
        if guess == HIDDEN_NUMBER:
            print(f"Tebrikler. Sayı {HIDDEN_NUMBER} idi, bildin.")
            break

        # YANLIŞ TAHMİN BLOĞU. (Buraya geldiyse yanlış bilmiştir)
        can -= 1 # Canı düşürdük (Tek bir yerde yazıyor DRY prensibi)

        # 1. Önce oyun bitti mi diye bakalım

        if can == 0:
            print(f"Kaybettin! Hakkın kalmadı. Sayı {HIDDEN_NUMBER} idi.")
            break

        # 2. Oyun bitmediyse ipucu verelim
        if guess < HIDDEN_NUMBER:
            print(f"Daha BÜYÜK bir sayı gir. (Kalan can: {can})")

        else:
            print(f"Daha küçük bir sayı gir. (Kalan can: {can})")

    except ValueError:
        print("Hata: Lütfen geçerli bir sayı girin.")
