div = '---------------------------------'

print("==BIENVENIDO AL ANALIZADOR DE FRASES==\n")

print(div)
#Pidiendo la frase al usuario
frase = input("Ingrese una frase y se procedera a analizarla: ")

#Limpiando la frase de espacios 
frase_limpia = frase.strip()

#Si no hay nada cerrar programa
if not frase_limpia:
    print(div)
    print("La frase no puede estar vacia")
    print(div)   
    exit()

#Si la frase solo son numeros salir del programa
if frase_limpia.isnumeric() :
    print(div)
    print("No se puede ingresar numeros")
    print(div)
    exit()

#Primera letra mayusc
frase_completa = frase_limpia.capitalize()

print(div)
# Contando y mostrando caracteres con espacio incluido
print(f"Su frase tiene {len(frase_completa)} caracteres, contando los espacios.")

#Separando las palabras
frase_separada = frase_completa.split()

#Contando elementos de lista
palabras_frase = len(frase_separada)

print(div)
#Mostrando cantidad de palabras
print(f"Su frase tiene {palabras_frase} palabras.")

print(div)
#Buscando vocales al inicio
if frase_completa.startswith("A"):
    print("Su frase inicia con la vocal A.")
    
elif frase_completa.startswith("E"):
    print("Su frase inicia con la vocal E.")
    
elif frase_completa.startswith("I"):
    print("Su frase inicia con la vocal I.")
    
elif frase_completa.startswith("O"):
    print("Su frase inicia con la vocal O.")
    
elif frase_completa.startswith("U"):
    print("Su frase inicia con la vocal U.")
    
else:
    print("Su frase no inicia con vocal.")

print(div)

frase_minusc = frase_completa.lower()

#Buscando palabra especifica
if frase_minusc.count("hola") > 0:
    print('Su frase contiene la palabra "hola"')

else:
    print('Su frase no contiene la palabra "hola"')
     
print(div)    
#Transformando la frase
print(f"Su frase en mayusculas es : {frase_completa.upper()}") 
print(f"Su frase en minusculas es : {frase_completa.lower()}")
print(f"Su frase en formato titulo es : {frase_completa.title()}")

print(div) 