uang_total = 10000
harga_A = 2000
harga_B = 3000
harga_C = 5000

for A in range(uang_total // harga_A + 1):
    for B in range(uang_total // harga_B + 1):
        for C in range(uang_total // harga_C + 1):
            total = (A * harga_A) + (B * harga_B) + (C * harga_C)
            if total <= uang_total:
                print(f"A={A}, B={B}, C={C} -> Total: {total}")
