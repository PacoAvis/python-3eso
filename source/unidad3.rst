Condicionales y toma de decisiones
==================================

.. image:: _static/img/unidad3/img_unidad3.png
    :alt: Componentes físicos de un sistema electrónico
    :class: imagen-tarjeta

En los temas anteriores aprendiste a escribir programas, almacenar información mediante variables, solicitar datos al usuario y realizar operaciones matemáticas.

Hasta ahora, nuestros programas ejecutaban todas las instrucciones de forma secuencial. Sin embargo, un sistema inteligente necesita ser capaz de tomar decisiones en función de la información que recibe.

Imagina un robot explorador que se encuentra en Marte:

- Si detecta un obstáculo, debe detenerse.
- Si tiene poca batería, debe regresar a la base.
- Si la temperatura es demasiado elevada, debe activar su sistema de refrigeración.
- Si no existe ningún peligro, puede continuar explorando.

Para programar estos comportamientos utilizaremos las estructuras condicionales, uno de los fundamentos de la programación y una herramienta imprescindible cuando trabajemos con el ESP32 y MicroPython.

.. container:: ejemplo-destacado

  .. rubric:: ¿Qué vas a aprender?

  Al finalizar este tema serás capaz de:
    - Comprender qué es una condición.
    - Utilizar los operadores de comparación.
    - Interpretar expresiones booleanas.
    - Utilizar las estructuras ``if``, ``else`` y ``elif``.
    - Combinar condiciones mediante los operadores lógicos ``and``, ``or`` y ``not``.
    - Crear condicionales anidados.
    - Comprender la importancia de la indentación.
    - Validar datos introducidos por el usuario.
    - Diseñar programas capaces de tomar decisiones.
    - Aplicar los condicionales a problemas de robótica y automatización.

¿Qué es una condición?
-----------------------
Una condición es una expresión que, al evaluarse, permite determinar si algo se cumple o no.

En Python, el resultado de una comparación es un valor booleano:

- ``True``: verdadero
- ``False`` : falso

Recuerda que estos valores pertenecen al tipo de dato ``bool``.

Por ejemplo, podemos comprobar si la batería de un robot es inferior al 20%.

.. code-block:: python

    bateria = 15
    print(bateria < 20)


Si modificamos la bateria:

.. code-block:: python

    bateria = 85
    print(bateria < 20)

En ambos casos estamos evaluando la misma condición, pero obtenemos resultados diferentes dependiendo del vbalor de la variable.

Operadores de comparación 
--------------------------
Los operadores de comparación, también llamados operadores relacionales, permiten comparar valores.

Tabla de operadores
~~~~~~~~~~~~~~~~~~~~~
.. list-table::
    :widths: 30 30 30 30
    :header-rows: 1
    :class: tabla-comparativa

    * - **Operador**
      - **Significado**
      - **Ejemplo**
      - **Resultado**
    * - ``==``
      - Igual que
      - ``5 == 5``
      - ``True``
    * - ``!=``
      - Distinto de
      - ``5 != 3``
      - ``True``
    * - ``>``
      - Mayor que
      - ``5 > 3``
      - ``True``
    * - ``<``
      - Menor que
      - ``5 < 3``
      - ``False``
    * - ``>=``
      - Mayor o igual que
      - ``5 >= 5``
      - ``True``
    * - ``<=``
      - Menor o igual que
      - ``5 <= 3``
      - ``False``

Podemos utililzar directamente estos operadores con números o con vairables.

.. code-block:: python

    temperatura = 28

    print(temperatura > 30)
    print(temperatura == 28)
    print(temperatura != 28)
    print(temperatura <= 25)
    

Comparación de cadenas de texto
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
También podemos comparar cadenas de texto.

.. code-block:: python

    orden = "avanzar"

    print(orden == "avanzar")
    print(orden == "detener")
    print(orden != "retroceder")

    print("Marte" == "marte") # Python diferencia mayúsculas y minúsculas

Almacenar el resultado de una comparación 
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
El resultado de una comparación también puede almacenarse en una variable.

.. code-block:: python

    distancia = 12

    obstaculo_detectado = distancia < 20
    
    print(obstaculo_detectado)
    print(type(obstaculo_detectado))

Comparaciones encadenadas
~~~~~~~~~~~~~~~~~~~~~~~~~~
Python permite comprobar si un valor pertenece a un intervalo mediante una única expresión.

.. code-block:: python

    temperatura = 23

    print(18 <= temperatura <= 28)

El condicional simple ``if``
-------------------------------
Esta estructura permite ejecutar una o varias instrucciones **únicamente**  cuando se cumple una condición.

Sintaxis
~~~~~~~~~
.. container:: bloque-didactico bloque-ejemplo

    .. code-block:: python

        if condicion:
            instrucciones

Diagrama de flujo
~~~~~~~~~~~~~~~~~
.. image:: _static/img/unidad3/diagrama_de_flujo.png
    :align: center
    :scale: 30%
    :class: imagen-separada

