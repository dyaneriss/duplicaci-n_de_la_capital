print("-----Bienvenido-----")

print()
print()
print("-------------------------------------")
print("-----Digite su capital-----")
print("-------------------------------------")
c = float(input("Digite su capital: "))

x = c * 2
n = 0

while c < x:
    c = c * 1.05
    n = n + 1

print("Su capital se ha duplicado en", n, "meses.")
print("Su capital final es de", c)