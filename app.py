#PROGRAM UTAMA
#Deskripsi: Mengintegrasikan program yang sudah dibuat agar dapat menjadi sebuah website dengan Flask

from flask import Flask, render_template, request
import utils.vehicles as v
import utils.calculations as c
import utils.hauling as h

app = Flask(__name__)


#LANDING PAGE
@app.route('/')
def index():
    return render_template("index.html")

#VEHICLE LIST & ADD
@app.route('/vehicles', methods=['GET', 'POST'])
def vehicles_page():
    if request.method == 'POST':
        name = request.form.get("name", "").strip()
        fuel = request.form.get("fuel", "").strip()
        capacity_raw = request.form.get("capacity", "").strip()

        # basic validation
        if name and fuel and capacity_raw:
            try:
                capacity = float(capacity_raw)
            except ValueError:
                capacity = None
            if capacity is not None:
                v.add_vehicle(name, fuel, capacity)

    return render_template("vehicles.html", vehicles=v.vehicles)

#COSTS CALCULATION (multi-vehicle)
@app.route('/calculation', methods=['GET', 'POST'])
def calculation():
    #Jumlah kendaraan yang ingin ditinjau
    count_raw = request.args.get("count", "1") if request.method == 'GET' else request.form.get("count", "1")
    try:
        count = int(count_raw)
        if count < 1:
            count = 1
        if count > 20:
            count = 20
    except ValueError:
        count = 1

    results = []
    total_cost_raw = 0
    total_emission_raw = 0
    errors = []

    if request.method == 'POST':
        for i in range(count):
            vid_raw = request.form.get(f"vehicle_{i}", "")
            sisa_raw = request.form.get(f"sisa_{i}", "")
            if not vid_raw:
                continue
            try:
                vehicle_id = int(vid_raw)
                sisa = float(sisa_raw)
            except ValueError:
                errors.append(f"Input tidak valid pada kendaraan ke-{i+1}.")
                continue

            name = v.get_name(vehicle_id)
            fuel = v.get_fuel(vehicle_id)
            capacity = v.get_capacity(vehicle_id)
            if name is None or fuel is None or capacity is None:
                errors.append(f"Kendaraan ke-{i+1} tidak ditemukan.")
                continue

            refill = c.isi(capacity, sisa)
            cost_raw = c.cost(refill, fuel)
            emission_raw = c.emission(refill, fuel)

            total_cost_raw = (total_cost_raw or 0) + (cost_raw or 0)
            total_emission_raw = (total_emission_raw or 0) + (emission_raw or 0)

            results.append({
                "index": i + 1,
                "name": name,
                "fuel": fuel,
                "capacity": capacity,
                "sisa": sisa,
                "refill": refill,
                "cost_raw": cost_raw,
                "cost_fmt": c.currency(cost_raw),
                "emission_raw": emission_raw,
            })

    return render_template(
        "calculation.html",
        vehicles=v.vehicles,
        count=count,
        results=results if request.method == 'POST' else None,
        total_cost_fmt=c.currency(total_cost_raw) if request.method == 'POST' else None,
        total_emission_raw=round(total_emission_raw, 2) if request.method == 'POST' else None,
        errors=errors,
    )

#HAULING SIMULATION
@app.route('/hauling', methods=['GET', 'POST'])
def hauling():
    result = None

    if request.method == 'POST':
        try:
            loader_id = int(request.form.get("loader", ""))
            truck_id = int(request.form.get("truck", ""))
            distance = float(request.form.get("distance", "0"))
            queue = float(request.form.get("queue", "0"))
        except ValueError:
            loader_id = truck_id = None
            distance = queue = 0

        loader = h.loader.get(loader_id or 0)
        truck = h.truck.get(truck_id or 0)

        if loader and truck and distance > 0:
            passes_needed = h.passes(truck["volume"], loader["capacity"])
            loading_minutes = h.loading_time(passes_needed, loader["cycle_time"])
            loaded_minutes = h.loaded_travel_time(distance, truck["speed_loaded"])
            empty_minutes = h.empty_travel_time(distance, truck["speed_empty"])
            dump_minutes = h.dump_time()
            queue_minutes = h.queue_time(queue)

            cycle_minutes = h.cycle_time(
                loading_minutes, loaded_minutes, empty_minutes, dump_minutes, queue_minutes
            )

            trips_per_hour = 60 / cycle_minutes if cycle_minutes > 0 else 0
            production_hour = h.production_per_hour(truck["payload"], cycle_minutes) if cycle_minutes > 0 else 0

            total_fuel, truck_energy = h.fuel_used(truck, loader, cycle_minutes, loading_minutes)
            cost = c.currency(h.cost_per_cycle(total_fuel, truck_energy))
            emission = c.currency(h.emission_per_cycle(total_fuel))

            result = {
                "loader": loader,
                "truck": truck,
                "distance": distance,
                "queue": queue,
                "passes": passes_needed,
                "loading_minutes": loading_minutes,
                "loaded_minutes": loaded_minutes,
                "empty_minutes": empty_minutes,
                "dump_minutes": dump_minutes,
                "queue_minutes": queue_minutes,
                "cycle_minutes": cycle_minutes,
                "trips_per_hour": trips_per_hour,
                "production_hour": production_hour,
                "total_fuel": total_fuel,
                "truck_energy": truck_energy,
                "cost": cost,
                "emission": emission
            }

    return render_template("hauling.html", loaders=h.loader, trucks=h.truck, result=result)



if __name__ == "__main__":
    app.run(debug=True)
