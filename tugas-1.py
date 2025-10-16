#Input Data Karyawan
nama = input("Masukkan Nama : ")
golongan = int(input("Golongan Jabatan (1,2,3) : "))
pendidikan = input("Pendidikan (SMA/D3/S1) : ")
jam_kerja = int(input("Jumlah Jam Kerja : "))

#Gaji Pokok Tetap
gaji_pokok = 2000000

#Tunjangan Jabatan
if golongan == 1:
    tunjangan_jabatan = 250000
elif golongan == 2:
    tunjangan_jabatan = 500000
elif golongan == 3:
    tunjangan_jabatan = 750000
else:
    tunjangan_jabatan = 0

#Tunjangan Pendidikan
if pendidikan.upper() == "SMA":
    tunjangan_pendidikan = 300000
elif pendidikan.upper() == "D3":
    tunjangan_pendidikan = 500000
elif pendidikan.upper() == "S1":
    tunjangan_pendidikan = 700000
else:
    tunjangan_pendidikan = 0

#Hitung honor lembur (jam kerja lebih dari 160)
if jam_kerja > 160:
    honor_lembur = (jam_kerja - 160) * 20000
else:
    honor_lembur = 0

#Total gaji
total_gaji = gaji_pokok + tunjangan_jabatan +tunjangan_pendidikan + honor_lembur

#Output
print("\nLayar Keluaran")
print(f"Karyawan yang bernama {nama}")
print("Honor yang diterima : ")
print(f"    Tunjangan Jabatan       : Rp {tunjangan_jabatan:,}")
print(f"    Tunjangan Pendidikan    : Rp {tunjangan_pendidikan:,}")
print(f"    Honor Gaji              : Rp {honor_lembur:,}")
print(f"\n  Total Gaji              : Rp {total_gaji:,}")