import math
import utils.calculations as c

loader = {
    1: {
        "name": "Komatsu PC2000-11 (Large Hydraulic Excavator)",
        "capacity" : 11,
        "cycle_time": 30,
        "fuel": "diesel",
        "fuel_consumption": 90 
    },
    2: {
        "name": "Komatsu WA900-8R (Large Wheel Loader)",
        "capacity" : 12,
        "cycle_time": 27,
        "fuel": "diesel",
        "fuel_consumption": 65
    },
    3: {
        "name": "Hitachi EX5600-7 (Ultra-large Excavator)",
        "capacity" : 30,
        "cycle_time": 35,
        "fuel": "diesel",
        "fuel_consumption": 210
    }
}

truck = {
    1: {
        "name": "Caterpillar 797F",
        "payload": 360,
        "volume": 219,
        "speed_loaded": 55,
        "speed_empty": 60,
        "fuel_consumption": 114,
        "fuel": "diesel"
    },
    2: {
        "name": "Volvo A60H",
        "payload": 55,
        "volume": 33,
        "speed_loaded": 35,
        "speed_empty": 40,
        "fuel_consumption": 28,
        "fuel": "diesel"
    },
    3: {
        "name": "Sandvik TH550B",
        "payload": 50,
        "volume": 25,
        "speed_loaded": 22,
        "speed_empty": 28,
        "energy_consumption": 180,
        "fuel": "listrik"
    }
}

def passes(volume, capacity):
    return math.ceil(volume/capacity)

def loading_time(passes, loader_cycle_time):
    return (passes * loader_cycle_time) / 60

def loaded_travel_time(jarak, speed_loaded):
    return (jarak / speed_loaded) * 60

def empty_travel_time(jarak, speed_empty):
    return (jarak / speed_empty) * 60

def dump_time():
    return 0.5

def queue_time(queue):
    return queue

def cycle_time(loading, loaded, empty, dump, queue):
    return loading + loaded + empty + dump + queue

def production_per_hour(payload, cycle_time):
    trips = 60 / cycle_time
    production = payload * trips
    return production

def fuel_used(truck_data, loader_data, cycle_time_minutes, loading_time_minutes):

    truck_hours = cycle_time_minutes / 60
    loader_hours = loading_time_minutes / 60

    truck_fuel = 0.0
    loader_fuel = 0.0
    truck_energy = 0.0

    if truck_data["fuel"] == "diesel":
        truck_fuel = truck_data["fuel_consumption"] * truck_hours
    elif truck_data["fuel"] == "listrik":
        truck_energy = truck_data["energy_consumption"] * truck_hours

    if loader_data and loader_data.get("fuel") == "diesel":
        loader_fuel = loader_data["fuel_consumption"] * loader_hours

    total_fuel = truck_fuel + loader_fuel
    return total_fuel, truck_energy

def cost_per_cycle(total_fuel, truck_energy):
    fuel_cost = total_fuel * 14140
    energy_cost = truck_energy * 1700
    total_cost = fuel_cost + energy_cost
    return total_cost

def emission_per_cycle(total_fuel):
    return total_fuel * 2.68

def summary(truck, loader, jarak, queue):
    # 1. Hitung passes
    p = passes(truck["volume"], loader["capacity"])
    
    # 2. Loading time
    lt = loading_time(p, loader["cycle_time"])
    
    # 3. Travel times
    ltt = loaded_travel_time(jarak, truck["speed_loaded"])
    ett = empty_travel_time(jarak, truck["speed_empty"])
    
    # 4. Dump time
    dt = dump_time()
    
    # 5. Queue time
    qt = queue_time(queue)
    
    # 6. Cycle time
    ct = cycle_time(lt, ltt, dt, ett, qt)
    
    # 7. Production
    prod = production_per_hour(truck["payload"], ct)
    
    # 8. Fuel/Energy usage
    f_total , e_truck= fuel_used(
        truck_data=truck,
        loader_data=loader,
        cycle_time_minutes=ct,
        loading_time_minutes=lt
    )
    
    # 9. Cost
    cost = cost_per_cycle(f_total, e_truck)
    
    # 10. CO2 Emission
    co2 = emission_per_cycle(f_total)
    
    # 11. Return summary in dictionary
    return {
        "passes": p,
        "loading_time": lt,
        "loaded_travel_time": ltt,
        "empty_travel_time": ett,
        "dump_time": dt,
        "queue_time": qt,
        "cycle_time": ct,
        "production_per_hour": prod,
        "truck_fuel_used": f_total,
        "truck_energy_used": e_truck,
        "cost_total": cost,
        "co2_total": co2
    }


