# Fungsi Konversi
def ke_reamur(celcius):
    return (4/5) * celcius

def ke_fahrenheit(celcius):
    return (9/5) * celcius + 32

def ke_kelvin(celcius):
    return celcius + 273

# Input dan Pemanggilan
c = float(input("Masukkan suhu dalam Celcius: "))
print("Hasil Konversi:")
print("Reamur     :", ke_reamur(c))
print("Fahrenheit : {0}".format(ke_fahrenheit(c)))
print("Kelvin     :", ke_kelvin(c))