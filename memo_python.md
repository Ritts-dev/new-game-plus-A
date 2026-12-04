# Mémo Python — New Game+ (semaine 1)

## Afficher et ranger
| Code | Rôle |
|---|---|
| `print("Bonjour")` | Affiche un texte |
| `print(ville)` | Affiche le contenu d'une variable (sans guillemets) |
| `print("Total :", total)` | Texte + valeur ; la virgule est **hors** des guillemets |
| `ville = "Strasbourg"` | `=` range une valeur dans une variable |

## Nombres et texte
| Code | Rôle |
|---|---|
| `33` / `"33"` | Nombre / texte (on ne calcule pas avec du texte) |
| `2.5` | Virgule = **point**, jamais `2,5` |
| `+ - * /` | Plus, moins, fois, divisé |
| `round(x, 2)` | Arrondit à 2 chiffres — seulement à l'affichage |

## Demander une valeur
| Code | Rôle |
|---|---|
| `x = input("Question ? ")` | Affiche la question, attend la réponse |
| `int(x)` | Texte → nombre entier (âge, quantité) |
| `float(x)` | Texte → nombre à virgule (prix, taux) |

⚠️ `input` renvoie **toujours du texte** → toujours `int` ou `float` après.

## Conditions
```python
if age < 0 or age > 120:
    print("invalide")
elif age >= 18:
    print("majeur")
else:
    print("mineur")
```
- Un seul `:` en fin de ligne, puis 4 espaces de décalage.
- `else` ne prend **jamais** de condition.
- Python s'arrête au **premier** cas vrai → l'ordre compte.

| Signe | Sens |
|---|---|
| `>` `<` | Plus grand / plus petit |
| `>=` `<=` | Plus grand ou égal / plus petit ou égal |
| `==` | Égal (deux `=`) |
| `!=` | Différent |
| `and` / `or` | Les deux vrais / au moins un vrai |

Toujours tester les **cas limites** (ex. 100 et 99.99).

## Boucles
| Code | Rôle |
|---|---|
| `for i in range(1, 11):` | De 1 à 10 — le dernier est **exclu** |
| `while essais < 5:` | Tourne tant que c'est vrai |
| `essais = essais + 1` | Fait avancer le compteur (sinon boucle infinie) |
| `break` | Sort de la boucle tout de suite |

**Accumuler un total :** `total = 0` avant la boucle → `total = total + x` dedans → `print` après.

Compteur à 0 → `< 5` = 5 tours. Compteur à 1 → `<= 5` = 5 tours.

## Hasard
```python
import random                    # tout en haut du fichier
secret = random.randint(1, 100)  # 1 et 100 inclus
```

## Fonctions
```python
def calculer_ttc(montant):
    total = montant * 1.20
    return total

ttc = calculer_ttc(494)
```
- `def` crée la fonction ; les paramètres sont ce qu'elle reçoit.
- `return` **renvoie** le résultat ; `print` ne fait que l'**afficher**.
- Sans `return`, la fonction renvoie `None` (rien).
- Une fonction se crée **avant** d'être appelée → fonctions en haut, programme en bas.
- Les paramètres n'existent **que dans leur fonction**.
- **Une fonction = un seul travail.** On enchaîne : `ttc = calculer_ttc(appliquer_remise(ht))`.

## Erreurs fréquentes
| Erreur | Cause habituelle |
|---|---|
| `SyntaxError` | Guillemet non fermé, `:` oublié ou en trop, `=` oublié |
| `IndentationError` | Mauvais décalage après un `:` |
| `ValueError` | `float("49,99")` : virgule au lieu du point, ou texte non numérique |
| `TypeError` | Calcul avec du texte, avec `None`, ou virgule oubliée dans `print` |
| `NameError` | Variable inconnue (faute de frappe, ou paramètre d'une autre fonction) |

## VS Code
| Action | Raccourci |
|---|---|
| Enregistrer | `Ctrl + S` (avant chaque lancement) |
| Lancer | `Ctrl + F5` ou ▶ |
| Arrêter un programme bloqué | `Ctrl + C` dans le terminal |
| « OVR » affiché en bas | Touche `Inser` pour revenir en mode normal |

- Le code s'écrit dans le **fichier**, jamais dans le terminal.
- Question affichée + curseur → le programme **attend** ta réponse.
- `PS C:\...>` affiché → le programme est **terminé**.

## Conventions
- Noms de variables en minuscules, sans accent : `prix_ht`, `quantite`.
- `_` à la place des espaces dans les noms (pas dans les textes affichés).
- 4 espaces de décalage (touche `Tab`).
