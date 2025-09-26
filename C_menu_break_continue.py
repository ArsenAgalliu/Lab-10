while True:
    print("\nMenu:") 
    print("1) Pershendetje")
    print("2) Katerkendeshi: perimeteri")
    print("3) Ndihme")
    print("0) Dalje")

    zgjedhja = input("Zgjedhja: ")

    if zgjedhja == "1":
        print("Pershëndetje! Mirë se erdhe në programin tone.")
        continue

    elif zgjedhja == "2":
        try:
            a = float(input("a= "))
            b = float(input("b= "))
            P = 2 * (a + b)
            print(f"Perimetri: {P:.2f}")
        except ValueError:
            print("Vlere e pavlefshme për a ose b.")
        continue

    elif zgjedhja == "3":
        print("Ky program ofron nje menu me funksione të thjeshta: përshendetje, llogaritje, ndihme dhe dalje.")
        continue

    elif zgjedhja == "0":
        print("Dalje nga programi. Mirupafshim!")
        break

    else:
        print("Zgjedhje e pavlefshme. Provo perseri.")
        continue
