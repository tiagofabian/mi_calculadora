print("\n === Mi primera calculadora === \n");

valor_1 = int(input("Ingrese valor 1: "))
valor_2 = int(input("Ingrese valor 2: "))

operador = input(" Ingresa el Operador ( + , -, *, / ): ")

if operador == "+":
  print("El resultado de la suma es:", valor_1 + valor_2);
elif operador == "-":
  print("El resultado de la suma es:", valor_1 - valor_2);
elif operador == "*":
  print("El resultado de la suma es:", valor_1 * valor_2);
elif operador == "/":
  print("El resultado de la suma es:", valor_1 / valor_2);
else:
  print(" Operador no Valido")