def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    # FIX: handle division by zero
    if b == 0:
        return "Error: tidak bisa membagi dengan nol!"
    return a / b

def main():
    print("Kalkulator Sederhana")
    print("10 + 5 =", tambah(10, 5))
    print("10 - 5 =", kurang(10, 5))
    print("10 * 5 =", kali(10, 5))
    print("10 / 0 =", bagi(10, 0))  # Akan error!

if __name__ == "__main__":
    main()
