def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("Pembagian dengan nol tidak diperbolehkan.")
    return a / b


def minta_angka(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Input tidak valid, masukkan angka.")


def tampilkan_menu():
    print()
    print("=== Menu ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("0. Keluar")


def main():
    operasi = {
        "1": ("Tambah", tambah),
        "2": ("Kurang", kurang),
        "3": ("Kali", kali),
        "4": ("Bagi", bagi),
    }

    print("=== Selamat datang di Kalkulator Py ===")

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-4): ").strip()

        if pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break

        if pilihan not in operasi:
            print("Pilihan tidak valid, coba lagi.")
            continue

        nama, fungsi = operasi[pilihan]
        a = minta_angka("Masukkan angka pertama: ")
        b = minta_angka("Masukkan angka kedua: ")

        try:
            hasil = fungsi(a, b)
        except ValueError as error:
            print(f"Error: {error}")
            continue

        print(f"Hasil {nama.lower()}: {hasil:g}")


if __name__ == "__main__":
    main()
