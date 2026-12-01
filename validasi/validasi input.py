def input_angka(prompt):
    while True:
        try:
            angka = int(input(prompt))

            if 1 <= angka <= 100:
                return angka
            else:
                print("Masukkan angka antara 1-100!")

        except ValueError:
            print("Input harus berupa angka!")

def bermain_lagi():
    jawaban = input("Mau bermain lagi? (y/n): ").lower()

    if jawaban == "y":
        return True
    else:
        return False