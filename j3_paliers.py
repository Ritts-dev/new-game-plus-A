quantité = input("quantité ?")
quantité = int(quantité)
if quantité >= 50:
    print("la pièce:",3)
    print("total:",quantité * 3)
elif quantité >=10 and quantité <=49:
    print("la pièce:",4)
    print("total:", quantité * 4)
elif quantité <=0:
    print("invalide")
else:
    print("la pièce:", 5)
    print("total:",quantité * 5)