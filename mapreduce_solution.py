from collections import defaultdict

print("=" * 60)
print("MapReduce Solution — Logistics Packages Per Warehouse")
print("=" * 60)

# ─────────────────────────────────────
# PHASE 1: READ INPUT FILE (Input Split)
# ─────────────────────────────────────
print("\nPHASE 1 — Reading input file (Input Split)")
print("-" * 60)

records = []
with open("logistics_data.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line:
            fields = line.split(",")
            ShipmentNo  = int(fields[0])
            WarehouseNo = int(fields[1])
            Cost        = float(fields[2])
            Packages    = int(fields[3])
            Revenue     = float(fields[4])
            QtrId       = int(fields[5])
            MonthId     = int(fields[6])
            YearId      = int(fields[7])
            records.append((ShipmentNo, WarehouseNo, Cost,
                            Packages, Revenue, QtrId, MonthId, YearId))

print(f"Total records read from file: {len(records)}")
print("\nSample records:")
print(f"{'ShipNo':>8} {'WareNo':>7} {'Cost':>8} {'Pkgs':>6} "
      f"{'Revenue':>10} {'Qtr':>4} {'Month':>6} {'Year':>6}")
print("-" * 60)
for r in records[:5]:
    print(f"{r[0]:>8} {r[1]:>7} {r[2]:>8} {r[3]:>6} "
          f"{r[4]:>10} {r[5]:>4} {r[6]:>6} {r[7]:>6}")
print("   ...")

# ─────────────────────────────────────
# PHASE 2: MAP PHASE
# key   = (WarehouseNo, YearId, MonthId)
# value = Packages
# ─────────────────────────────────────
print("\nPHASE 2 — Map phase")
print("-" * 60)
print("Discarding: ShipmentNo, Cost, Revenue, QtrId")
print("Key   = (WarehouseNo, YearId, MonthId)")
print("Value = Packages\n")

mapped_pairs = []
for record in records:
    ShipmentNo, WarehouseNo, Cost, Packages, Revenue, QtrId, MonthId, YearId = record
    key   = (WarehouseNo, YearId, MonthId)
    value = Packages
    mapped_pairs.append((key, value))

print(f"{'Key (W, Year, Month)':<28} {'Value (Packages)':>16}")
print("-" * 46)
for key, value in mapped_pairs:
    print(f"  {str(key):<26} {value:>16}")

# ─────────────────────────────────────
# PHASE 3: SHUFFLE AND SORT
# Group all pairs with the same key
# Sort by key
# ─────────────────────────────────────
print("\nPHASE 3 — Shuffle and sort")
print("-" * 60)
print("Framework groups identical keys and sorts them\n")

shuffled = defaultdict(list)
for key, value in mapped_pairs:
    shuffled[key].append(value)

sorted_keys = sorted(shuffled.keys())

print(f"{'Key (W, Year, Month)':<28} {'Values list'}")
print("-" * 60)
for key in sorted_keys:
    values = shuffled[key]
    print(f"  {str(key):<26}  {values}")

# ─────────────────────────────────────
# PHASE 4: REDUCE PHASE
# Sum all values for each key
# ─────────────────────────────────────
print("\nPHASE 4 — Reduce phase")
print("-" * 60)
print("SUM applied to each values list\n")

print(f"{'Warehouse':>10} {'Year':>6} {'Month':>6} {'Total Packages':>16}")
print("-" * 42)

final_output = []
for key in sorted_keys:
    values        = shuffled[key]
    total_packages = sum(values)
    final_output.append((key, total_packages))
    WarehouseNo, YearId, MonthId = key
    if len(values) > 1:
        calc = " + ".join(str(v) for v in values) + f" = {total_packages}"
        print(f"{WarehouseNo:>10} {YearId:>6} {MonthId:>6} "
              f"   {calc}  ← merged")
    else:
        print(f"{WarehouseNo:>10} {YearId:>6} {MonthId:>6} {total_packages:>16}")

# ─────────────────────────────────────
# FINAL OUTPUT
# ─────────────────────────────────────
print("\nFINAL OUTPUT — Written to distributed file system")
print("=" * 60)
print(f"{'Warehouse':>10} {'Year':>6} {'Month':>6} {'Total Packages':>16}")
print("-" * 42)
for key, total in final_output:
    WarehouseNo, YearId, MonthId = key
    print(f"{WarehouseNo:>10} {YearId:>6} {MonthId:>6} {total:>16}")

print("\nMapReduce complete.")
print(f"Total unique warehouse-year-month combinations: {len(final_output)}")

# ─────────────────────────────────────
# SAVE OUTPUT TO FILE
# ─────────────────────────────────────
with open("mapreduce_output.txt", "w") as out:
    out.write("MapReduce Output — Packages per Warehouse per Month per Year\n")
    out.write("=" * 60 + "\n")
    out.write(f"{'Warehouse':>10} {'Year':>6} {'Month':>6} {'Total Packages':>16}\n")
    out.write("-" * 42 + "\n")
    for key, total in final_output:
        WarehouseNo, YearId, MonthId = key
        out.write(f"{WarehouseNo:>10} {YearId:>6} {MonthId:>6} {total:>16}\n")
    out.write("\nMapReduce complete.\n")

print("\nOutput saved to: mapreduce_output.txt")