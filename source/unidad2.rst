Variables, tipos de datos y operadores
=======================================

.. image:: _static/img/unidad2/img_unidad2.png
    :alt: Componentes físicos de un sistema electrónico
    :class: imagen-tarjeta

En el tema anterior aprendiste a escribir tus primeros programas en Python, mostrar información en la consola y ejecutar instrucciones de forma secuencial.

Sin embargo, aquellos programas mostraban siempre la misma información. Un robot real necesita almacenar datos, conocer el nivel de su batería, calcular distancias, interpretar las mediciones de sus sensores y actualizar su estado.

En este tema aprenderás a almacenar y manipular información, realizar cálculos y crear programas que interactúen con el usuario.

.. container:: ejemplo-destacado

  .. rubric:: ¿Qué vas a aprender?

  Al finalizar este tema serás capaz de:

  - Crear y modificar variables.
  - Identificar los principales tipos de datos de Python.
  - Utilizar operadores aritméticos y de asignación.
  - Comprender la prioridad de las operaciones matemáticas.
  - Solicitar información al usuario mediante input().
  - Convertir datos de un tipo a otro.
  - Mostrar resultados de forma organizada.
  - Resolver problemas mediante programas que realicen cálculos.


Las variables
--------------
¿Qué es una variable?
~~~~~~~~~~~~~~~~~~~~~~

Una variable es un almacen que utilizamos que utilizamos para guardar datos durante la ejecución de un programa. 

Podemos imaginar las variables como cajas identificadas mediante una etiqueta. Cada caja contiene un valor que podemos consultar o modificar durante la ejecución del programa.

Por ejemplo, un robot explorador podría necesitar almacenar la siguiente información:

.. image:: _static/img/unidad2/variables_robot.png
    :alt: Componentes físicos de un sistema electrónico
    :class: imagen-tarjeta

En python podemos representaar estos datos de la siguiente manera:

.. code-block:: python

    nombre = "Rover 01"
    bateria = 100
    velocidad = 2.5
    activo = True

Acamos de crear cuatro variables que contienen diferentes tipos de información.

Crear una variable 
~~~~~~~~~~~~~~~~~~~~~
Para crear una variable utilizamos el operador de asignación ``=``.

.. code-block:: python

    bateria = 100

Consultar el valor de una variable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Para mostrar el contenido de una variable utilizamos la función ``print()``.

.. code-block:: python

    nombre = "Rover 01"
    bateria = 100

    print(nombre)
    print(bateria)

Es importasnte distinguir entre mostrar una variable y mostrar un texto.


.. container:: comparacion-codigo

   .. container:: caso-codigo

      .. rubric:: Sin comillas

      .. code-block:: python

         bateria = 100
         print(bateria)

      .. container:: resultado-codigo

         .. rubric:: Resultado

         .. container:: valor-resultado

            100

      Muestra el valor de la variable.


   .. container:: caso-codigo

      .. rubric:: Con comillas

      .. code-block:: python

         bateria = 100
         print("bateria")

      .. container:: resultado-codigo

         .. rubric:: Resultado

         .. container:: valor-resultado

            bateria

      Muestra literalmente el texto.

También podemos combinar textos y variables:

.. code-block:: python

    nombre = "Rover 01"
    bateria = 100
    velocidad = 2.5

    print("Robot:", nombre)
    print("Batería:", bateria, "%")
    print("Velocidad:", velocidad, "m/s")

Modificar una variable
~~~~~~~~~~~~~~~~~~~~~~~
El valor de una variable puede cambiar durante la ejecución del programa.

.. code-block:: python

    bateria = 100
    print(bateria)

    bateria = 80
    print(bateria)

    bateria = 60
    print(bateria)

Cada nueva asignación sustituye el valor que tenía la variable.

Utilizar el valor anterior de una variable
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Una variable puede actualizarse utilizando su propio valor actual.

.. code-block:: python

    bateria = 100
    bateria = bateria - 15
    print(bateria)

.. note:: La línea ``bateria = bateria - 15`` provoca que la variable ``bateria`` cambie su valor por el resultado de restar 15 al valor de poseía, y el resultado de esta operación se vuelve a guardar en la variable ``batería`` en sustitución del anterior. 

Nombres de variables
~~~~~~~~~~~~~~~~~~~~~
Python establece determinadas reglas para nombrar las variables.

Un nombre de variable:

* Puede contener letras, números y guiones bajos ``_``.
* No puede comenzar por un número.
* No puede contener espacios.
* No puede ser una palabra reservada del lenguaje.
* Distingue entre mayúsculas y minúsculas.

.. list-table::
    :widths: 30 30 50
    :header-rows: 1
    :class: tabla-comparativa

    * - **Nombre**
      - **¿Es válido?**
      - **Motivo**
    * - ``bateria``
      - Sí
      - Nombre correcto
    * - ``nivel_bateria``
      - Sí
      - Utiliza un guión bajo
    * - ``sensor1``
      - Sí
      - Puede terminar en un número
    * - ``1sensor``
      - **No**
      - Comienza por un númerp
    * - ``nivel bateria``
      - **No**
      - Contiene espacio
    * - ``nivel-bateria``
      - **No**
      - El guión se interpreta como una resta
    * - ``for``
      - **No**
      - Es una palabra reservada

.. note:: Aunque Python admite determinados caracteres Unicode en los nombres, nosotros utilizaremos preferentemente letras sin tildes, números y guiones bajos.

.. tip:: Es recomendable utilizar nombres que indiquen qué información contiene cada variable.

.. container:: comparacion-codigo

   .. container:: caso-codigo

      .. rubric:: Poco descriptivo

      .. code-block:: python

         a = 25
         b = 60


   .. container:: caso-codigo

      .. rubric::  Recomendado

      .. code-block:: python

         temperatura = 25
         bateria = 60

Cuando una variable necesita varias palabras para definirla, utilizaremos minúsculas separadas por guiones bajos. Este estilo se conoce como **snake_case**.

.. code-block:: python

    nivel_bateria = 100
    temperatura_exterior = 24
    distancia_recorrida = 15
    velocidad_maxima = 3.5

Las constantes
~~~~~~~~~~~~~~~
En ocasiones necesitamos almacenar valores que no deberían modificarse durante la ejecución del programa.

Por convención, en Python esccribimos sus nombres utilizando mayúsculas.

.. code-block:: python

    PI = 3.1416
    BATERIA_MAXIMA = 100
    VELOCIDAD_MAXIMA = 5
    SEGUNDOS_POR_MINUTO = 60

Tipos de datos 
---------------
No toda la información que utiliza un programa es del mismo tipo. Podemos almacenar números enteros, números decimales, textos o valores que representan si algo es verdadero o falso.

Durante estos apuntes trabajaremos inicialmente con cuatro tipos de datos fundamentales.


.. container:: tipos-grid

   .. container:: tarjeta-tipo

      .. container:: tipo-etiqueta

         ``int``

      .. rubric:: Números enteros

      .. container:: tipo-valor

         100

      .. container:: tipo-descripcion

         Nivel de batería


   .. container:: tarjeta-tipo

      .. container:: tipo-etiqueta

         ``float``

      .. rubric:: Números decimales

      .. container:: tipo-valor

         2.5

      .. container:: tipo-descripcion

         Velocidad del robot


   .. container:: tarjeta-tipo

      .. container:: tipo-etiqueta

         ``str``

      .. rubric:: Cadenas de texto

      .. container:: tipo-valor

         "Rover"

      .. container:: tipo-descripcion

         Nombre del robot


   .. container:: tarjeta-tipo

      .. container:: tipo-etiqueta

         ``bool``

      .. rubric:: Valores booleanos

      .. container:: tipo-valor

         True

      .. container:: tipo-descripcion

         Motor activado

Números enteros : ``int``
~~~~~~~~~~~~~~~~~~~~~~~~~
Representan números sin parte decimal. Pueden ser positivos, negativos o cero.

.. code-block:: python

    edad = 15
    bateria = 100
    numero_sensores = 4
    temperatura = -5

Los utilizamos para almacenar cantidades, contar movimientos, registrar pulsaciones de botones o representar posiciones.

Números decimales: ``float``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Representan números en coma flotante, que permiten trabajar con valores decimales.

.. code-block:: python

    velocidad = 2.5
    distancia = 12.75
    temperatura = 23.6
    voltaje = 3.3

.. warning:: Recuerda que en Python los decimales se escriben utilizando punto, no una coma.

Cadenas de texto: ``str``
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Una cadena de texto, también denominada **string**, es una secuencia de caracteres delimitada mediante comillas simples o dobles.

.. code-block:: python

    nombre = "Rover 01"
    estado = "En funcionamiento"
    planeta = "Marte"

Una cadena también puede contener números, pero eso no significa que Python los interprete como valores numéricos.

.. list-table::
    :widths: 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Valor**
      - **Tipo de dato**
    * - ``100``
      - ``int``
    * - ``"100"``
      - ``str``
    * - ``2.5``
      - ``float``
    * - ``"2.5"``
      - ``str``    

Valores booleanos: ``bool``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~  
Representan únicamente dos valores:

.. image:: _static/img/unidad2/img_boolean.png
    :align: center
    :scale: 30%
    :class: imagen-separada

.. code-block:: python

    motor_activado = True
    obstaculo_detectado = False
    alarma_activada = False

Los valores booleanos se escriben sin comillas y con la **primera letra en mayúscula**.

Serán fundamentales cuando estudiemos los condicionales y cuando necesitemos representar el estado de sensores y actuadores.

Conocer el tipo de una variable: ``type()``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~  
Python dispone de la función ``type()``, que permite conocer el tipo de un dato.

.. code-block:: python

    nombre = "Rover"
    bateria = 100
    velocidad = 2.5
    activo = False

    print(type(nombre))
    print(type(bateria))
    print(type(velcidad))
    print(type(activo))

Tipado dinámico 
~~~~~~~~~~~~~~~~~~~~  
Python es un lenguaje de tipado dinámico. Esto quiere decir que una variable puede quedar asociada a valores de diferentes tipos de datos durante la ejecución de un programa.

.. code-block:: python

    dato = 23
    print(type(dato))

    dato = "veinticinco"
    print(type(dato))

.. note:: Aunque esto es posible, como buena práctica procuraremos que cada variable mantenga un tipo de dato coherente con su finalidad.

Operadores aritméticos
------------------------
Los operadores arirméticos permite realizar cálculos matemáticos.

Tabla de operadores
~~~~~~~~~~~~~~~~~~~~
.. list-table::
    :widths: 30 30 30 30
    :header-rows: 1
    :class: tabla-comparativa

    * - **Operador**
      - **Operación**
      - **Ejemplo**
      - **Resultado**
    * - ``+``
      - Suma 
      - 10 + 3
      - 13
    * - ``-``
      - Resta  
      - 10 - 3
      - 7  
    * - ``*``
      - Multiplicación  
      - 10 * 3
      - 30
    * - ``/``
      - División  
      - 10 / 4
      - 2.5
    * - ``//``
      - División entera 
      - 10 // 3
      - 3
    * - ``%``
      - Resto o módulo 
      - 10 % 3
      - 1
    * - ``**``
      - Potencia 
      - 10 ** 3
      - 1000    

Operaciones con variables
~~~~~~~~~~~~~~~~~~~~~~~~~
No es necesario escribir directamente los números dentro de una operación. Podemos usar variables.

.. code-block:: python

    velocidad = 2
    tiempo = 15

    distancia = velocidad * tiempo

    print("Distancia recorrida:", distancia, "metros")

.. container:: bloque-didactico bloque-ejemplo

   .. rubric:: Aplicación práctica de ``//`` y ``%``

   Vamos a ver un ejemplo donde aplicamos los operadores de división entera ``//`` y módulo ``%``.

   El ejemplo consiste en una conversión de tiempo. Imagina que un sensor ha estado funcionando durante 145 segundos y queremos expresar ese tiempo en minutos y segundos.

   .. code-block:: python

    tiempo_total = 145
    minutos = tiempo_total // 60
    segundos = tiempo_total % 60

    print(minutos, "minutos y", segundos, "segundos")

Operadores de asignación 
-------------------------
Ya hemos visto que usar el operardor ``=`` sirve para asignar valores a las variables, ya sea de manera directa o como resultado de operaciones matemáticas.
Python también permite combinar la asignación con diferentes operaciones matemáticas cuando involucran a una única variable, así nos encontramos con la siguiente tabla de equivalencias:

En cada ejemplo suponemos que ``x`` tiene inicialmente el valor ``10``.

.. list-table::
    :widths: 30 30 30 30
    :header-rows: 1
    :class: tabla-comparativa

    * - **Operador**
      - **Ejemplo**
      - **Equivalencia**
      - **Resultado**
    * - ``=``
      - ``x = 5`` 
      - ``x = 5``
      - 5
    * - ``+=``
      - ``x += 5`` 
      - ``x = x + 5``
      - 15
    * - ``-=``
      - ``x -= 5`` 
      - ``x = x - 5``
      - 5
    * - ``*``
      - ``x *= 5`` 
      - ``x = x * 5``
      - 50
    * - ``/``
      - ``x /= 5`` 
      - ``x = x /5``
      - 2.0
    * - ``//``
      - ``x //= 3`` 
      - ``x = x // 3``
      - 3
    * - ``%``
      - ``x %= 3`` 
      - ``x = x // 3``
      - 1
    * - ``**``
      - ``x **= 2`` 
      - ``x = x ** 2``
      - 100

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : contador de movimientos

  Este mecanismo será muy utilizado cuando estuiemos los bucles y cuando programemos pulsadores, contadores y sensores en MicroPython.

  .. code-block:: python

    # Contador de movimientos
    movimientos = 0
    movimientos += 1
    movimientos += 1
    movimiento += 1

    print("Movimientos realizados:", movimientos) 


Entrada de datos: ``input()``
------------------------------
Hasta ahora, los valores de nuestras variables estaban definidos directamente dentro del programa, bien de forma directa o bien como resultado de operaciones aritméticas.

.. code-block:: python

  nombre = "Rover"
  velocidad = 2.5
  bateria -= 10

La función ``input()`` permite solicitar información al usuario mientras el programa se está ejecutando.

Funcionamiento de ``input()``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

  nombre = input("Introduce tu nombre: ")
  print("Hola,", nombre)

El problema de ``input()``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La función ``input()`` **siempre devuelve una cadena de texto (** ``str`` **)**, aunque el usuario introduzca un número.

.. code-block:: python

  edad = input("Introduce tu edad: ")
  print(type(edad))

Esto puede producir resultados inesperados:

.. code-block:: python

  numero1 = input ("Primer número: ")
  numero2 = input ("Segundo número:")

  resultado = numero1 + numero2

  print(resultado)

.. warning:: Lo que acaba de ocurrir es que no se han sumado dos números sino que se han unido dos cadenas de texto.

Conversión de tipos de datos
-----------------------------

Python dispone de funciones que permiten convertir un valor de un tipo a otro.

Esto se conoce como conversión de tipos o **casting**.

.. list-table::
    :widths: 30 30 30 30
    :header-rows: 1
    :class: tabla-comparativa

    * - **Función**
      - **Conversión**
      - **Ejemplo**
      - **Resultado**
    * - ``int()``
      - Número entero 
      - ``int("25")``
      - ``25``
    * - ``float()``
      - Número decimal
      - ``float("2.5")``
      - ``2.5``
    * - ``str()``
      - Cadena de texto
      - ``str(25)``
      - ```"25"``
    * - ``bool()``
      - Valor booleano
      - ``bool(1)``
      - ``True``


.. container:: bloque-didactico bloque-concepto

  .. rubric:: Conversión de enteros: ``int()``

  .. code-block:: python

   texto = "25"

   numero = int(texto)
   print (numero)
   print(type(numero))
  
  Podemos combinar ``int()`` e ``input()`` en una instrucción:

  .. code-block:: python

    edad = int(input("Introduce tu edad: "))
    print ("El próximo año tendrás", edad+1, "años")



.. container:: bloque-didactico bloque-concepto

  .. rubric:: Conversión a números decimales: ``float()``

  Utilizaremos ``float()`` cuando la magnitud introducida pueda contener decimales: temperatura, velocidad, distancia, voltaje, peso, etc.

  .. code-block:: python
    
    temperatura = float(input("Introduce la temperatura: "))
    print("Temperatura registrada:", temperatura, "grados")


.. container:: bloque-didactico bloque-concepto

  .. rubric:: Conversión a texto: ``str()``

  En ocasiones necesitamos convertir un número en una cadena de texto.

  .. code-block:: python
    
    numero_serie = 25
    identificador = "ROVER-" + str(numero_serie)
    print(identificador)


.. container:: bloque-didactico bloque-concepto

  .. rubric:: Conversión a booleanos: ``bool()``
  
  En los siguientes ejemplos, el número cero y las cadenas vacías se convierten en ``False``. Los números distintos de cero y las cadenas no vacías se convierten en ``True``.

  .. code-block:: python
    
   print(bool(0))
   print(bool(1))
   print(bool(25))
   print(bool(""))
   print(bool("Hola"))


Presentación de resultados
---------------------------
Un buen programa no solamente realiza cálculos correctamente. También presenta sus resultados de manera comprensible.

.. container:: bloque-didactico bloque-concepto

  .. rubric:: Mostrar textos y variables
  
  La forma más sencilla es separar los elementos mediante comas dentro de ``print()``.

  .. code-block:: python
    
    nombre = "Rover"
    distancia = 12.5

    print("Robot:", nombre)
    print("Distancia recorrida:", distancia,"metros")


.. container:: bloque-didactico bloque-concepto

  .. rubric:: Concatenación de cadenas
  
  El operador ``+`` permite unir cadenas de texto

  .. code-block:: python
    
    nombre = "Rover"
    modelo = "X1"

    identificador = nombre + "-" + modelo
    print(identificador)

  También podemos repetir un texto utilizando el operador ``*`` y un número entero.

  .. code-block:: python
    
    print("=" * 25)
    print("CENTRO DE CONTROL")
    print("=" * 25)


.. container:: bloque-didactico bloque-concepto

  .. rubric:: Cadenas formateadas: f-strings
  
  Las **f-strings** permiten introducir variables directamente dentro de la cadena. 

  Para utilizarlas, escribimos una ``f`` antes de las comillas y colocamos las variables entre llaves.

  .. code-block:: python
    
    nombre = "Rover"
    bateria = 85

    print(f"El robot {nombre} tiene un {bateria}% de bateria")


.. container:: bloque-didactico bloque-concepto

  .. rubric:: Redondear los resultados
  
  Al utilizar cálculos con decimales podemos obtener resultados con más cifras de las necesarias.

  .. code-block:: python
    
    resultado = 10 / 3

    print(resultado)
    print(round(resultado,2))

  El segundo argumento de ``round()`` indica el número de posiciones decimales al que queremos redondear.

  Si necesitas mostrar siempre exactamente dos cifras decimales. podemos utilizar una f-string:

  .. code-block:: python

    voltaje = 3.3

    print(f"Voltaje: {voltaje:.2f} V")
  
  Esta técnica será útil para presentar mediciones de sensores.

Ejemplos prácticos
--------------------

Los siguientes programas integran los conceptos estudiados hasta ahora. Puedes ejecuatarlos en Thonny, modificar sus valores y observar cómo cambian los resultados.

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Conversor de distancia

  .. code-block:: python
    
    # Entrada de datos
    metros = float(input("Distancia en metros: "))
    
    # Procesamiento
    
    centimetros = metros * 100
    milimetros = metros * 1000
    
    # Salida de resultados
    print()
    print("CONVERSIÓN DE DISTANCIA")
    print("Metros:", metros)
    print("Centímetros:", centimetros)
    print("Milímetros:", milimetros)



.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Consumo energético de un dispositivo
  
  La energía consumida por un dispositivo que funciona a potencia constante puede calcularse mediante:

  .. math::

   E = P \cdot t

  Donde:

  - :math:`E` es la energía en vatios hora (Wh).

  - :math:`P` es la potencia en vatios (W).

  - :math:`t` es el tiempo en horas (h).
  

  .. code-block:: python
    
    print("CALCULADORA DE ENERGÍA")

    # Entrada de datos

    potencia = float(input("Potencia del dispositivo (W): "))
    minutos = float(input("Tiempo de funcionamiento (min): "))

    # Procesamiento

    horas = minutos / 60
    energia = potencia * horas

    # Salida de resultados

    print()
    print("Tiempo de funcionamiento:", horas, "horas")
    print("Energía consumida:", round(energia, 2), "Wh")


Proyecto de continuidad: misión Marte 2.0
------------------------------------------

.. image:: _static/img/unidad1/Rover.png
    :align: center
    :scale: 50%
    :class: imagen-separada

En el tema anterior simulamos los movimientos de un robot explorador utilizando únicamente mensajes de texto.

Ahora vamos a mejorar aquel programa incorporando variables, entrada de datos y operaciones matemáticas.

.. container:: bloque-didactico bloque-actividad

  .. rubric:: Objetivo

  Desarrollar un programa que permita configurar una misión de exploración y calcular información sobre el desplazamiento del robot.

  El programa utilizará un modelo simplificado en el que el consumo de batería será proporcional a la distancia recorrida.

  .. code-block:: python

    # =====================================
    # MISIÓN MARTE 2.0
    # Sistema de planificación de una misión
    # =====================================

    # Constantes del sistema

    BATERIA_INICIAL = 100
    CONSUMO_POR_METRO = 0.5

    # Entrada de datos

    print("=" * 35)
    print("       CENTRO DE CONTROL")
    print("=" * 35)

    nombre = input("Nombre del robot: ")
    velocidad = float(input("Velocidad del robot (m/s): "))

    tramo1 = float(input("Distancia del primer tramo (m): "))
    tramo2 = float(input("Distancia del segundo tramo (m): "))
    tramo3 = float(input("Distancia del tercer tramo (m): "))

    # Cálculo de la distancia total

    distancia_total = tramo1 + tramo2 + tramo3

    # Cálculo del tiempo de desplazamiento

    tiempo_total = distancia_total / velocidad

    # Cálculo del consumo de batería

    consumo = distancia_total * CONSUMO_POR_METRO

    bateria = BATERIA_INICIAL
    bateria -= consumo

    # Informe final

    print()
    print("=" * 35)
    print("        INFORME DE MISIÓN")
    print("=" * 35)

    print("Robot:", nombre)
    print("Velocidad:", velocidad, "m/s")
    print("Distancia total:", distancia_total, "m")
    print("Tiempo estimado:", round(tiempo_total, 2), "s")
    print("Consumo:", round(consumo, 2), "puntos porcentuales")
    print("Batería restante:", round(bateria, 2), "%")

    print()
    print("Planificación finalizada")

  .. rubric:: Limitaciones del programa

  Nuestro programa todavía presenta algunos problemas:

  * No comprueba si el usuario introduce una velocidad igual a cero.
  * No comprueba si las distancias son negativas.
  * No detecta si el robot dispone de suficiente batería.
  * No evita que la batería pueda añcanzar valores negativos.
  * No toma decisiones sobre la viabilidad de la misión.

  Por ahora, introduce velocidades positivas y distancias no negaticas cuya suma no supere los 200 metros.

  El consumo de 0.5 puntos porcentuales por metro es un valor ficticio para la simulación, no es una característica de un robot real.

  Resolveremos varas de estas limitaciones en el siguiente tema, cuando aprendamos a utilizar los condicionales.

Ejercicios propuestos
-----------------------
Realiza cada ejercicio en un archivo ``.py`` independiente. Utiliza nombre de variables descriptivos, organiza el código mediante comentarios y muestra los resultados acompañados de sus unidades cuando corresponda.

.. tip:: Plantilla básica de un programa:

  .. code-block:: python

    # Nombre y descripción del programa

    # Constantes

    # Entrada de datos

    # Procesamiento de la información

    # Salida de resultados

.. container:: bloque-didactico bloque-actividad

  **U02-01. Ficha personal interactiva**
  
  Crea un programa que solicite al usuario su nombre, edad, localidad y afición favorita. Muestra una ficha personal con los datos introducidos.

.. container:: bloque-didactico bloque-actividad

  **U02-02. Calculadora básica**
  
  Solicita dos números decimales y muestra su suma, resta, multiplicación y división. Supón que el segundo número es distinto de cero.

.. container:: bloque-didactico bloque-actividad

  **U02-03. Área y perímetro de un rectángulo**
  
  Solicita la base y la altura de un rectángulo, expresadas en centímetros. Calcula y muestra su área y su perímetro, indicando las unidades correspondientes.

.. container:: bloque-didactico bloque-actividad

  **U02-04. Conversor de temperatura**
  
  Solicita una temperatura en grados Celsius y calcula su equivalente en grados Fahrenheit y kelvin. Utiliza las relaciones F = C × 9/5 + 32 y K = C + 273.15.

.. container:: bloque-didactico bloque-actividad

  **U02-05. Precio de una compra**
  
  Solicita el precio de un producto y la cantidad de unidades adquiridas. Calcula el importe total y muéstralo en euros con dos cifras decimales.

.. container:: bloque-didactico bloque-actividad

  **U02-06. Edad futura**
  
  Solicita la edad actual del usuario y muestra qué edad tendrá dentro de 5, 10 y 20 años.

.. container:: bloque-didactico bloque-actividad

  **U02-07. Media de tres mediciones**
  
  Solicita tres valores de temperaturas registrados por un sensor. Calcula la media de las trees mediciones y muestra un informe que incluya los valores originales y la media redondeada a dos decimales.

.. container:: bloque-didactico bloque-actividad

  **U02-08. Descuento en una tienda**
  
  Solicita el precio original de un producto y su porcentaje de descuento. Calcula el importe descontado y el importe final.

.. container:: bloque-didactico bloque-actividad

  **U02-09. Velocidad Media**
  
  Solicita la distancia recorrida por un robot en metros y el tiempo empleado en segundos. CAlcula su velocidad media en metros por segundo y kilómetros por hora. Utiliza un tiempo mayor que cero y la equivalencia 1 m/s = 3.6 km/h.

.. container:: bloque-didactico bloque-actividad

  **U02-10. Autonomía de una batería**
  
  Solicita la capacidad de una batería en mAh y el consumo de corriente de un dispositivo en mA. Estima la autonomía ideal en horas y minutos suponiendo un consumo constante, una corriente positiva y que toda la capacidad nominal está disponible.

.. container:: bloque-didactico bloque-actividad

  **U02-11. Distribución de componentes**
  
  Disponemos de una cantidad determinada de sensores y queremos repartirlos en kits que contengan el mismo número de sensores. Solicita la cantidad disponible y el número de sensores por kit. Calcula cuántos kits completos pueden prepararse y cuántos sensores sobran. Supón que cada kit contiene al menos un sensor.

.. container:: bloque-didactico bloque-actividad

  **U02-12. Coste de fabricación**
  
  Solicita el precio de una placa ESP32, el precio unitario de los sensores, la cantidad de sensores y el coste de los demás componente. Calcula el coste de fabricar un dispositivo y el coste de fabricar diez dispositivos idénticos.

.. container:: bloque-didactico bloque-reto

  **U02-13. Sistema de coordenadas**
  
  Un robot comienza en una posición inicial introducida por el usuario. Solicita cuatro distancias no negativas correspondientes a desplazamientos hacia el norte, este, sur y oeste. Calcula su posición final y la distancia total recorrida.

.. container:: bloque-didactico bloque-reto

  **U02-014. Depósito inteligente**
  
  Solicita la capacidad máxima de un depósito en litros, la cantidad inicial de agua, el volumen añadido y el volumen extraído. Calcula la cantidad final de agua, el porcentaje de llenado y el espacio disponible. Supón que los datos son coherentes y el depósito no se desborda.

.. container:: bloque-didactico bloque-reto

  **U02-015. Robot explorador de Marte**
  
  Diseña un programa que solicite el nombre de un robot, su posición inicial, las distancias recorridas hacia el norte y hacia el este, su velocidad constante y el consumo de batería por metro. Calcula la posición final, la distancia recorrida, la distancia en linea recta desde el punto de partida, el tiempo de movimiento y la batería restante. Utiliza el teorema de Pitágoras y recuerda que una raíz cuadrada puede expresarse como una potencia de exponente 0.5. Supón que comienza con la batería al 100%, que la velocidad es positiva y que dispone de energía suficiente.

