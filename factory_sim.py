# factory_sim.py

import math
from collections import defaultdict

# =========================
# Data Models
# =========================

class Station:
    def __init__(self, name, time):
        self.name = name
        self.time = time              # time per cycle
        self.outputs = {}             # {product: qty}
        self.inputs = {}              # {product: qty}
        self.count = 1

    def capacity(self):
        return self.count / self.time

    def __str__(self):
        return f"{self.name} | time={self.time} | count={self.count}"


class FactorySystem:
    def __init__(self):
        self.stations = {}
        self.product_source = {}  # product -> station name

    # =========================
    # Button 1: Add Station
    # =========================
    def add_station(self):
        name = input("Station name: ")
        time = float(input("Production time (per cycle): "))

        station = Station(name, time)

        n = int(input("Number of product types: "))
        for _ in range(n):
            p = input("  Product name: ")
            q = float(input("  Product quantity: "))
            station.outputs[p] = q
            self.product_source[p] = name

        self.stations[name] = station
        print(f"✔ Station '{name}' added\n")

    # =========================
    # Button 2: Link Product
    # =========================
    def link_product(self):
        print("\nAvailable products:")
        for p, s in self.product_source.items():
            print(f"- {p} (from {s})")

        product = input("Select product (tail): ")
        to_station = input("Select destination station (arrow head): ")
        qty = float(input("Quantity used per cycle: "))

        if to_station not in self.stations:
            print("❌ Station not found\n")
            return

        self.stations[to_station].inputs[product] = qty
        print(f"✔ Linked {product} → {to_station}\n")

    # =========================
    # Button 3: Run
    # =========================
    def run(self):
        print("\n=== RUN ANALYSIS ===")

        capacities = {
            name: st.capacity()
            for name, st in self.stations.items()
        }

        bottleneck = min(capacities, key=capacities.get)
        bottleneck_rate = capacities[bottleneck]

        print(f"\nBottleneck: {bottleneck}")
        print(f"Rate: {bottleneck_rate:.3f} cycles/min\n")

        print("Recommended Station Counts (WIP minimized):")
        for name, st in self.stations.items():
            ideal = bottleneck_rate * st.time
            st.count = max(1, math.ceil(ideal))
            print(f"- {name}: {st.count}")

        print("\nFinal capacities:")
        for name, st in self.stations.items():
            print(f"- {name}: {st.capacity():.3f} cycles/min")

    # =========================
    # View System
    # =========================
    def summary(self):
        print("\n=== SYSTEM SUMMARY ===")
        for st in self.stations.values():
            print(st)
            print("  Outputs:", st.outputs)
            print("  Inputs :", st.inputs)
        print()


# =========================
# Main Menu (UI Logic)
# =========================

def main():
    system = FactorySystem()

    while True:
        print("===== FACTORY SIM =====")
        print("1. Add Station")
        print("2. Link Product → Station")
        print("3. Run")
        print("4. View Summary")
        print("0. Exit")

        choice = input("Select: ")

        if choice == "1":
            system.add_station()
        elif choice == "2":
            system.link_product()
        elif choice == "3":
            system.run()
        elif choice == "4":
            system.summary()
        elif choice == "0":
            break
        else:
            print("Invalid choice\n")


if __name__ == "__main__":
    main()
