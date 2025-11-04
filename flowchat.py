a = int(input("masukkan nilai a: "))
b = int(input("masukkan nilai b: "))
c = int(input("masukkan nilai c: "))

if a>b and a>c:
    print(f"nilai a terbesar: {a}") 
elif b>c:
    print(f"nilai b terbesar: {b}")
elif c>b:
    print(f"nilai c terbesar: {c}")
else:
    print("Kondisi tidak terpenuhi")

print("1.Suara Bel Pintu")
print("2.Suara Bel Telepon")
print("3.Suara Bel Alarm")

suara = int(input("Pilih suara terdengar? "))
if suara == 1:
    print("Suara Bel Pintu")
    print("Liat orang di depan pintu")
elif suara == 2:
    print("Suara Bel Telepon")
else:
    print("Suara Bel Alarm") 

