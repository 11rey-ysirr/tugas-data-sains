import pandas as pd

# === Baca Data dari File CSV ===
df = pd.read_csv("calon_tni.csv")

print("=== Data Calon TNI ===")
print(df.to_string(index=False))

# === Statistik Dasar ===
print("\n=== Statistik Dasar Tinggi Badan ===")
print(df["Tinggi"].describe())

rata2 = df["Tinggi"].mean()
maks = df["Tinggi"].max()
minim = df["Tinggi"].min()
median = df["Tinggi"].median()

print(f"\nRata-rata tinggi : {rata2:.2f} cm")
print(f"Tertinggi        : {maks} cm")
print(f"Terendah         : {minim} cm")
print(f"Median           : {median:.1f} cm")

# === Calon di atas rata-rata ===
print("\n=== Calon di atas rata-rata tinggi ===")
print(df[df["Tinggi"] > rata2].to_string(index=False))

# === Urutan dari Tertinggi ke Terendah ===
print("\n=== Urutan dari Tertinggi ke Terendah ===")
print(df.sort_values(by="Tinggi", ascending=False).to_string(index=False))

# === Tambahkan Kategori ===
def kategori(t):
    if t >= 176:
        return "Tinggi"
    elif t >= 165:
        return "Sedang"
    else:
        return "Pendek"

df["Kategori"] = df["Tinggi"].apply(kategori)

print("\n=== Data dengan Kategori ===")
print(df.to_string(index=False))

# === Jumlah Calon per Kategori ===
print("\n=== Jumlah Calon per Kategori ===")
print(df["Kategori"].value_counts())

# === Statistik Lanjutan ===
print("\n=== Statistik Lanjutan ===")
std = df["Tinggi"].std()
var = df["Tinggi"].var()
print(f"Standar Deviasi : {std:.2f}")
print(f"Variansi        : {var:.2f}")

# === Calon dengan Tinggi Badan Tertinggi ===
print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
tertinggi = df[df["Tinggi"] == maks]
for i, row in tertinggi.iterrows():
    print(f"Nama    : {row['Nama']}")
    print(f"Alamat  : {row['Alamat']}")
    print(f"Tinggi  : {row['Tinggi']} cm")