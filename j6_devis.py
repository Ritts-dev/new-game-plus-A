def total_ligne(quantité,prix):
    total = quantité * prix
    return total

def appliquer_remise(montant):
    if montant >= 500:
        total = montant * 0.95
        return total
    else:
        total = montant
        return total 
    
def calculer_ttc(montant):
    total = montant * 1.20
    return total

total_ht = 0
for i in range(1,4):
    quantité = input("quantité ?")
    quantité = int(quantité)
    prix = input("prix ?")
    prix= float(prix)
    total = total_ligne(quantité,prix)
    print(quantité,"x",prix,"=",total)
    total_ht = total_ht + total

print("Total HT :", total_ht)
avec_remise = appliquer_remise(total_ht)
remise = total_ht - avec_remise
ttc = calculer_ttc(avec_remise)
tva = ttc - avec_remise

print("remise :", round(remise ,2))
print("avec remise :", round(avec_remise ,2))
print("TVA :", round(tva ,2))
print("TTC :", round(ttc ,2))