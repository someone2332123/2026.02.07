import random


def lista_keszites(meret: int, also_hatar: int, felso_hatar: int) -> list[int]:
    veletlenek = []
    for i in range(meret):
        veletlen = random.randint(also_hatar, felso_hatar)
        veletlenek.append(veletlen)
    return veletlenek


def lista_kiiras(veletlenek: list[int]) :
    #print("\t", end="")
    for i in range(len(veletlenek)-1):
        print(veletlenek[i], end="$")
    print(veletlenek[-1])  # Print the last element without a trailing "$"


def legnagyobb(veletlenek: list[int]) -> int:
    max_index = 0
    for i in range(1, len(veletlenek)):
        if veletlenek[i] >veletlenek[max_index]:
            max_index = i
    return max_index


def ketjegyuek(veletlenek: list[int]) -> int:
    db = 0
    for i in range(len(veletlenek)):
        pozitiv= abs(veletlenek[i])
        hossz = len(str(pozitiv))
        if (pozitiv >9) and (pozitiv < 100):
            if hossz == 2:
                db += 1
    return db


def teljes():
    print("1.\n\t", end="a: ")
    veletlenek = lista_keszites(10, 1, 100)
    #print(veletlenek)
    lista_kiiras(veletlenek)
    helye = legnagyobb(veletlenek)
    print(f"\tb: A legnagyobb szám helye: {helye+1}, értéke: {veletlenek[helye]}")
    print(f"\tc: A kétjegyűek száma: {ketjegyuek(veletlenek)}")