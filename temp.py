
import secrets
import string

def generar_contrasena(longitud, mayusculas, minusculas, numeros, simbolos):

    caracteres = ""
    contrasena = []

    if mayusculas:
        caracteres += string.ascii_uppercase
        contrasena.append(secrets.choice(string.ascii_uppercase))

    if minusculas:
        caracteres += string.ascii_lowercase
        contrasena.append(secrets.choice(string.ascii_lowercase))

    if numeros:
        caracteres += string.digits
        contrasena.append(secrets.choice(string.digits))

    if simbolos:
        caracteres += "!@#$%&*+-_?"

        contrasena.append(secrets.choice("!@#$%&*+-_?"))

    # Completar la longitud de la contraseña
    while len(contrasena) < longitud:
        contrasena.append(secrets.choice(caracteres))

    # Mezclar los caracteres de la contraseña
    secrets.SystemRandom().shuffle(contrasena)

    return "".join(contrasena)


def menu():

    print("\n================================")
    print("   GENERADOR DE CONTRASEÑAS")
    print("================================")

    while True:

        try:
            longitud = int(input("\nIngrese la longitud de la contraseña (mínimo 8): "))

            if longitud < 8:
                print("Error: La contraseña debe tener al menos 8 caracteres.")
                continue

            break

        except ValueError:
            print("Error: Debe ingresar un número entero.")

    print("\nSeleccione los tipos de caracteres:")

    mayusculas = input("¿Incluir letras mayúsculas? (s/n): ").lower() == "s"

    minusculas = input("¿Incluir letras minúsculas? (s/n): ").lower() == "s"

    numeros = input("¿Incluir números? (s/n): ").lower() == "s"

    simbolos = input("¿Incluir símbolos? (s/n): ").lower() == "s"

    if not (mayusculas or minusculas or numeros or simbolos):
        print("\nError: Debe seleccionar al menos un tipo de carácter.")
        return

    cantidad_tipos = sum([mayusculas, minusculas, numeros, simbolos])

    if longitud < cantidad_tipos:
        print("\nError: La longitud no permite incluir todos los tipos seleccionados.")
        return

    contrasena = generar_contrasena(
        longitud,
        mayusculas,
        minusculas,
        numeros,
        simbolos
    )

    print("\n================================")
    print("CONTRASEÑA GENERADA:")
    print("================================")
    print(contrasena)
    print("================================")


# Programa principal

while True:

    menu()

    continuar = input("\n¿Desea generar otra contraseña? (s/n): ").lower()

    if continuar != "s":
        print("\nGracias por utilizar el generador de contraseñas.")
        break




    