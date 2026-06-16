from models.islaidos import Islaidos
from models.pajamos import Pajamos
import pickle

class Biudzetas:
    def __init__(self):
        self.zurnalas = self.nuskaityti_is_failo()

    def prideti(self):
        suma = int(input("Suma: "))
        siuntejas = input("Siuntėjas: ")
        info = input("Papildoma info: ")
        pajamos = Pajamos(suma, siuntejas, info)
        self.zurnalas.append(pajamos)
        self.irasyti_i_faila()

    def isimti(self):
        suma = int(input("Suma: "))
        isigyta = input("Įsigyta prekė/paslauga: ")
        info = input("Papildoma info: ")
        islaidos = Islaidos(suma, isigyta, info)
        self.zurnalas.append(islaidos)
        self.irasyti_i_faila()

    def gauti_balansa(self):
        balansas = 0
        for irasas in self.zurnalas:
            if type(irasas) is Pajamos:
                balansas += irasas.suma
            if isinstance(irasas, Islaidos):
                balansas -= irasas.suma
        return balansas

    def irasyti_i_faila(self):
        with open("zurnalas.pkl", 'wb') as file:
            pickle.dump(self.zurnalas, file)

    def nuskaityti_is_failo(self):
        try:
            with open("zurnalas.pkl", 'rb') as file:
                zurnalas = pickle.load(file)
        except FileNotFoundError:
            zurnalas = []
        return zurnalas