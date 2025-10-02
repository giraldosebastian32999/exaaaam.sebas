import random

n = int(input("Cantidad de números a validar: "))
numeros = []

for _ in range(n):
    digitos = random.randint(3, 5)
    if digitos == 3:
        num = random.randint(100, 999)
    elif digitos == 4: 
        num = random.randint(1000, 9999)
    else: 
        num = random.randint(10000, 99999)
    numeros.append(num)

print("Números generados:", ', '.join(map(str, numeros)))
print("Resultados:")

for num in numeros: 
    suma = sum(int(d) for d in str(num))
    invertido = int(str(num)[::-1])
    
    if suma % 2 == 0 and invertido % 3 == 0: 
        print(f"{num} -> Si  (suma={suma} es par, invertido={invertido} divisible entre 3 -> Si)")
    else:
        # Determinar cuál condición no se cumple
        suma_par = "par" if suma % 2 == 0 else "impar"
        inv_div = "divisible entre 3" if invertido % 3 == 0 else "no divisible entre 3"
        
        if suma % 2 == 0 and invertido % 3 != 0:
            print(f"{num} -> No  (suma={suma} es {suma_par} -> pero invertido={invertido} {inv_div} -> cumple solo 1 condición -> No)")
        elif suma % 2 != 0 and invertido % 3 == 0:
            print(f"{num} -> No  (suma={suma} es {suma_par} -> pero invertido={invertido} {inv_div} -> cumple solo 1 condición -> No)")
        else:
            print(f"{num} -> No")