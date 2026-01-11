import functions

print(f"Sorok száma: {functions.feladata(functions.sorokba())}")
filmek = functions.classba(functions.sorokba())
print(f"Legrövidebb film cím: {functions.mincim(filmek)}")
print(f"Legalább 110 perces db: {functions.perc110(filmek,110)}")
f = open("feladat5.txt","w",encoding="utf8")
f.write(str(functions.perc110(filmek,110)))
f.close()
rendezok = functions.rendezok(filmek)
for i in range(len(rendezok)):
    print(rendezok[i])
print(functions.feladat6(filmek))
