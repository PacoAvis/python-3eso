Primeros pasos con Python
==========================================

.. image:: _static/img/unidad1/img_unidad1.jpeg
    :alt: Componentes físicos de un sistema electrónico
    :class: imagen-tarjeta

.. container:: ejemplo-destacado

  .. rubric:: ¿Qué vas a aprender?

  Al finalizar este tema serás capaz de:

  - Comprender qué es Python y para qué se utiliza.
  - Utilizar el entorno de programación Thonny.
  - Crear, guardar y ejecutar programas.
  - Mostrar información en pantalla mediante print().
  - Escribir comentarios en el código.
  - Comprender el funcionamiento secuencial de un programa.
  - Identificar y corregir tus primeros errores de programación.

Qué es programar
-----------------
Programar consiste en diseñar y escribir instrucciones que un sistema informático puede ejecutar para realizar una tarea.

Los ordenadores, los teléfonos móviles, las consolas de videojuegos y muchos robots funcionan mediante programas.

Un robot explorador, por ejemplo, puede estar programado para desplazarse, recoger información, detectar obstáculos, encender luces o enviar datos.

Sin embargo, para realizar estas tareas necesita disponer de instrucciones adecuadas y de los componentes físicos necesarios.

Un lenguaje de programación proporciona reglas y estructuras para expresar instrucciones que pueden ser ejecutadas por un sistema informático.

Existen numerosos lenguajes, como Python, C, Java y JavaScript.

Durante este curso utilizaremos principalmente Python.

¿Qué es Python?
------------------

Python es un lenguaje de programación de propósito general y alto nivel, con una sisntaxis diseñada para facilitar la lectura del código.

Se utiliza en numerosos ámbitos:

.. container:: tarjetas-grid

   .. container:: tarjeta-concepto

      .. image:: _static/img/unidad1/imagen1.jpeg
         :alt: Robot educativo
         :class: imagen-tarjeta

      .. rubric:: Robótica

      Control de robots y sistemas automáticos.

   .. container:: tarjeta-concepto

      .. image:: _static/img/unidad1/imagen2.jpeg
         :alt: Placa microcontroladora ESP32
         :class: imagen-tarjeta

      .. rubric:: Microcontroladores

      Programación de dispositivos mediante
      MicroPython.

   .. container:: tarjeta-concepto

      .. image:: _static/img/unidad1/imagen3.jpeg
         :alt: Representación de una red neuronal
         :class: imagen-tarjeta

      .. rubric:: Inteligencia artificial

      Desarrollo de sistemas de aprendizaje
      automático.

   .. container:: tarjeta-concepto

      .. image:: _static/img/unidad1/imagen4.jpeg
         :alt: Gráficos de análisis de datos
         :class: imagen-tarjeta

      .. rubric:: Ciencia y análisis de datos

      Procesamiento de información y cálculos
      científicos.

   .. container:: tarjeta-concepto

      .. image:: _static/img/unidad1/imagen5.jpeg
         :alt: Videojuego de plataformas
         :class: imagen-tarjeta

      .. rubric:: Videojuegos

      Creación de juegos y simulaciones.

   .. container:: tarjeta-concepto

      .. image:: _static/img/unidad1/imagen6.jpeg
         :alt: Desarrollo de aplicaciones web
         :class: imagen-tarjeta

      .. rubric:: Aplicaciones web

      Desarrollo de servicios y aplicaciones.

Python y MicroPython
~~~~~~~~~~~~~~~~~~~~
.. list-table::
    :widths: 60 70
    :header-rows: 1
    :class: tabla-comparativa

    * - **Python**
      - **MicroPython**
    * - Lenguaje que utilizaremos inicialmente.
      - Implementación de Python adaptada a microcontroladores.
    * - Ejecutaremos los programas en el ordenador.
      - ejecutaremos los programas en el ESP32.
    * - Permite aprender los fundamentos de programación.
      - Permite controlar sensores y actuadores.
    * - Dispone de una amplia biblioteca estandar.
      - Tiene librerías adaptadas al hardware y a sus recursos.

El entorno de programación: Thonny
-----------------------------------
Para escribir y ejecutar nuestros programas utilizaremos **Thonny**, un entorno de desarrollo integrado (IDE) diseñado especialmente para aprender Python.
Puedes descargarlos desde la página oficial: https://thonny.org/

.. image:: _static/img/unidad1/thonny.png
    :align: center
    :scale: 30%
    :class: imagen-separada


Tu primer programa
-------------------
Vamos a estrenarnos como mandan los cánones de los lenguajes de programación: escribiendo nuestro ineludible **Hola Mundo**

.. rubric:: Paso 1: Escribir el código

Abre Thonny y escribe en el editor:

.. code-block:: python

  print("Hola Mundo!!")

.. rubric:: Paso 2: Guardar el programa

Pulsa ``Ctrl + S`` y guarda el archivo con el nombre ``holamundo.py``

Los archivos de código fuente de Python utilizan la extensión ``.py``

Es recomendable utilizar nombres descriptivos, letras minúsculas y guiones bajos en lugar de espacios.

.. rubric:: Paso 3: Ejecutar el programa

Pulsa ``F5`` o el botón verde de ejecución. En la consola aparecerá:

.. code-block:: text

  Hola Mundo!!


La función ``print()``
------------------------
La función ``print()`` permite mostrar información en la consola.

Será una de las herramientas que más utilicemos, tanto para comunicar resultados como para comprobar el funcionamiento de nuestros programas.

Mostrar textos
~~~~~~~~~~~~~~
.. code-block:: python

  print("Bienvenido al curso de Python")
  print("Preparando el robot explorador")
  print("Sistema iniciado")

Por defecto, cada llamada a ``print()`` termina con un salto de línea.

Comillas simples y dobles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Python permite utilizar comillas simples o dobles para delimitar un texto.

.. code-block:: python

  print("Hola")
  print('Hola')

Ambas formas son correctas. Lo importante es utilizar el mismo tipo de comillas al principio y al final del texto.
Cuando queremos mostrar un texto que tiene comillas, podemos combinarlas:

.. code-block:: python

  print('El robot se llama "Rover"')

Mostrar números
~~~~~~~~~~~~~~~~
Los números pueden escribirse sin comillas.

.. code-block:: python

  print(3)
  print(3.14)
  print(-10)

En Python, los números decimales se escriben utilizando un punto, nunca una coma (ya que es un separador).

Mostrar operaciones matemáticas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Python puede realizar operaciones **antes** de mostrar el resultado.

.. code-block:: python

  print(5 + 3)
  print(10 - 4)
  print(6 * 2)
  print (20 / 4)

Diferencia entre texto y operaciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Prueba a escribir el siguiente código y observa qué pasa:

.. code-block:: python

  print(5 + 3)
  print("5 + 3")

En apariencia son similares pero su funcionamiento es diferente. Todo lo que escribimos entre comillas se interpreta como una cadena de texto.

Mostrar varios elementos
~~~~~~~~~~~~~~~~~~~~~~~~~
Podemos mostrar diferentes elementos en una misma instrucción separándolos por comas.

.. code-block:: python

  print("Nivel de batería:", 100, "%")
  print("Temperatura:", 24, "grados")
  print("Coordenada X:", 10, "Coordenada Y:", 30)

Por defecto Python introduce un espacio entre los elementos al mostrar el resultado.

Saltos de línea
~~~~~~~~~~~~~~~~
Podemos utilizar ``print()`` sin argumentos para generar una línea en blanco.

.. code-block:: python

  print("CENTRO DE CONTROL")
  print()
  print("Robot preparado")
  print("Batería cargada")

También podemos utilizar el carácter especial ``\n`` dentro de una cadena de texto para introducir un salto de línea.

.. code-block:: python

  print("Robot preparado\nBatería cargada")

Parámetros adicionales de ``print()``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
La función ``print()`` permite modificar la forma en que se muestra la información mediante los parámetros ``sep`` y ``end``.

.. list-table::
    :widths: 20 70
    :header-rows: 1

    * - Parámetro
      - Función
    * - sep
      - Permite seleccionar qué carácter o texto separará los elementos
    * - end
      - Permite modificar lo que se escribr al terminar la instrucción

.. code-block:: python

  print("Python", "MicroPython", "ESP32", sep="-")
  print("Sistema", end=" ")
  print("iniciado")

Los comentarios
----------------
Los comentarios permiten explicar el propósito del un programa, organizar el código, identificar sus diferentes partes y facilitar su comprensión cuando volvemos a utilizarlo.

No es necesario comentar todas las instrucciones. Los comentarios deben aportar información útil, no repetir lo que ya resulta evidente.

.. note:: **Python no ejecuta los comentarios.**

Comentarios en una línea independiente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. code-block:: python

  # Inicio del programa
  print("Iniciando sistema")

  # Información del robot
  print("Nombre: Rover")  
  print("Batería: 100%")

Comentarios junto a una instrucción
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

  print("Avanzar") # Movimiento hacia delante
  print("Detener") # Finaliza movimiento

Comentarios multilinea
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

  '''
  Esto es un comentario multilínea
  y lo utilizo cuando necesito escribir
  un texto compuesto de varias lineas y
  evitar así poner demasiados #
  '''
  print ("Despegando!!!")

Ejemplo práctico: misión de exploración en Marte
-------------------------------------------------

.. image:: _static/img/unidad1/Rover.png
    :align: center
    :scale: 50%
    :class: imagen-separada

Imagina que formas parte de un equipo de ingeniería encargado de programar un robot explorador para una misión en Marte.

Antes de coontrolar sus motores y sus sensores reales, vamos a simular las diferentes acciones que realizará utilizanfo mensajes de texto.

.. code-block:: python

  # MISIÓN MARTE
  # Simulación de un robot explorador

  print("==============================")
  print("       MISIÓN MARTE")
  print("==============================")
  print()

  # Información inicial

  print("Robot: Rover 01")
  print("Batería:", 100, "%")
  print("Estado: operativo")
  print()

  # Preparación del robot

  print("Iniciando sistema...")
  print("Activando sensores...")
  print("Comprobando motores...")
  print()

  # Secuencia de movimientos

  print("1. Avanzar 5 metros")
  print("2. Girar a la derecha")
  print("3. Avanzar 3 metros")
  print("4. Girar a la izquierda")
  print("5. Detener robot")
  print()

  # Finalización de la misión

  print("Recogiendo muestra del terreno")
  print("Enviando información a la base")
  print("Misión finalizada")


Ejercicios propuestos
----------------------
Realiza cada ejercicio en un archivo de Python independiente. Utiliza nombres descriptivos, comentarios cuando sean necesarios y una presentación clara de los resultados.

No necesitas utilizar variables, condicionales, bucles ni funciones propias paara resolver estos ejercicios.

.. container:: bloque-didactico bloque-actividad

  **P01-01. Presentación personal**
  
  Escribe un programa que muestre tu nombre, edad, curso, localidad y tres aficiones. Cada dato debe aparecer en una línea diferente.

.. container:: bloque-didactico bloque-actividad

  **P01-02. Ficha técnica de un robot**

  Diseña un robot imaginario y crea un programa que muestre su nombre, modelo, fabricante, peso, velocidad máxima y funciones principales.

.. container:: bloque-didactico bloque-actividad

  **P01-03. Operaciones matemáticas**

  Escribe un programa que muestre el resultado de sumar 125 y 37, restar 48 a 200, multiplicar 16 por 8 y dividir 144 entre 12. Identifica cada operación mediante un mensaje.

.. container:: bloque-didactico bloque-actividad

  **P01-04. Cuenta atrás**

  Simula la cuenta atrás de un lanzamiento espacial. Muestra los números del 10 al 0, cada uno en una línea diferente, y termina con un mensaje de despegue.

.. container:: bloque-didactico bloque-actividad

  **P01-05. Semáforo de tráfico**

  Escribe un programa que muestre la secuencia completa de funcionamiento de un semáforo durante dos ciclos, indicando en cada estado el color activo y la acción que deben realizar los vehículos.

.. container:: bloque-didactico bloque-actividad

  **P01-06. Menú de control del robot**

  Diseña un menú de texto con un encabezado, cinco opciones numeradas para controlar un robot y una opción para salir. En este ejercicio solamente debes mostrar el menú, sin hacerlo interactivo.

.. container:: bloque-didactico bloque-actividad

  **P01-07. Estación meteorológica**

  Crea un informe de una estación meteorológica ficticia que incluya temperatura, humedad, presión atmosférica y velocidad del viento. Añade las unidades correspondientes y organiza la información mediante encabezados.

.. container:: bloque-didactico bloque-actividad

  **P01-08. Robot que recorre un cuadrado**

  Escribe las instrucciones necesarias para que un robot imaginario recorra un cuadrado de 4 metros de lado y termine en su posición y orientación iniciales. Muestra todas las acciones en la consola.

.. container:: bloque-didactico bloque-actividad

  **P01-09. Dibujo mediante caracteres**

  Utiliza instrucciones de Python para representar un robot mediante caracteres de texto. El dibujo debe incluir cabeza, ojos, cuerpo, brazos y piernas.

.. container:: bloque-didactico bloque-actividad

  **P01-10. Panel de diagnóstico**

  Diseña la pantalla de inicio de un sistema automático que muestre la comprobación de la batería, los motores, los sensores y las comunicaciones. Finaliza con un mensaje que indique que el sistema está preparado.

.. container:: bloque-didactico bloque-reto

  **P01-11. Exploración del terreno marciano**

  Un robot comienza orientado hacia el norte. Debe avanzar 4 metros hacia el norte, desplazarse 3 metros hacia el este, avanzar 2 metros hacia el sur y detenerse. Escribe una secuencia de instrucciones que incluya los giros necesarios, los desplazamientos y una recogida de muestras en el destino.

.. container:: bloque-didactico bloque-reto

  **P01-12. Centro de control de una vivienda inteligente**

  Diseña un programa que simule la puesta en marcha de una vivienda inteligente. Debe representar la activación de la iluminación, la comprobación de la temperatura, el cierre de las puertas y la activación de una alarma. Organiza el código en secciones mediante comentarios.

.. container:: bloque-didactico bloque-reto

  **P01-13. Misión de rescate**

  Diseña una misión en la que un robot de rescate deba salir de su base, desplazarse hasta una zona de emergencia, realizar una operación de rescate y regresar a su posición inicial. Define el recorrido y muestra ordenadamente todas las acciones necesarias.

.. container:: bloque-didactico bloque-reto

  **P01-14. Tu primer videojuego narrativo**

  Crea una pequeña historia de ciencia ficción que se muestre en la consola. Incluye un título, una descripción del escenario, diálogos entre personajes y al menos tres escenas diferenciadas. No es necesario que el usuario pueda interactuar.

