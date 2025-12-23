#LIBRARY PROGRAM PERHITUNGAN
#Deskripsi: Berisi data tentang harga dan fungsi perhitungan yang dibutuhkan dalam program IsiDuluBang

#HARGA BAHAN BAKAR (liter atau kWh)
harga_bahan_bakar = {
    "diesel": 14140,
    "bensin": 12890,
    "listrik": 1700
}

#EMISI CO2 BAHAN BAKAR (kg/l)
emisi_bahan_bakar = {
    "diesel": 2.68,
    "bensin": 2.31,
    "listrik": 0
}

#BAHAN BAKAR YANG BISA DIISI
def isi(capacity: int, sisa: float):
    if sisa < 0:
        raise ValueError("Bahan bakar tidak bisa negatif!")
    if sisa < 0.2 * capacity:
        return capacity - sisa
    return 0

#COST CALCULATION
def cost(isi, fuel):
    if fuel == "diesel":
        return isi * harga_bahan_bakar["diesel"]
    elif fuel == "bensin":
        return isi * harga_bahan_bakar["bensin"]
    elif fuel == "listrik":
        return isi * harga_bahan_bakar["listrik"]
    
#EMISSION CALCULATION:
def emission(isi, fuel):
    if fuel == "diesel":
        return round(isi * emisi_bahan_bakar["diesel"], 2)
    elif fuel == "bensin":
        return round(isi * emisi_bahan_bakar["bensin"], 2)
    elif fuel == "listrik":
        return round(isi * emisi_bahan_bakar["listrik"], 2)  

#CURRENCY FORMATER
def currency(harga):
    return f"{harga:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")