###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
def saludar_a(nom, salutacio="Hola"):
    print(f"{salutacio}, {nom}!")

saludar_a("Anna")
saludar_a("Marc", "Bon dia")
# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.
def es_parell(numero):
    return numero % 2 == 0

print(es_parell(4))
print(es_parell(7))
# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.
def mitjana(numeros):
    suma = 0
    for num in numeros:
        suma += num
    return suma / len(numeros)

print(mitjana([10, 20, 30, 40, 50]))
# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.
def sumar_tot(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sumar_tot(4, 6))
print(sumar_tot(1, 2, 3, 4, 5))
print(sumar_tot(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().
def taula_multiplicar(numero, limit=10):
    for i in range(1, limit + 1):
        print(f"{numero} x {i} = {numero * i}")

taula_multiplicar(6)
taula_multiplicar(4, 5)
# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).
def calcular_factorial(n):
    factorial = 1
    i = 1
    while i <= n:
        factorial *= i
        i += 1
    return factorial

def trobar_maxim(numeros):
    maxim = numeros[0]
    for num in numeros:
        if num > maxim:
            maxim = num
    return maxim

print("Factorial de 5:", calcular_factorial(5))
print("Màxim de la llista:", trobar_maxim([15, 5, 25, 10, 20]))
# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.
def calcular_factorial(n):
    factorial = 1
    i = 1
    while i <= n:
        factorial *= i
        i += 1
    return factorial

def trobar_maxim(numeros):
    maxim = numeros[0]
    for num in numeros:
        if num > maxim:
            maxim = num
    return maxim

print("Factorial de 5:", calcular_factorial(5))
print("Màxim de la llista:", trobar_maxim([15, 5, 25, 10, 20]))
# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.
def comptar_vocals(text):
    vocals = "aeiou"
    comptador = 0
    for lletra in text.lower():
        if lletra in vocals:
            comptador += 1
    return comptador

print(comptar_vocals("Programacio en Python"))
# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.
def minim_i_maxim(numeros):
    minim = numeros[0]
    maxim = numeros[0]
    for num in numeros:
        if num < minim:
            minim = num
        if num > maxim:
            maxim = num
    return minim, maxim

valor_minim, valor_maxim = minim_i_maxim([15, 5, 25, 10, 20])
print(f"Mínim: {valor_minim}, Màxim: {valor_maxim}")
# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.
def es_palindrom(text):
    text_net = text.lower()
    return text_net == text_net[::-1]

print(es_palindrom("Radar"))
print(es_palindrom("Python"))
