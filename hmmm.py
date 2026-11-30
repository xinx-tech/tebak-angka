def menu_utama():
    print("\n==============================")
    print("       GAME TEBAK ANGKA")
    print("==============================")
    print("1. Mulai Game")
    print("2. Cara Bermain")
    print("3. Keluar")
    print("==============================")


def cara_bermain():
    print("\n=== CARA BERMAIN ===")
    print("Komputer akan memilih angka dari 1-100.")
    print("Kamu harus menebak angka tersebut.")
    print("Kamu memiliki 7 kali percobaan.")
    print("Komputer akan memberi petunjuk")
    print("apakah tebakan terlalu besar atau kecil.")


def main():
    while True:
        menu_utama()
        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            print("\nGame akan segera dimulai!")

        elif pilihan == "2":
            cara_bermain()

        elif pilihan == "3":
            print("\nTerima kasih telah bermain!")
            break

        else:
            print("\nPilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()