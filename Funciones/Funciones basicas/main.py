def sumar(primero, segundo): # funcion para sumar el primero con el segundo
    return primero + segundo # retornar la suma de primero y segundo

resultado = sumar(3,4) #agrega lso valores a sumar
print(resultado) # imprimir el resultado

resultado = sumar(5,10)
print(resultado)

entero = 50 # declaracion de variable entero

def multiplicar(primero, segundo): # funcion para multiplicar 2 numeros
    print(primero * segundo) # no lo retorna solo lo imprime

multiplicar(entero, 3) # valores a multiplicar

animales = ['leon', 'tigre', 'elefante'] # declaración de lista 1
personas = ['lebron', 'shak', 'bobba'] # declaración de lista 2

def imprimirPrimerElemento(lista): # función para imprimri el primer elemento de una lista
    print(lista[0]) # imprimir el elemento 0 de la lista

imprimirPrimerElemento(personas) #indica que lista se toma en cuenta

def imprimirSegundoElemento(lista): #imprimeir el segundo elemento de la lista
    print(lista[1]) # imprime el elemento 1 de la lista

imprimirSegundoElemento(animales) #indica que lista toma en cuenta
