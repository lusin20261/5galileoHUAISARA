print("=============================================")
print("  Mi Calculadora  ")
print("=============================================")

while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1.sumar")
    print("2.resta")
    print("3.multiplicacion")
    print("4.divicion")
    print("5.potencia")
    print("6.radicacion")
    print("7.salida")
    print("===========================================")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa tu segundo número")
        num2 = int (num2)
        print("El resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int (num2)
        print("El resultado de la resta es:",num1 - num2)

    elif opcion == "3":
            num1 = input("Ingresa el primer número: ")
            num1 = int (num1)
            num2 = input("Ingresa el segundo número")
            num2 = int (num2)
            print( "El resultado del por es:",num1 * num2 )

    elif opcion == "4":
            num1 = input ("Ingresa el primer número")
            num1 = int (num1)
            num2 = input ("Ingresa tu segundo número")
            num2 = int (num2)
            print("El resultado de la division es:",num1 / num2)

    elif opcion == "5":
            num1 = input("Ingresa tu primer número")
            num1 = int (num1)
            num2 = input ("Ingresa tu segundo número")
            num2 = int(num2)
            print("El resultado de la potencia es:",num1 ** num2 )

    elif opcion == "6":
            num1 = input ("Ingresa tu primer número")
            num1 = int  (num1)
            num2 = input ("Ingresa tu segundo número")
            num2 = int ( num2)
            print ("El resultado de la radicasion:",num1 **(1/num2))
    elif opcion == "7":
           print("¡Gracias por usar la calculadora!")
           break

           print("OPCIÓN incorrecta.intenta nuevamente.")

        #Aqui podemos agregar mas opciones , como el por y division

print("=============================")
print("           ¡HASTA PRONTO!        ") 
print("=============================")  

        

    
        
