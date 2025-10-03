print("\n1. PERBANDINGAN ANGKA:")
print("-"*25)
a = 10
b = 10
c = 20
print(f"a ={a}, b = {b}, c= {c}")
print(f"a == b:{a==b}");
print(f"a != b:{a!=b}");
print(f"a == c:{a==c}");
print(f"a != c:{a!=c}");

#################################################################################
suhu = 30
kelembapan = 70

if suhu > 28 and kelembapan > 60:
    print("Hari ini panas dan lembab")
else:
    print("Cuaca Cukup Nyaman")

#################################################################################
username = "admin"
password = "admin2207"

username = input("Masukkan Username: ").strip()
password = input("Masukkan Password: ").strip()

if username == "admin" and password == "admin2207":
    print("Login Berhasil")
else:
    print("Username atau Password Salah.")

is_logged_in = False

if not is_logged_in:
    print("Silakan login untuk melanjutkan.")
else:
    print("Selamat datang kembali!")

#################################################################################
suhu = 35
angin_kencang = True

if suhu > 30 or angin_kencang:
    print("Cuaca Ekstrem, tetap waspada!")
else:
    print("Cuaca Normal, nikmati harimu!")

kalimat = "Belajar Python itu menyenangkan"
if "Python" in kalimat:
    print("Kata 'Python' ditemukan dalam kalimat.")
else:
    print("Kata 'Python' tidak ditemukancl.")

#################################################################################
daftar_belanja= ["apel", "pisang", "jeruk"]
if "garam" not in daftar_belanja:
    print("Garam belum dibeli.")
else:
    print("Garam sudah ada dalam daftar belanja.")

#################################################################################
data = None

if data is None:
    print("Data belum diisi.")
else:
    print("Data sudah tersedia.")

#################################################################################
a =[1,2,3]
b =[1,2,3]

if a is b:
    print("a dan b adalah objek yang berbeda.")
else:
    print("a dan b adalah objek yang sama.")

#################################################################################
nama = "Kevin"
umur = 21
print(nama)
print(umur)

skor = 50
skor += 20
print("Skor akhir:", skor)

stok_barang = 100
stok_barang -= 15
print("Stok barang tersisa:", stok_barang)

pesan = "Halo sayang,"
pesan += " selamat pagi!"
print(pesan)

#################################################################################
FUNGSI FOR WELL DO ( MINGGU SELANJUTNYA)