# Definimos el alfabeto y el lenguaje
alfabeto = {'a', 'b'}
L = {'a', 'b', 'ab', 'ba', 'aa'}

# Solicitamos una palabra al usuario
palabra = input("Ingrese una palabra: ")

# Verificamos si la palabra pertenece al lenguaje L
if palabra in L:
    print(f"La palabra '{palabra}' pertenece al lenguaje L.")
else:
    print(f"La palabra '{palabra}' NO pertenece al lenguaje L.")
