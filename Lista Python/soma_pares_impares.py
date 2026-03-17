a, b, c, d = map(int, input().split())
pares = 0
impares = 0
# a
if a % 2 == 0:
    pares += a
else:
    impares += a

#b
if b % 2 == 0:
    pares += b
else:
    impares += b

#c
if c % 2 == 0:
    pares += c
else:
    impares += c

#d
if d % 2 == 0:
    pares += d
else:
    impares += d

print(pares)
print(impares)





