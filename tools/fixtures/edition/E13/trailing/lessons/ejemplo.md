# Ejemplo

```awk
{ t += h = 10 + RT }     # the die, and the running total
{ n++ }                  # un contador de tarjetas
```

```apl
Alive←40≥T               ⍝ 1 until the total passes 40
```

```text
Depuración  12   46      <- crossing card: the total before it was 34
Reuniones   15   15      <- tarjeta que cruza el tope
# program output: the die is the one that the program wrote
```

```awk
t > 40 { exit }          # the stop rule
```
