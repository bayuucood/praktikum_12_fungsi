import math
# a. Fungsi menghitung luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
  return panjang * lebar


# b. Fungsi menghitung volume persegi panjang (balok)
def volume_persegi_panjang(panjang, lebar, tinggi):
  return panjang * lebar * tinggi


# c. Fungsi menghitung luas lingkaran
def luas_lingkaran(jari_jari):
  return math.pi * (jari_jari**2)


# d. Fungsi menghitung volume bola
def volume_bola(jari_jari):
  return (4 / 3) * math.pi * (jari_jari**3)


# --- Program Utama (Input & Output) ---
print("=== PROGRAM MENGHITUNG BANGUN DATAR & RUANG ===")

# a. Luas Persegi Panjang
print("\na. Menghitung Luas Persegi Panjang")
p1 = float(input("Masukkan panjang: "))
l1 = float(input("Masukkan lebar: "))
print(f"Luas persegi panjang = {luas_persegi_panjang(p1, l1):.2f}")

# b. Volume Persegi Panjang (Balok)
print("\nb. Menghitung Volume Persegi Panjang (Balok)")
p2 = float(input("Masukkan panjang: "))
l2 = float(input("Masukkan lebar: "))
t2 = float(input("Masukkan tinggi: "))
print(f"Volume persegi panjang = {volume_persegi_panjang(p2, l2, t2):.2f}")

# c. Luas Lingkaran
print("\nc. Menghitung Luas Lingkaran")
r1 = float(input("Masukkan jari-jari lingkaran: "))
print(f"Luas lingkaran = {luas_lingkaran(r1):.2f}")

# d. Volume Bola
print("\nd. Menghitung Volume Bola")
r2 = float(input("Masukkan jari-jari bola: "))
print(f"Volume bola = {volume_bola(r2):.2f}")