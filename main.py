maks_m = 100
 
n, m = input("").split(" ")
n, m = int(n), int(m)
 
baris_1 = [int(x) for x in input().split()][0:n]
baris_2 = [int(x) for x in input().split()][0:n]
 
total = 0
for i in range(len(baris_1)):
  if x <= m:
    m += 1
    total += baris_2[]
 
 
print(total)

# penjelasan
# 1. buat sebuah variable (cth. n) digunakan untuk input jumlah lawan
# 2. buat sebuah variable (cth. m) digunakan untuk input kekuatan sekarang
# 3. buat sebuah variable (cth. baris_1) digunakan untuk input list kekuatan lawan
# 4. buat sebuah variable (cth. baris_2) digunakan untuk input list kekuatan yg bisa diperoleh
# 5. looping variable baris_1 dengan variable i sebagai index
# 6. di dalam looping, buat sebuah variable (x) untuk menyimpan angka baris_1 pada index (i)
# 7. lakukan pengecakan apakah x <= m
# 8. jika True, maka tambahkan m dengan angka pada baris_2 pada index (i) => m += baris_2[i]
# 9. setelah looping selesai, print m untuk menampilkan total keterampilan sekarang