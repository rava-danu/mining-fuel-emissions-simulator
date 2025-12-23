#LIBRARY KENDARAAN 
#Deskripsi: Terdapat dictionaries kendaraan dan beberapa fungsi untuk mendapatkan variable tertentu dari suatu kendaraan

#List Kendaraan
vehicles = {
    1: {
        "name": "Caterpillar 797F",
        "fuel": "diesel",
        "capacity": 3785
    },
    2: {
        "name": "Komatsu PC2000-11",
        "fuel": "diesel",
        "capacity": 3400
    },
    3: {
        "name": "Caterpillar D11T",
        "fuel": "diesel",
        "capacity": 1250
    },
    4: {
        "name": "Komatsu WA900-8R",
        "fuel": "diesel",
        "capacity": 1250
    },
    5: {
        "name": "Caterpillar 24H",
        "fuel": "diesel",
        "capacity": 1000
    },
    6: {
        "name": "Epiroc DM45",
        "fuel": "diesel",
        "capacity": 1200
    },
    7: {
        "name": "Volvo A60H",
        "fuel": "diesel",
        "capacity": 1100
    },
    8: {
        "name": "Hitachi EX5600-7",
        "fuel": "diesel",
        "capacity": 7000
    },
    9: {
        "name": "Komatsu WD900",
        "fuel": "diesel",
        "capacity": 1100
    },
    10: {
        "name": "Toyota Land Cruiser 79",
        "fuel": "diesel",
        "capacity": 130
    },
    11: {
        "name": "Motor Trail",
        "fuel": "bensin",
        "capacity": 20
    },
    12: {
        "name": "Pickup",
        "fuel": "bensin",
        "capacity": 60
    },
    13: {
        "name": "EV Light Vehicle",
        "fuel": "listrik",
        "capacity": 100
    },
    14: {
        "name": "Haul Truck Listrik",
        "fuel": "listrik",
        "capacity": 1500
    }
}

#Fungsi Mendapat Nama Kendaraan
def get_name(id: int):
    v = vehicles.get(id)
    if v:
        return v["name"]
    else:
        return None

#Fungsi Mendapat Jenis Bahan Bakar
def get_fuel(id: int):
    v = vehicles.get(id)
    if v:
        return v["fuel"]
    else:
        return None

#Fungsi Mendapat Kapasitas Bahan Bakar
def get_capacity(id: int):
    v = vehicles.get(id)
    if v:
        return v["capacity"]
    else:
        return None

#Fungsi Menambah Kendaraan
def add_vehicle(name, fuel, capacity):
    new_id = max(vehicles.keys()) + 1
    vehicles[new_id] = {
        "name": name,
        "fuel": fuel,
        "capacity": capacity
    }
    return new_id