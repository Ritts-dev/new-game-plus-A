import random
secret = random.randint(1,100)

essais = 0
while essais < 5:
    tentatives = input("tentatives ?")
    tentatives = int(tentatives)
    if tentatives < secret:
        print("trop petit")
    elif tentatives > secret:
        print("trop grand")
    else :
        print("gagné !")
        break
    essais = essais + 1
    
if essais >= 5:
    print("perdu le nombre était", secret)
