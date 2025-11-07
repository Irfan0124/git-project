import numpy as np

keuntungan = np.array([250, 300, 280, 310, 260, 400, 350, 330, 370, 290, 310, 420, 390, 280])

rata_rata = np.mean(keuntungan)

tertinggi = np.max(keuntungan)
terendah = np.min(keuntungan)

hari_tertinggi = np.argmax(keuntungan) + 1  
hari_terendah = np.argmin(keuntungan) + 1

print("Data Keuntungan Harian (14 hari):", keuntungan)
print(f"Rata-rata Keuntungan: {rata_rata:.2f}")
print(f"Keuntungan Tertinggi: {tertinggi} (pada hari ke-{hari_tertinggi})")
print(f"Keuntungan Terendah: {terendah} (pada hari ke-{hari_terendah})")
#perubahan