from pathlib import Path
data_dir = Path("observations") / "2026-05-15"
data_dir.mkdir(parents=True, exist_ok=True)
log = data_dir / "log.csv"
with log.open("w") as f:
    f.write("target,exposure_s,filter,seeing_arcsec\n")
    f.write("M31,300,V,1.2\n")
    f.write("Vega,5,V,1.1\n")
with log.open() as f:
    header = f.readline().strip().split(",")
    rows = [dict(zip(header, line.strip().split(","))) for line in f]
for row in rows:
    print(f"{row['target']:8s} | {row['exposure_s']}s in {row['filter']}")
for fits in data_dir.glob("*.fits"):
    print(fits.name)
