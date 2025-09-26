shuma = 0.0

while True:
    hyrja = input("Vlera: ")
    if hyrja.lower() == "stop":
        break
    try:
        vlera = float(hyrja)
        shuma += vlera
    except ValueError:
        print("Vlere e pavlefshme")
        continue

print(f"Shuma: {shuma:.2f}")
