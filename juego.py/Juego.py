# EcoAventura - Aprende Reciclando
# Autora: Elieth Janine Fuentes Agudelo

puntos = 0
print("Bienvenido a EcoAventura")
print("Recoge la basura y ponla en la caneca correcta")

basura = input("Que basura encontraste? plastico / papel / vidrio: ")

if basura == "plastico":
    print("Muy bien! Va en la caneca azul")
    puntos = puntos + 10
else:
    print("Intenta de nuevo")

print("Tus puntos:", puntos)
