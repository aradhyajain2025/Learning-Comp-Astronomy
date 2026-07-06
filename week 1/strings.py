line = "  HD 209458 | RA=22h03m10.8s | Dec=+18d53m04s | V=7.65  "
clean = line.strip()  # Remove leading and trailing whitespace
fields = [f.strip() for f in clean.split("|")]
name = fields[0]
ra_str = fields[1].split("=")[1]
dec_str = fields[2].split("=")[1]
v_mag = float(fields[3].split("=")[1])

print(f"Name: {name}")
print(f"RA: {ra_str}")
print(f"Dec: {dec_str}")
print(f"V Magnitude: {v_mag}")