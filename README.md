# Programa_UIDE

## Generador seguro de contraseñas en Python

### 1. Descripción del proyecto

Para la actividad **«Autónomo 2»**, he decidido desarrollar un programa generador de contraseñas seguras utilizando el lenguaje de programación Python 3 y el entorno de desarrollo integrado Spyder.

El objetivo del programa es generar contraseñas aleatorias mediante la selección de diferentes tipos de caracteres, permitiendo al usuario establecer la longitud y elegir si desea incluir letras mayúsculas, letras minúsculas, números y símbolos especiales.

### Funcionamiento general del programa

El funcionamiento del generador seguro de contraseñas sigue la siguiente secuencia:

1. Importar las librerías necesarias.
2. Iniciar el menú principal.
3. Solicitar la longitud de la contraseña.
4. Validar que la longitud sea igual o superior a ocho caracteres.
5. Solicitar los tipos de caracteres que se desean incluir.
6. Comprobar que se haya seleccionado al menos un tipo de carácter.
7. Verificar que la longitud permita incluir todos los tipos seleccionados.
8. Seleccionar al menos un carácter de cada tipo elegido.
9. Completar la contraseña mediante un ciclo `while`.
10. Mezclar aleatoriamente los caracteres.
11. Mostrar la contraseña generada.
12. Preguntar al usuario si desea generar otra contraseña o finalizar el programa.


### 2. Librerías utilizadas

Para desarrollar el programa se utilizan dos librerías:

- **secrets:** permite generar valores aleatorios de manera segura, especialmente para contraseñas, tokens de seguridad y códigos de autenticación.
- **string:** proporciona conjuntos de caracteres que pueden utilizarse para construir contraseñas, como letras mayúsculas, minúsculas y números.

### 3. Desarrollo y explicación del código

#### 3.1. Creación de la función generadora

Se utiliza la palabra reservada `def` para crear una función denominada `generar_contrasena`.

Esta función recibe cinco parámetros que determinan las características de la contraseña:

1. `longitud`: establece la cantidad de caracteres que tendrá la contraseña.
2. `mayusculas`: indica si se incluirán letras mayúsculas.
3. `minusculas`: indica si se incluirán letras minúsculas.
4. `numeros`: indica si se incluirán números.
5. `simbolos`: indica si se incluirán caracteres especiales.

La función permite organizar el proceso de generación de contraseñas y recibir los datos necesarios desde el menú principal.

#### 3.2. Creación de variables y listas

Se crean dos elementos para almacenar los caracteres que se utilizarán durante el proceso:

**Variable caracteres:**

Se crea la variable `caracteres = ""` y se le asigna una cadena vacía.

En esta variable se almacenarán todos los caracteres disponibles para generar la contraseña, según las opciones seleccionadas por el usuario.

**Lista contrasena:**

Se crea una lista vacía denominada `contrasena = []`.

Esta lista almacenará individualmente los caracteres que formarán la contraseña final. Se utiliza una lista porque permite agregar elementos y modificar su orden posteriormente.

#### 3.3. Selección de los tipos de caracteres

Para seleccionar los caracteres que se utilizarán en la contraseña, se emplean estructuras de control condicionales mediante la instrucción `if`.

Estas estructuras permiten evaluar determinadas condiciones y ejecutar instrucciones cuando se cumplen.

En este caso, se comprueba si el usuario seleccionó incluir mayúsculas, minúsculas, números o símbolos.

Cuando una condición es verdadera (`True`), se ejecutan dos instrucciones:

- Se agregan los caracteres correspondientes a la variable `caracteres`, utilizando el operador `+=`.
- Se selecciona un carácter aleatorio mediante `secrets.choice()` y se agrega a la lista `contrasena` utilizando el método `append()`.

Este procedimiento garantiza que la contraseña contenga al menos un carácter de cada tipo seleccionado por el usuario.

#### 3.4. Completar la longitud de la contraseña

Para completar la cantidad de caracteres solicitada se utiliza un ciclo repetitivo `while`.

La condición empleada es:

`while len(contrasena) < longitud:`

En esta instrucción se utilizan dos elementos importantes:

- `len()`: permite determinar cuántos elementos contiene actualmente la lista `contrasena`.
- `< longitud`: comprueba si la cantidad de elementos es menor que la longitud solicitada por el usuario.

Mientras se cumpla esta condición, el programa selecciona caracteres aleatorios mediante `secrets.choice(caracteres)` y los agrega a la lista utilizando `append()`.

El ciclo se repite hasta alcanzar la cantidad de caracteres solicitada.

#### 3.5. Mezclar los caracteres de la contraseña

Una vez completada la longitud, se utiliza la siguiente instrucción:

`secrets.SystemRandom().shuffle(contrasena)`

Esta instrucción mezcla aleatoriamente el orden de los elementos almacenados en la lista `contrasena`.

Su finalidad es evitar que los caracteres mantengan el mismo orden en el que fueron agregados inicialmente.

Posteriormente, se utiliza:

`return "".join(contrasena)`

La instrucción `join()` permite unir todos los elementos de la lista y convertirlos en una sola cadena de texto.

Finalmente, `return` devuelve la contraseña generada para que pueda utilizarse en el menú principal.

### 4. Creación del menú principal

#### 4.1. Definición de la función menu()

Se utiliza la palabra reservada `def` para crear una función denominada `menu()`.

Esta función se encarga de controlar la interacción con el usuario, solicitar la información necesaria, validar los datos ingresados y mostrar la contraseña generada.

Para presentar el menú en pantalla se utiliza la instrucción `print()`, que permite mostrar mensajes e información al usuario.

#### 4.2. Solicitud de la longitud de la contraseña

Se utiliza la instrucción `input()` para solicitar al usuario que ingrese la longitud deseada para su contraseña.

El dato ingresado se convierte en un número entero mediante la función `int()` y se almacena en la variable `longitud`.

Para comprobar que el usuario ingrese una longitud válida se utiliza una estructura condicional `if`.

La condición `if longitud < 8` verifica que la contraseña tenga al menos ocho caracteres.

Si el valor ingresado es menor que ocho, se muestra un mensaje de error y se utiliza `continue` para regresar al inicio del ciclo y solicitar nuevamente la longitud.

Cuando el usuario ingresa un valor válido, se utiliza `break` para finalizar el ciclo de validación y continuar con la ejecución del programa.

#### 4.3. Manejo de errores mediante try y except

Se utiliza la estructura `try/except` para controlar posibles errores durante el ingreso de información.

El bloque `try` intenta ejecutar las instrucciones correspondientes.

Si el usuario ingresa un dato que no puede convertirse en un número entero, por ejemplo una palabra, se produce un error de tipo `ValueError`.

En ese caso, se ejecuta el bloque `except`, que muestra un mensaje indicando que se debe ingresar un número entero.

Esto permite controlar los datos incorrectos y evitar que el programa se cierre inesperadamente por este motivo.

#### 4.4. Selección de los caracteres

Mediante la instrucción `input()` se solicita al usuario que indique si desea incluir los diferentes tipos de caracteres.

Se utiliza el método `.lower()` para convertir las respuestas ingresadas a letras minúsculas.

Posteriormente, se utiliza el operador de comparación `==` para comprobar si la respuesta es igual a la letra `"s"`.

El resultado de esta comparación es un valor booleano:

- `True`: cuando el usuario responde afirmativamente.
- `False`: cuando la respuesta es diferente de `"s"`.

Estos valores se almacenan en las variables `mayusculas`, `minusculas`, `numeros` y `simbolos`.

#### 4.5. Validación de los tipos de caracteres seleccionados

Se utiliza una estructura condicional `if` junto con los operadores lógicos `not` y `or` para comprobar que el usuario haya seleccionado al menos un tipo de carácter.

El operador `or` permite evaluar varias condiciones y devuelve un resultado verdadero cuando al menos una de ellas es verdadera.

Por otra parte, `not` invierte el resultado de una condición.

Si ninguna opción fue seleccionada, se muestra un mensaje de error y se utiliza `return` para finalizar la ejecución de la función `menu()`.

De esta manera se evita intentar generar una contraseña sin caracteres disponibles.

#### 4.6. Validación de la longitud y los tipos seleccionados

Se utiliza la instrucción:

`cantidad_tipos = sum([mayusculas, minusculas, numeros, simbolos])`

La función `sum()` permite sumar los valores contenidos en la lista.

En Python, los valores booleanos pueden representarse numéricamente: `True` equivale a 1 y `False` equivale a 0.

Por lo tanto, esta instrucción permite determinar cuántos tipos de caracteres seleccionó el usuario.

Posteriormente, se utiliza una condición `if` para comprobar que la longitud solicitada sea suficiente para incluir al menos un carácter de cada tipo seleccionado.

Si la longitud es inferior a la cantidad de tipos seleccionados, se muestra un mensaje de error y se utiliza `return` para finalizar la función `menu()`.

#### 4.7. Llamada a la función generadora

Una vez que los datos han sido validados, se realiza la llamada a la función `generar_contrasena()`.

Se envían los cinco parámetros necesarios:

- Longitud.
- Mayúsculas.
- Minúsculas.
- Números.
- Símbolos.

La función procesa esta información, genera la contraseña y devuelve el resultado mediante `return`.

Finalmente, el resultado se almacena en la variable `contrasena`.

#### 4.8. Mostrar la contraseña generada

Se utiliza la instrucción `print()` para mostrar en pantalla la contraseña generada.

También se incluyen líneas de separación mediante caracteres especiales para organizar visualmente la información y facilitar su lectura.

### 5. Ejecución del programa principal

Para permitir que el usuario genere varias contraseñas sin tener que ejecutar nuevamente el programa, se utiliza un ciclo repetitivo `while True`.

Dentro de este ciclo se realiza la llamada a la función `menu()`, que ejecuta el proceso de solicitud de información, validación y generación de contraseñas.

Una vez finalizado este proceso, se utiliza `input()` para preguntar al usuario si desea generar otra contraseña.

La respuesta se almacena en la variable `continuar` y se convierte a minúsculas mediante `.lower()`.

Posteriormente, se utiliza la condición:

`if continuar != "s":`

El operador `!=` significa diferente de. Por lo tanto, si la respuesta no es `"s"`, el programa muestra un mensaje de despedida y utiliza `break` para finalizar el ciclo principal.

Si el usuario responde `"s"`, el ciclo vuelve a ejecutarse y se presenta nuevamente el menú.