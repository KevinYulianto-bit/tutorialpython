print("/n Vending Machine")
print("="*30)
print(f"Menu")
print("1. Air Mineral")
print("2. Jus Jeruk")
print("3. Kopi")
print("4. Teh Manis")
input = input("Masukkan No 1-4= ")
if input.isdigit():
    input = int(input)
if input==1:
    print(f"Air Mineral")
elif input==2:
    print(f"Jus Jeruk")
elif input==3:
    print(f"Kopi")
elif input==4:
    print(f"Teh Manis")
else:
    print("Menu Belum Tersedia")
