autorizado = False #Valor de Autorizado

if autorizado: # Si autorizado es verdadero
    print('Puede ingresar') # se ejecuta esta linea
else: # si no es verdadero
    print('No puede ingresar') # entonces se ejecuta esta linea

entero = 99 #Valor de la variable entero
if entero == 99: # si entero es 99
    print('Es 99') #ejecuta esta linea
elif entero == 100: # pero si es 100
    print('Es 100') # ejecuta esta linea
else: # pero si no cumple las condicionales anteriores
    print('No es 99 ni 100') # entonces ejecuta esta lina

color = 'verde'

match color:
    case 'verde':
        print('Exito')
    case 'amarillo':
        print('Advertencia')
    case _:
        print('Error')
    