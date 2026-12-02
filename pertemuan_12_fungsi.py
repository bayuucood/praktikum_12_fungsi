# luas persegi panjang ke 1
panjang = 10
lebar = 7
luas = panjang * lebar 
print (luas)

# luas persegi panjang ke 2
panjang = 8
lebar = 6
luas = panjang * lebar 
print (luas)
print ()

# bisa dijalankan jika repetitif atau berulang solusinya adlaah FUNGSI
# aturan : mendefinisikan dengan menuliskan "def namaFungsi():"  # g boleh make spasi
#   badan fungsi 
#   return (optional)

# LuasPersegiPanjang() HARUS DIPANGGIL FUNGSINYA

def luasPersegiPanjang(panjang, lebar):
    luas = panjang * lebar
    print (f"luasnya adalah {luas}")
    # return

panjang = 10
lebar = 7

luasPersegiPanjang(panjang, lebar)
print ()

# versi lebih efisien
def luasPersegiPanjang(panjang, lebar): #optional panj lebarnya
    luas = panjang * lebar 
    print (f"luasnya adalah {luas}")
    # return

luasPersegiPanjang(10, 7)
luasPersegiPanjang(6, 5)
luasPersegiPanjang(8, 8)
print ()

## --- MEMBUAT FUNGSI ---
def say_hello(): # nek kie r wajib
    print (f"hello kitty") 

say_hello()
print ()

## --- MEMBUAT FUNGSI ---
def say_hello(nama): #parameter wajib jika berulang atau akeh anune datane apa ya iya mbok akwoakw
    print (f"hello {nama}") 

say_hello("bambang")
say_hello("lutfy")
print ()  

print ("12.1")
# LATIHAN 12.1 
## --- MEMBUAT FUNGSI ---
def hello_world():
# menampilkan hello world
    print("hello world")
    print("Kepada Fauzan Zein")
    print("Dan juga kepada Faza Biri Biri")

hello_world()
print ()

print ("PROGRAM 12.2")
# LATIHAN 12.2 FUNGSI DENGAN ARGUMEN
## def nama_fungsi(argumen)

# Badan fungsi
def hello_world(nama):
#fungsi hello world menerima
    print(f"Selamat datang di Dunia, {nama}")

hello_world("ucup")

def tambah(angka_1, angka_2):
# fungsi tambah
    hasil = angka_1 + angka_2
    print(f"{angka_1} + {angka_2} = {hasil}")

tambah(1,8)

def say_hi(list_peserta):
#fungsi say hi
    data_peserta = list_peserta.copy()
    for peserta in data_peserta:
        print(f"Selamat datang {peserta}")

kumpulan_mahasiswa = ["Budi", "Tono", "Joko"]
say_hi(kumpulan_mahasiswa)
print ()

# LATIHAN 12.3 FUNGSI DENGAN RETURN
print ("PROGRAM 12.3")
# fungsi kuadrat
def kuadrat(input_angka):
    output_kuadrat = input_angka ** 2
    return output_kuadrat

y = kuadrat(5)
print(y)

print(kuadrat(6))
print ()

z = 10 + kuadrat(7)
print(z)

def fungsi_tambah(angka_1, angka_2):
# fungsi return dengan multi input
    return angka_1 + angka_2

a = fungsi_tambah(10, 8)
print(a)
print ()

def operasi_matematika(angka_1, angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2

    return tambah,kurang,kali,bagi

k,l,m,n = operasi_matematika(9,5)

print(f"Hasil tambah = {k}")
print(f"Hasil kurang = {l}")
print(f"Hasil kali = {m}")
print(f"Hasil bagi = {n}")
print ()


# PROGRAM 12.4 DEFAULT ARGUMEN DAN FUNGSI
print ("PROGRAM 12.4")

# contoh 1
def say_hello(nama = "Ojul"):
    print(f"Hello {nama}")

say_hello("Ucup")
say_hello()
print ()

# contoh 2
def sapa_dia(nama, pesan = "Apa kabar?"):
# fungsi dengan satu input biasa, dan satu default arg
    print(f"hai {nama}, {pesan}")

sapa_dia("Nanda","Selamat pagi")
sapa_dia("Budi")
print ()

# contoh 3
def hitung_pangkat(angka, pangkat):
    hasil = angka**pangkat
    return hasil

print(hitung_pangkat(2,4))

hasil = hitung_pangkat(pangkat=3, angka=5)
print(hasil)
print ()

# contoh 4
def faktorial(input_1=1,input_2=2,input_3=3,input_4=4):
    hasil = input_1 * input_2 * input_3 * input_4
    return hasil

print(faktorial())
print(faktorial(input_3 = 10))
print ()

print  ("TAMBAHAN DARI PAK ICHWAN")
# fungsi + return

def luasLingkaran(jari):
    phi = 3.14
    luas = phi * (jari * jari)
    # print (f"luas lingkaran {luas})
    return luas
 
luas = luasLingkaran(10)

luasAkhir = luas * 2
print (f"luas lingkaran akhir {luasAkhir}")

# PUNYA BANYAK TUJUAN PA IWAN
def operasimatematik (bil_1, bil_2):
    tambah = bil_1 + bil_2
    kurang = bil_1 - bil_2
    kali = bil_1 * bil_2
    bagi = bil_1 / bil_2

    return tambah, kurang, kali, bagi
print ("udah di modul wkwkw")
print ()



def halo(nama = "ucub"):
    print ("apa kabar? {nama}")

halo ("ucub")
halo ("ayamkentut") #salahh jir akowakwa