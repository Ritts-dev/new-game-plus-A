age = input( "age ?" )
age = int(age)
if age <0 or age >120:
    print("âge invalide")
elif age >=18:
    print("majeur")
else:
    print("mineur")