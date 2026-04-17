print("kasir")

t=0
while True:
    x=input()
    y=input()
    z=input()
    t=t+int(y)*int(z)
    print(int(y)*int(z))
    k=input()
    if k=="n":
        break

print(t)print("=== PROGRAM KASIR ===")

total_belanja = 0

while True:
    nama_barang = input("Nama barang: ")
    
    try:
        harga = int(input("Harga: "))
        jumlah = int(input("Jumlah: "))
    except ValueError:
        print("Input harus berupa angka untuk harga dan jumlah!")
        continue

    subtotal = harga * jumlah
    total_belanja += subtotal

    print(f"Subtotal {nama_barang}: {subtotal}")

    lanjut = input("Tambah barang lagi? (y/n): ").lower()
    if lanjut == "n":
        break

print("\n=== PEMBAYARAN ===")
print(f"Total belanja: {total_belanja}")

while True:
    try:
        bayar = int(input("Masukkan uang bayar: "))
        if bayar < total_belanja:
            print("Uang kurang, silakan masukkan lagi.")
        else:
            kembalian = bayar - total_belanja
            print(f"Kembalian: {kembalian}")
            break
    except ValueError:
        print("Input harus berupa angka!")

print("Terima kasih sudah berbelanja!")

u=input()
if int(u)>=t:
    print(int(u)-t)
else:
    print("kurang")