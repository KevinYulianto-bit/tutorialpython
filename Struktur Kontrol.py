#1. Pencabangan Sederhana
print("\n1. Pencabangan Sederhana (if)")
umur = 18
if umur >= 17:
    print(f"Umur kamu sudah {umur} tahun, kamu sudah bisa membuat KTP")
#############################################################

#2. Pencabangan If-Elif-Else untuk Grade Nila1
print("\n2. Grade Nilai dengan If-Elif-Else")
skor = 100
if  skor >= 95:
    grade = "A"
elif skor >= 85:
    grade = "B"
elif skor >= 75:
    grade = "C"
elif skor >= 65:
    grade = "D"
else:
    grade = "E"
    print(f"Skor{skor}mendapat grade: {grade}")


cuaca = "cerah"
if cuaca == "cerah":
    print("Ajak Keluarga Piknik di Tamanraya")
elif cuaca == "hujan":
    print("Main Video Game di Rumah")
else:
    print("cuaca Berawan, maka jalan-jalan saja")