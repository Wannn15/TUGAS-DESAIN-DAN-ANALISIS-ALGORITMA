# Implementasi 0/1 Knapsack menggunakan Dynamic Programming

# Data barang
berat = [3, 1, 2, 4, 5, 6, 4, 3, 2, 1]
manfaat = [40, 15, 25, 20, 30, 28, 35, 22, 18, 12]
kapasitas = 20
n = len(berat)

# Membuat tabel DP
dp = [[0 for _ in range(kapasitas + 1)] for _ in range(n + 1)]

# Proses pengisian tabel DP
for i in range(1, n + 1):
    for w in range(kapasitas + 1):
        if berat[i - 1] <= w:
            dp[i][w] = max(
                dp[i - 1][w],
                dp[i - 1][w - berat[i - 1]] + manfaat[i - 1]
            )
        else:
            dp[i][w] = dp[i - 1][w]

# Menampilkan hasil nilai maksimum
print("Nilai maksimum yang dapat diperoleh:", dp[n][kapasitas])
