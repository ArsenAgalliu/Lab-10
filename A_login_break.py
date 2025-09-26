FJALEKALIMI = "tik12"
tentativa_max = 3
tentativa = 0

while tentativa < tentativa_max:
    hyrja = input("Fjalekalimi: ")
    if hyrja == FJALEKALIMI:
        print("Hyrje OK")
        break
    else:
        tentativa += 1
        if tentativa < tentativa_max:
            print(f"Gabim. Tentativa te mbetura: {tentativa_max - tentativa}")
        else:
            print("Gabim. Nuk ka me tentativa.")
