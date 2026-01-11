from film import Film
# Olvasd be a mellékelt file (film.txt) tartalmát, majd
#
# add meg az adatok sorainak a számát (az első sor nélkül)!
#
# Melyik a legrövidebb film címe?
#
# Hány darab legalább 110 perces film van?
#
# A 4-es feladat eredményét írasd ki fájlba is!
#
# Kérd be egy színész nevét, és ajánlj egy pár filmet a készletből, ha tudsz (film címét íratjuk ki, ha van ilyen)! Ha nincs ilyen nevű színész, akkor azt is tudasd!



def sorokba():
    f = open("film.txt","r",encoding="utf8")
    f.readline()
    lista = f.readlines()
    f.close()
    return lista

def feladata(lista):
    return len(lista)

def classba(lista):
    filmek = []
    for i in range(len(lista)):
        nyers_lista = lista[i].split(";")
        film = Film(nyers_lista[0],nyers_lista[1],nyers_lista[2],nyers_lista[3],nyers_lista[4])
        filmek.append(film)
    return filmek

def mincim(lista : list[Film]):
    mini = 0
    for i in range(len(lista)):
        if len(lista[i].cim) < len(lista[mini].cim):
            mini = i
    return lista[mini].cim

def perc110(lista : list[Film],hossz):
    db_ = 0
    for i in range(len(lista)):
        if lista[i].perc >= hossz:
            db_ += 1
    return db_

def feladat6(lista : list[Film]):
    szinesz = input("Add meg egy színész nevét (Jet Li): ")
    szineszfilmjei = []
    for i in range(len(lista)):
        if szinesz.lower() == lista[i].foszereplo.lower():
            szineszfilmjei.append(lista[i].cim)
    if len(szineszfilmjei) == 0:
        return "Nincs ilyen szinesz"
    return szineszfilmjei

# Rendezők szerint add meg, ki hány filmet rendezett!
def rendezok(lista : list[Film]):
    rendezok = []
    for i in range(len(lista)):
        if "," in lista[i].rendezo:
            lista2 = lista[i].rendezo.split(",")
            for i in range(len(lista2)):
                rendezok.append(lista2[i])
        else:
            rendezok.append(lista[i].rendezo)
    aktivlist = []
    for i in range(len(rendezok)):
        aktiv = rendezok[i]
        aktivdb = 0
        for i in range(len(rendezok)):
            if aktiv == rendezok[i]:
                aktivdb += 1
        aktivlist.append(aktiv+":"+str(aktivdb))
    print(aktivlist)
    final = []
    for i in range(len(aktivlist)):
        if aktivlist[i] not in final:
            final.append(aktivlist[i])
    return final