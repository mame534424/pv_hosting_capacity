import pandas as pd

df = pd.read_csv("data/feeder.csv")

# 34 buses in a radial feeder: 33 lines, each bus fed exactly once
assert len(df) == 33
assert sorted(df.to_bus) == list(range(2, 35))

# every bus must connect back to the substation (bus 1)
reached = {1}
for _ in range(33):
    reached |= set(df.to_bus[df.from_bus.isin(reached)])
assert len(reached) == 34

print("Load:", round(df.p_kw.sum(), 2), "kW,", round(df.q_kvar.sum(), 2), "kVAr")
print("Length:", round(df.length_km.sum(), 3), "km")

df["r_per_km"] = df.r_ohm / df.length_km
df["x_per_km"] = df.x_ohm / df.length_km
print(df.groupby("conductor")[["r_per_km", "x_per_km"]].agg(["min", "max"]).round(4).to_string())