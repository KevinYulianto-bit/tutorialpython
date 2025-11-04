#STRUKTUR PERULANGAN ( LOOP )

for i in range(5):
    print(i)
    a=int(input("Masukkan nilai.Min: "))
    N = int(input("Masukkan nilai.Max: "))
    for i in range(a, N):
        print(i)
#####################################################################
min=int(input("Masukkan nilai.Min: "))
max=int(input("Masukkan nilai.Max: "))
kelipatan=int(input("Masukkan nilai.Kelipatan: "))
for i in range(0, 10, 2):
    print(i)

j_vokal=0
vokal = "aiueoAIUEO"
Kata = input("APA KATA DUNIA")
for char in ("kata"):
    if char.lower() in vokal :
        print(char)

j_vokal+=1
print("Jumlah huruf vokal adalah:", j_vokal)