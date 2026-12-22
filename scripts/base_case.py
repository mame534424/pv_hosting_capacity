"""Base case: BATA feeder load flow with no PV (backward/forward sweep).
Assumes a balanced feeder, constant-power loads, 1.00 pu at the substation.
Run from the repo folder: python scripts/base_case.py
"""
import os
import pandas as pd

V_LL = 15000                      # line-to-line voltage, V
V_PH = V_LL / 3 ** 0.5            # phase voltage, V

df = pd.read_csv("data/feeder.csv")
line = {r.to_bus: r for r in df.itertuples()}   # each bus is fed by one line

# order buses from the substation outwards
order = [1]
while len(order) <= len(df):
    order += [b for b, r in line.items() if r.from_bus in order and b not in order]


def load_flow(p_scale=1.0, q_scale=1.0, v_source=1.0):
    V = {b: complex(v_source * V_PH) for b in order}
    for _ in range(100):
        # current drawn by each load: I = conj(S / V), per phase
        I = {1: 0j}
        for b, r in line.items():
            S = complex(r.p_kw * p_scale, r.q_kvar * q_scale) * 1000 / 3
            I[b] = (S / V[b]).conjugate()
        # backward sweep: add currents from the feeder ends to the substation
        for b in reversed(order[1:]):
            I[line[b].from_bus] += I[b]
        # forward sweep: subtract each line's voltage drop
        old = V.copy()
        for b in order[1:]:
            r = line[b]
            V[b] = V[r.from_bus] - I[b] * complex(r.r_ohm, r.x_ohm)
        if max(abs(V[b] - old[b]) for b in order) < 1e-6:
            break
    else:
        raise RuntimeError("load flow did not converge")
    v_pu = {b: abs(V[b]) / V_PH for b in order}
    loss_kw = sum(3 * abs(I[b]) ** 2 * line[b].r_ohm for b in line) / 1000
    return v_pu, loss_kw, abs(I[1])


if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)
    scaled = (1860 / df.p_kw.sum(), 1250 / df.q_kvar.sum())
    for name, (p, q) in {"main": (1, 1), "scaled": scaled}.items():
        v, loss, amps = load_flow(p, q)
        worst = min(v, key=v.get)
        print(f"{name}: min V {v[worst]:.4f} pu at bus {worst}, "
              f"loss {loss:.1f} kW, substation current {amps:.1f} A")
        pd.Series(v, name="v_pu").sort_index().to_csv(f"results/base_{name}.csv", index_label="bus")