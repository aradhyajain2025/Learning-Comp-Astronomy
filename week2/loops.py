fluxes = [1.001, 0.998, 0.512, 0.503, 0.998, 1.002] 
times  = [0, 1, 2, 3, 4, 5] 
transit_indices = [i for i, f in enumerate(fluxes) if f < 0.9]
print(f"Transit candidate frames: {transit_indices}")
for t, f in zip(times, fluxes):
    marker = "  <-- TRANSIT" if f < 0.9 else ""
    print(f"t={t:2d} min  flux={f:.3f}{marker}")

mags = {t: -2.5 * (f) for t, f in zip(times, fluxes)}
