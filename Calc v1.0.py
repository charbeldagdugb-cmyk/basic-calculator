import math
#Menú
print("____"*25)
print("")
print("Calculadora v1.0")
print("____"*25)
print("")

#Pregunta al usuario que tipo de operación desea realizar
print("____"*25)
print("")
print("¿Qué operación desea realizar?")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")
print("5. Potencia")
print("6. Raíz cuadrada")
print("7. Salir")
print("8. Operaciones combinadas")
print("____"*25)
print("")

#Ingresa la opción deseada
opcion = input("")
if opcion == "1":
    print("Has seleccionado Suma")
    print("")
    num_n = 0
elif opcion == "2":
    print("Has seleccionado Resta")
    print("")
    num_n = 0
elif opcion == "3":
    print("Has seleccionado Multiplicación")
    print("")
    num_n = 0
elif opcion == "4":
    print("Has seleccionado División")
    print("")
    num_n = 0
elif opcion == "5":
    print("Has seleccionado Potencia")
    print("")
    num_n = 0
elif opcion == "6":
    print("Has seleccionado Raíz cuadrada")
    print("")
    num_n = 0
elif opcion == "7":
    print("Has seleccionado Salir")
    print("")
    exit()
elif opcion == "8":
    print("Has seleccionado Operaciones combinadas")
    print("")
    num_n = 0
else:
    print("Opción no válida")
    print("")
    exit()

#Ingresa el primer número
num = input("")

#Verifica que el número sea un número
try:
    num = float(num)
except ValueError:
    print("El valor ingresado no es un número")
    exit()

# Si la operación es una de las que acumulan (suma, resta, multiplicación, división),
# mostramos inmediatamente el signo de la operación junto con el valor inicial ingresado.
# En caso de ser suma, resta, multiplicación o división, se realiza la operación continuamente hasta que el usuario ingrese "salir"
# luego de cada numero ingresado, muestra su signo respectivo para indicar que se está realizando la operación
# muestra el resultado de la operación cada vez que se ingresa un número

if opcion in ("1", "2", "3", "4"):
    signs = {"1": "+", "2": "-", "3": "*", "4": "/"}
    print(signs[opcion], num)

if opcion == "1":
    while True:
        num_n = input("")
        if num_n == "salir":
            print("El resultado de la suma es: ", num)
            exit()
        try:
            num_n = float(num_n)
        except ValueError:
            print("El valor ingresado no es un número")
            continue
        num += num_n
        print("+", end=" ")
        print(num)
elif opcion == "2":
    while True:
        num_n = input("")
        if num_n == "salir":
            print("El resultado de la resta es: ", num)
            exit()
        try:
            num_n = float(num_n)
        except ValueError:
            print("El valor ingresado no es un número")
            continue
        num -= num_n
        print("-", end=" ")
        print(num)
elif opcion == "3":
    while True:
        num_n = input("")
        if num_n == "salir":
            print("El resultado de la multiplicación es: ", num)
            exit()
        try:
            num_n = float(num_n)
        except ValueError:
            print("El valor ingresado no es un número")
            continue
        num *= num_n
        print("*", end=" ")
        print(num)
elif opcion == "4":
    while True:
        num_n = input("")
        if num_n == "salir":
            print("El resultado de la división es: ", num)
            exit()
        try:
            num_n = float(num_n)
        except ValueError:
            print("El valor ingresado no es un número")
            continue
        if num_n == 0:
            print("No se puede dividir entre cero")
            continue
        num /= num_n
        print("/", end=" ")
        print(num)
elif opcion == "5":
    num_n = input("Ingrese el exponente: ")
    try:
        num_n = float(num_n)
    except ValueError:
        print("El valor ingresado no es un número")
        exit()
    num = math.pow(num, num_n)
    print("El resultado de la potencia es: ", num)
elif opcion == "6":
    if num < 0:
        print("No se puede calcular la raíz cuadrada de un número negativo")
        exit()
    num = math.sqrt(num)
    print("El resultado de la raíz cuadrada es: ", num)
elif opcion == "8":
    print("Ingrese la expresión matemática (ej: 5 + 3 * 2, 10 / 2 - 1, etc.)")
    print("Operadores permitidos: +, -, *, /, ** (potencia), sqrt()")
    print("Digite 'salir' cuando termine")
    print("")
    
    while True:
        expresion = input("Expresión: ")
        if expresion.lower() == "salir":
            print("Gracias por usar la calculadora")
            exit()
        
        # Validar y evaluar la expresión
        try:
            # Reemplazar sqrt() con math.sqrt()
            expresion_segura = expresion.replace("sqrt", "math.sqrt")
            
            # Evaluar respetando jerarquía de operaciones
            resultado = eval(expresion_segura)
            
            print(f"Resultado: {expresion} = {resultado}")
            print("")
        except ZeroDivisionError:
            print("Error: No se puede dividir entre cero")
            print("")
        except ValueError as e:
            print(f"Error: Valor inválido en la expresión - {e}")
            print("")
        except SyntaxError:
            print("Error: Sintaxis inválida en la expresión")
            print("")
        except Exception as e:
            print(f"Error: {e}")
            print("")