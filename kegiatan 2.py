# membuat fungsi dengan parameter
# fungsi dengan 1 parameter
def halo(nama):
    print('Halo', nama)

# fungsi dengan 2 parameter
def luas_segitiga(alas, tinggi):
    luas = int((alas * tinggi) / 2)
    print('Luas Segitiga:', luas)

def banding(a, b):
    if a > b:
        print(f"{a} > {b}")
    else:
        print(f"{a} < {b}")

# memanggil fungsi
halo('Ryan')
halo('Elektromedis')
luas_segitiga(6, 7)
print('------------------')
banding(4, 5)
banding(5, 4)