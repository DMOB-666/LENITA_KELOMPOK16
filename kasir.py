print("********************************************************** \n*    .        .                       .       .    ,     * \n*    |        |                       |     .'|   /      * \n*    |.-. .-. | .-. .--.--. .,-.  .-. |.-.    |  /-.     * \n*    |-.'(.-' |(   )|  |  | |   )(   )|-.'    | (   )    * \n*    '  `-`--'`-`-' '  '  `-|`-'  `-' '  `- '---'`-'     * \n*                           |                            * \n*                           '                            * \n********************************************************** \n")

print(" ")
print("Program Keranjang Toko Retro")


barang_toko = [
    ["Game Boy", 150000, 5],
    ["ROM Mario", 200000, 3],
    ["Joystick xbox", 120000, 0],
    ["TV Tabung", 350000, 2],
    ["ROM Megaman", 100000, 1],
    ["SNES", 400000, 6],

]

def hitung_diskon(total):
    if total > 300000:
        return total * 0.05
    return 0

def tampilkan_barang():
    print("\nDaftar Barang:")
    for i in range(len(barang_toko)):
        if barang_toko[i][2] > 0:
            status = f"{barang_toko[i][2]}"
        else:
            status = "Kosong"
        print(f"{i+1}. {barang_toko[i][0]}, Harga: Rp{barang_toko[i][1]}, Stok: {status}")

# Class dengan method
class Keranjang:
    def __init__(self):
        self.total_belanja = 0
        self.isi = []

    def tambah_barang(self, index_barang):
        if index_barang < 1 or index_barang > len(barang_toko):
            print("Nomor barang tidak valid.")
            return
        barang = barang_toko[index_barang - 1]
        if barang[2] > 0:
            self.isi.append(index_barang - 1)
            self.total_belanja += barang[1]
            barang[2] -= 1
            print(f"{barang[0]} berhasil ditambahkan ke isi.")
        else:
            print(f"{barang[0]} sedang kosong.")

    def hapus_barang(self, index_barang):
        if index_barang - 1 in self.isi:
            self.isi.remove(index_barang - 1)
            barang = barang_toko[index_barang - 1]
            self.total_belanja -= barang[1]
            barang[2] += 1
            print(f"{barang[0]} berhasil dikeluarkan dari isi.")
        else:
            print("Barang tidak ada di isi.")

    def checkout(self):
        diskon = hitung_diskon(self.total_belanja)
        total_akhir = self.total_belanja - diskon
        print("")
        print("=======================================================================")
        print("")
        print("""
                                                                                 
         __  ___  __                __   ___                          
        /__`  |  |__) |  | |__/    |__) |__  |     /\\  |\\ |    |  /\\  
        .__/  |  |  \\ \\__/ |  \\    |__) |___ |___ /~~\\ | \\| \\__/ /~~\\ 
                                                              

        """)
        print("")
        print("=======================================================================")
        print("")
        print("list barang yang dibeli")
        for i in self.isi:
            print(f"- {barang_toko[i][0]} dengan Harga: Rp{barang_toko[i][1]}")
        if not self.isi:
            print("- gak beli apa apa")
            print("- ngapain lu kesini")
        print("")
        print(f"Total belanja: Rp{self.total_belanja}")
        print(f"Diskon: Rp{diskon}")
        print(f"Total akhir: Rp{total_akhir}")
        print("Terima kasih telah berbelanja di Toko Retro!")
        print("=======================================================================")
    
    def jumlah_barang(self):
        return len(self.isi)

    def tampilkan_isi(self):
        print("\nIsi Keranjang:")
        if not self.isi:
            print("Keranjang kosong.")
            return
        for i in self.isi:
            print(f"- {barang_toko[i][0]} dengan Harga: Rp{barang_toko[i][1]}")
        print(f"Total sementara: Rp{self.total_belanja}")

keranjang = Keranjang()

while True:
    tampilkan_barang()
    keranjang.tampilkan_isi()
    print("Menu:")
    print("1. Tambah barang ke isi")
    print("2. Hapus barang dari isi")
    print("3. Checkout")
    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        nomor = input("Masukkan nomor barang yang ingin dibeli: ")
        if int(nomor) <= len(barang_toko) and int(nomor) > 0:
            keranjang.tambah_barang(int(nomor))
        else:
            print("Input tidak valid.")
    elif pilihan == "2":
        if not keranjang.jumlah_barang():
            print("*************************************")
            print("catatan:")
            print("kosong kok mau ada yang dihapus")
            print("*************************************")
        else:
            nomor = input("Masukkan nomor barang yang ingin dikeluarkan dari isi (sesuai nomor di daftar barang): ")
            if int(nomor) <= len(barang_toko) and int(nomor) > 0:
                keranjang.hapus_barang(int(nomor))
            else:
                print("Input tidak valid.")
    elif pilihan == "3":
        break
    else:
        print("Pilihan tidak valid.")

keranjang.checkout()
