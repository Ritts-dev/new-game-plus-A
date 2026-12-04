montant_d_achat = input("montant d'achat ? " )
montant_d_achat = float(montant_d_achat)
if montant_d_achat >= 100:
    remise = montant_d_achat * 0.10
    print("montant_à_payer:", montant_d_achat - remise)
else:
    print("montant_à_payer:", montant_d_achat)
    