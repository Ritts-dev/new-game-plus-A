def calculer_tva(prix_ht):
    total = prix_ht * 0.20
    return total


def calculer_ttc(prix_ht):
    total = calculer_tva(prix_ht) + prix_ht
    return total

def appliquer_remise(montant):
    if montant >= 100:
        total = montant * 0.90
        return total        
    else:
        total = montant
        return total
    
def total_ligne(quantite, prix_unitaire):
    total = quantite * prix_unitaire
    return total

def total_devis(total_ht):
    total = appliquer_remise(total_ht)
    total = calculer_ttc(total)
    return total
    
print(calculer_tva(50)) 
print(calculer_ttc(50))
print(appliquer_remise(150))
print(appliquer_remise(100))
print(appliquer_remise(99.99))
print(total_ligne(3,12.5))


ligne_1 = total_ligne(2,30)
ligne_2 = total_ligne(1,25)
ligne_3 = total_ligne(4,5)
total_HT = ligne_1 + ligne_2 + ligne_3
print("total_HT :", total_HT )
print("ttc : ", (total_devis(total_HT)))