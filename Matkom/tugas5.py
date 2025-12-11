saldo = 10_000_000
bunga = [0.05, 0.04, 0.06, 0.05]

for tahun, r in enumerate(bunga, start=1):
    saldo *= (1 + r)
    print(f"Saldo akhir tahun {tahun}: Rp{saldo:,.2f}")
