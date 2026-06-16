from biudzetas import Biudzetas

biudzetas = Biudzetas()

while True:
    veiksmas = int(input("1 - peržiūrėti, 2 - pridėti, 3 - išimti, 4 - balansas, 0 - išeiti: "))
    match veiksmas:
        case 1:
            for irasas in biudzetas.zurnalas:
                print(irasas)
        case 2: biudzetas.prideti()
        case 3: biudzetas.isimti()
        case 4: print("Balansas:", biudzetas.gauti_balansa())
        case 0: break
