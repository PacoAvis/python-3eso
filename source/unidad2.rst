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
Para creear una variable utilizamos el operador de asignación ``=``.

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

* Puede contenr letras, números y guiones bajos ``_``.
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
En ocasiones necetiamos almacenar valores que no deberías modificarse durante la ejecución del programa.

Por convención, en Python esccribimos sus nombres utilizando mayúsculas.

.. code-block:: python

    PI = 3.1416
    BATERIA_MAXIMA = 100
    VELOCIDAD_MAXIMA = 5
    SEGUNDOS_POR_MINUTO = 60

Tipos de datos 
---------------
No toda la información que utiliza un programa es del mismo tipo. Podemos almacenar números enteros, números decimales, textos o valores que representan si algo es verdadero o falso.

Durante estos apuntos trabajaremos inicialmente con cuatro tiposd e datos fundamentales.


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

Los valores booleanos se escriben sin comillas y con la primera letra en mayúscula.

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
Los operadores arirméticos permite realizaar cálculos matemáticos.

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

Operaciones con varaibles
~~~~~~~~~~~~~~~~~~~~~~~~~
No es necesario escribir directamente los números dentro de una operación. Podemos usar variables.

.. code-block:: python

    velocidad = 2
    tiempo = 15

    distancia = vlocidad * tiempo

    print("Distancia recorrida:", distancia, "metros")

.. container:: bloque-didactico bloque-ejemplo

   .. rubric:: Aplicación práctica de ``//`` y ``%``

   Vamos a ver un ejemplo donde aplicamos los operadores de división entera ``//`` y módulo ``%``.

   El ejemplo consite en un conversión de tiempo. Imagina que un sensor ha estado funcionando durante 145 segundos y queremos expresar ese tiempo en minutos y segundos.

   .. code-block:: python

    tiempo_total = 145
    minutos = tiempo_total // 60
    segundos = tiempo_total % 60

    print(minutos, "minutos y", segundos, "segundos")

Operadores de asignación 
-------------------------
