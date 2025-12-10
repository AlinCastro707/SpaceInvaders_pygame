
'''
numero1 = int(input("Ingresa un numero:"))
numero2 = int(input("ingresa otro numero que sea mayor al primero: "))

variable2 = input("piensa en un numero que se encuentre estre esos dos numeros, listo? [si/no]")

num_correcto = False

numero_medio = (numero1 + numero2)//2

while num_correcto == False: 
    pregunta1 = input(f"tu numero es {numero_medio}? [si/no]")
    if pregunta1 == "no":
        pregunta = input(f"Entonces tu numero es mayor que {numero_medio}?[si/no]")
        if pregunta == "si":
            numero1 = numero_medio
            numero_medio = (numero_medio + numero2)//2
        else:
            numero2 = numero_medio
            numero_medio = (numero_medio + numero1)//2
    if pregunta1 == "si":
        num_correcto = True
        print("El numero ha sido encontrado con exito")
'''
''''
numero1 = int(input("ingresa un numero: "))
numero2 = int(input("ingresa otro numero: "))

mcd_correcto = False


while mcd_correcto == False:
    restante = numero1 % numero2
    multiplicadores = numero1 //numero2
    operacion = (multiplicadores * numero2) + restante 
    numero1 = numero2
    numero2 = restante
    if restante == 0:
        mcd_correcto = True
        print(f"El maximo comun divisor es: {numero1}")
'''