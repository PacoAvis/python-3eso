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

.. ========================================
   IF 
   ========================================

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

Si la condición es verdadera (se cumple), Python ejecuta las instrucciones del interior del conticional. Si es falsa, las omite y continúa con el resto del programa.

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : aviso de batería baja

  .. code-block:: python

    bateria = int(input("Nivel de batería (%): "))

    if bateria < 20:
        print("AVISO: batería baja")
        print("Regresa a la base")

    print("Comprobación finalizada")

  La última condición se ejecutará siempre porque se encuentra fuera del condicional.


La indentación
~~~~~~~~~~~~~~~~~
En otros lenguajes de programación se utiliizan llaves u otros símbolos para delimitar los bloques de instrucciones. En Python utilizamos la **indentación o sangría**.

.. image:: _static/img/unidad3/indentacion.png
    :align: center
    :scale: 30%
    :class: imagen-separada

.. note:: Thonny introduce automáticamente la indentación al punsar la tecla **Intro** después de escribir el encabezado de un condicional terminado en dos puntos.

.. ========================================
   IF .. ELSE
   ========================================

El condicional doble ``if - else``
-----------------------------------
En muchas ocasiones necesitamos ejecutar una acción cuando se cumple una condición y otra diferente cuando no se cumple.

Para ello utilizamos ``else``, que podemos interpretar como **si no**.

Sintaxis
~~~~~~~~~
.. container:: bloque-didactico bloque-ejemplo

    .. code-block:: python

        if condicion:
            instrucciones_si_verdadero
        else:
            instrucciones_si_falso

Diagrama de flujo
~~~~~~~~~~~~~~~~~
.. image:: _static/img/unidad3/diagrama_if_else.png
    :align: center
    :scale: 30%
    :class: imagen-separada

.. ========================================
   EJEMPLOS
   ========================================

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : detector de obstáculos

  .. code-block:: python

    distancia = float(input("Distancia al obstáculo (cm): "))

    if distancia < 20:
        print("Obstáculo detectado")
        print("Detener robot")
    else:
        print("Camino libre")
        print("Avanzar")

  La acción del robot dependerá de la distancia introducida.


.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : número par o impar

  .. code-block:: python

    numero = int(input("Introduce un número entero: "))

    if numero % 2 == 0:
        print("El número es par")
    else:
        print("El número es impar")

.. ========================================
   IF .. ELIF .. ELSE
   ========================================

El condicional doble ``if - elif -else``
---------------------------------------------
No todas las decisiones tienen únicamente dos alternativas. En ocasiones necesitamos comprobar diferentes condiciones para seleccionar una acción entre varias posibilidades.

La palabra reservada ``elif``es una abreviatura de ``else if``.

Sintaxis
~~~~~~~~~
.. container:: bloque-didactico bloque-ejemplo

    .. code-block:: python

        if condicion1:
            instrucciones1
        elif condicion2:
            instrucciones2
        elif condicion3:
            instrucciones3
        else:
            instrucciones4

    Python comprueba las condiciones en orden, de arriba hacia abajo. En cuanto encuentra una verdadera, ejecuta su bloque de instrucciones y omite las alternativas restantes.

    Si ninguna condición se cumple, ejecuta el bloque ``else``, siempre que existe.

Diagrama de flujo
~~~~~~~~~~~~~~~~~
.. image:: _static/img/unidad3/diagrama_if_elif_else.png
    :align: center
    :scale: 30%
    :class: imagen-separada

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : clasificación del nivel de batería

  .. code-block:: python

    bateria = int(input("Nivel de batería (%): "))

    if bateria >= 80:
        print("Nivel alto")
    elif bateria >= 40:
        print("Nivel medio")
    elif bateria >= 20:
        print("Nivel bajo")
    else:
        print("Nivel crítico")

.. ========================================
   OPERADORES LÓGICOS
   ========================================

Operadores lógicos
-------------------
Hasta ahora hemos trabajado principalmente con condiciones individuales. Sin embargo, un sistema automático puede necesitar comprobar varias condiciones simultáneamente antes de tomar una decisión.

Por ejemplo, un robot podría avanzar únicamente si tiene suficiente batería **y** no existen obstáculos.

Python dispone de tres operadores lógicos fundamentales.

.. list-table::
    :widths: 30 30 50 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Operador**
      - **Significado**
      - **Función**
    * - ``and``
      -  Y
      - Deben cumplirse ambas condiciones
    * - ``or``
      - O
      - Debe cumplirse al menos una condición
    * - ``not``
      - NO
      - Invierte el valor lógico de una condición

Operador ``and``
~~~~~~~~~~~~~~~~~~~
El operador ``and`` produce un resultado verdadero cuando las dos condiciones son verdaderas.

.. list-table::
    :widths: 30 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Condición A**
      - **Condición B**
      - **A** ``and`` **B**
    * - ``False``
      - ``False``
      - ``False``
    * - ``False``
      - ``True``
      - ``False``
    * - ``True``
      - ``False``
      - ``False``
    * - ``True``
      - ``True``
      - ``True``

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : automatización de movimiento

  .. code-block:: python

    bateria = 80
    distancia = 35

    if bateria >= 20 and distancia >= 20:
        print("Avanzar")
    else:
        print("Movimiento no autorizado")

Operador ``or``
~~~~~~~~~~~~~~~~~~~
El operador ``or`` permite obtener un resultado verdadero cuando se cumple al menos una de las condiciones.

.. list-table::
    :widths: 30 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Condición A**
      - **Condición B**
      - **A** ``and`` **B**
    * - ``False``
      - ``False``
      - ``False``
    * - ``False``
      - ``True``
      - ``True``
    * - ``True``
      - ``False``
      - ``True``
    * - ``True``
      - ``True``
      - ``True``

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : sistema de alarma

  .. code-block:: python

    temperatura = 35
    humo_detectado = True

    if temperatura > 50 or humo_detectado:
        print("Activar alarma")
    else:
        print("Sistema en estado normal")
    
  Aunque la temperatura no supere los 50ºC, la detección de humo hace que se cunpla la condición.

  Este es un ejemplo de lógica de programación, no el diseño de un sistema real de protección contra incendios.

Operador ``not``
~~~~~~~~~~~~~~~~~~~
El operador ``not`` invierte el valor lógico de una expresión.

.. list-table::
    :widths: 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Condición A**
      - ``not`` **A**
    * - ``False``
      - ``True``
    * - ``True``
      - ``False``

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : comprobación de obstáculos

  .. code-block:: python

    obstaculo_detectado = False

    if not obstaculo_detectado:
        print("Camino libre")
        print("Avanzar")
    else:
        print("Detener robot")
    
  Como ``obstaculo detectado`` es falso, la expresión ``not obstaculo_detectado`` es verdadera.

Combinar varios operadores lógicos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Podemos utilizar varios operadores lógicos dentro de una misma expresión.

.. code-block:: python

    bateria = 80
    distancia = 35
    temperatura = 25

    if bateria >= 20 and distancia >= 20 and temperatura <= 40:
        print("Continuar exploración")
    else:
        print("Detener exploración")

También podemos combinar operadores diferentes.

.. code-block:: python

    temperatura = 35
    humedad = 85
    sistema_activo = True

    if sistema_activo and (temperatura > 30 or humedad > 80):
        print("Activar ventilación")

Prioridad de los operadores lógicos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Al igual que ocurre con los operadores aritméticos, los operadores lógicos tienen un orden de prioridad.

.. list-table::
    :widths: 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Prioridad**
      - **Operadores****
    * - 1
      - Paréntisis
    * - 2
      - Operaciones aritméticas
    * - 3 
      - Comparaciones
    * - 4
      - ``not``
    * - 5
      - ``and``
    * - 6
      - ``or``

.. tip:: Ejemplo

    .. code-block:: python

        resultado = True or False and False
        print (resultado)
    
    Python evalúa primero ``False and False`` y después realiza la operación ``or``.

.. ========================================
   CONDICIONES ANIDADAS
   ========================================

Condiciones anidadas
--------------------
Un condicional anidado es una estructura condicional situada dentro de otra.

Se utiliza cuando una decisión depende del resultado de una decisión anterior.

Sintaxis
~~~~~~~~~
.. container:: bloque-didactico bloque-ejemplo

    .. code-block:: python

        if condicion1:
            if condicion2:
                instrucciones1
            else:
                instrucciones2
        else:
            instrucciones3
    
    Observa que cada nuevo nivel de anidamiento añade una nueva indentación.

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Ejemplo : control de acceso

  Un sistema de seguridad debe comprobar primero si la contraseña es correcta y, posteriormente, si el usuario tiene autorización.

  .. code-block:: python

    contrasena = input("Contraseña: ")
    autorizado = input("¿Usuario autorizado? (s/n): ")

    if contrasena == "robot123":
        if autorizado == "s":
            print("Acceso permitido")
        else:
            print("Usuario sin autorización")
    else:
        print("Contraseña incorrecta")


.. ========================================
   VALIDACIÓN DE DATOS
   ========================================

Validación de datos
---------------------
Un programa no debería confiar siempre en que el usuario introducirá valores correctos.

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Validar un intervalo

  Por ejemplo, si solicitamos un nivel de batería expresado en porcentaje, deberíamos comprobar que se encuentra entre 0 y 100.

  .. code-block:: python

    bateria = int(input("Nivel de batería (%): "))

    if 0 <= bateria <= 100:
        print("Nivel registrado:", baterIluminación automáticaia, "%")
    else:
        print("ERROR: valor fuera de rango")

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Detectar valores incorrectos

  También podemos utilizar el operador ``or`` para detectar cuándo un dato se encuentra fuera de los límites permitidos.

  .. code-block:: python

    bateria = int(input("Nivel de batería (%): "))

    if bateria < 0 or bateria > 100:
        print("ERROR: nivel incorrecto")
    else:
        print("Nivel correcto")

.. container:: bloque-didactico bloque-ejemplo

  .. rubric:: Evaluar una división entre cero

  En el tema anterior aprendimos a calcular la velocidad media de un robot. 

  Podemos mejorar aquel programa comprobando que el tiempo introducido es mayor que cero.

  .. code-block:: python

    distancia = float(input("Distancia recorrida (m): "))
    tiempo = float(input("Tiempo empleado (s): "))

    if tiempo > 0 and distancia >= 0:
        velocidad = distancia / tiempo

        print("Velocidad:", round(velocidad, 2), "m/s")
    else:
        print("ERROR: los datos introducidos no son válidos")


.. ========================================
   EJEMPLOS PRÁCTICOS
   ========================================

Ejemplos prácticos
-------------------
Los siguientes ejemplos integran variables, operadores, entrada de datos y estructuras condicionales.

Puedes ejecutarlos en Thonny y modificar los valores introducidos paara comprobar cómo responde el programa ante diferentes situaciones.

.. ========================================
    ILUMINACIÓN AUTOMÁTICA
   ========================================

Iluminación automática
~~~~~~~~~~~~~~~~~~~~~~~

.. container:: bloque-didactico bloque-ejemplo


  Un sistema de iluminación debe encender o apagar las luces en función de la luminosidad ambiental.

  Estableceremos una escala simulada de luminosidad comprendida entre 0 y 100.

  .. list-table::
    :widths: 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Luminosidad**
      - **Acción**
    * - Inferior a 30
      - Encender iluminación
    * - Desde 30 hasta menos de 60
      - Encender iluminación de apoyo
    * - Desde 60 hasta 100
      - Apagar iluminación 

  .. code-block:: python
    
    # SISTEMA DE ILUMINACIÓN AUTOMÁTICA

    luminosidad = int(input("Nivel de luminosidad (0-100): "))

    if luminosidad < 0 or luminosidad > 100:
        print("ERROR: valor incorrecto")

    elif luminosidad < 30:
        print("Encender iluminación")

    elif luminosidad < 60:
        print("Encender iluminación de apoyo")

    else:
        print("Apagar iluminación")


  .. raw:: html

    <iframe
        src="_static/simuladores/iluminacion-automatica-horizontal.html"
        width="100%"
        height="450"
        style="display: block; border: 0; border-radius: 12px;"
        title="Simulador de iluminación automática"
        onload="
            const frame = this;
            const contenido = frame.contentDocument.querySelector('main');
            const ajustar = () => {
                frame.style.height = Math.ceil(
                    contenido.getBoundingClientRect().height + 2
                ) + 'px';
            };
            ajustar();
            new ResizeObserver(ajustar).observe(contenido);
        ">
    </iframe>

.. ========================================
   CONTROL DE INVERNADERO
   ========================================

Control ambiental de un invernadero
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. container:: bloque-didactico bloque-ejemplo

  Un invernadero automatizado necesita controlar la temperatura y la humedad del suelo. Vamos a establecer las siguientes reglas para nuestra simulación:

  .. list-table::
    :widths: 30 30 30
    :header-rows: 1
    :class: tabla-comparativa

    * - **Magnitud**
      - **Condición**
      - **Acción**
    * - Temperatura
      - Superior a 30ºC 
      - Activar ventilación
    * - Temperatura
      - Inferior a 15ºC 
      - Activar calefacción
    * - Temperatura
      - Entre 15 y 30ºC 
      - Mantener temperatura
    * - Humedad
      - Inferior al 40%
      - Activar riego
    * - Humedad
      - Igual o superior al 40%
      - Desactivar riego

  .. code-block:: python
    
    print("CONTROL DEL INVERNADERO")

    # Entrada de datos

    temperatura = float(input("Temperatura (°C): "))
    humedad = float(input("Humedad del suelo (%): "))

    # Validación de datos

    if 0 <= humedad <= 100:

        # Control de temperatura

        if temperatura > 30:
            print("Activar ventilación")

        elif temperatura < 15:
            print("Activar calefacción")

        else:
            print("Temperatura adecuada")

        # Control de humedad

        if humedad < 40:
            print("Activar riego")

        else:
            print("Desactivar riego")

    else:
        print("ERROR: humedad incorrecta")

    print("Comprobación finalizada")

  .. raw:: html

    <iframe
        src="_static/simuladores/invernadero.html"
        width="100%"
        height="500"
        style="display: block; border: 0; border-radius: 12px;"
        title="Simulador de invernadero inteligente"
        onload="
            const frame = this;
            const contenido = frame.contentDocument.querySelector('main');
            const ajustar = () => {
                frame.style.height = Math.ceil(
                    contenido.getBoundingClientRect().height + 2
                ) + 'px';
            };
            ajustar();
            new ResizeObserver(ajustar).observe(contenido);
        ">
    </iframe>

.. ========================================
   PROYECTO MISIÓN MARTE 3.0
   ========================================

Proyecto de continuidad: misión Marte 2.0
------------------------------------------
En el tema anterior desarrollamos un programa que permitía calcular la distancia total de una misión, el tiempo de desplazamiento y el consumo de batería.

Sin embargo, aquel programa era incapaz de determinar si una misión podía realizarse de forma segura.

Vamos a incorporar un sistema de toma de decisiones que permita al robot comprobar su estado y decidir si puede comenzar la exploración.

Requisitos del sistema
~~~~~~~~~~~~~~~~~~~~~~~~
El robot dispondrá de la siguiente información:

  .. list-table::
    :widths: 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Variable**
      - **Información**
    * - ``nombre``
      - Indentificador del robot
    * - ``bateria``
      - Nivel actual de la batería
    * - ``temperatura``
      - Temperatura ingerna simulada
    * - ``distancia_obstaculo``
      - Distancia al obstáculo más próximo
    * - ``distancia_mision``
      - Distancia total planificada
    * - ``velocidad``
      - Velocidad prevista

Estableceremos cinco reglas de seguridad para nuestro modelo:

  .. list-table::
    :widths: 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Condición**
      - **Accicón**
    * - Batería inferior al 20%
      - Cancelar misión
    * - Temperatura superior a 50%
      - Cancelar misión
    * - Obstáculo a menos de 20 cm
      - Detener robot
    * - Batería prevista al finalizar inferior al 10%
      - Cancelar misión
    * - Todas las comprobaciones superadas
      - Autorizar misión

Diagrama de flujo
~~~~~~~~~~~~~~~~~
.. image:: _static/img/unidad3/diagrama_mision_marte.png
    :align: center
    :scale: 50%
    :class: imagen-separada

.. container:: bloque-didactico bloque-actividad

  .. rubric:: Código completo

  .. code-block:: python

    # =====================================
    # MISIÓN MARTE 3.0
    # Sistema de planificación y seguridad
    # =====================================

    # Constantes del sistema

    BATERIA_MINIMA = 20
    RESERVA_MINIMA = 10
    TEMPERATURA_MAXIMA = 50
    DISTANCIA_MINIMA = 20
    CONSUMO_POR_METRO = 0.5

    # Entrada de datos

    print("=" * 40)
    print("      CENTRO DE CONTROL MARTE")
    print("=" * 40)

    nombre = input("Nombre del robot: ")
    bateria = float(input("Batería actual (%): "))
    temperatura = float(input("Temperatura interna (°C): "))

    distancia_obstaculo = float(
        input("Distancia al obstáculo (cm): ")
    )

    distancia_mision = float(
        input("Distancia total de la misión (m): ")
    )

    velocidad = float(input("Velocidad prevista (m/s): "))

    print()
    print("COMPROBANDO SISTEMAS...")
    print()

    # Validación de los datos

    datos_validos = (
        0 <= bateria <= 100
        and distancia_obstaculo >= 0
        and distancia_mision > 0
        and velocidad > 0
    )

    if not datos_validos:
        print("ERROR: datos incorrectos")

    else:

        # Cálculos de la misión

        consumo = distancia_mision * CONSUMO_POR_METRO
        bateria_final = bateria - consumo
        tiempo = distancia_mision / velocidad

        # Sistema de toma de decisiones

        if bateria < BATERIA_MINIMA:
            print("----- MISIÓN CANCELADA >>>>>")
            print("Motivo: batería insuficiente")

        elif temperatura > TEMPERATURA_MAXIMA:
            print("----- MISIÓN CANCELADA  >>>>>")
            print("Motivo: temperatura demasiado elevada")

        elif distancia_obstaculo < DISTANCIA_MINIMA:
            print("----- MISIÓN BLOQUEADA >>>>>")
            print("Motivo: obstáculo detectado")

        elif bateria_final < RESERVA_MINIMA:
            print("----- MISIÓN CANCELADA >>>>>")
            print("Motivo: reserva energética insuficiente")

        else:
            print("<<<<< MISIÓN AUTORIZADA >>>>>")
            print("Robot preparado para explorar")

        # Informe de planificación
        
        input("\nPulsar ENTER para ver informe de misión")
        
        print()
        print("=" * 40)
        print("         INFORME DE MISIÓN")
        print("=" * 40)

        print("Robot:", nombre)
        print("Batería inicial:", bateria, "%")
        print("Temperatura:", temperatura, "°C")
        print("Distancia al obstáculo:", distancia_obstaculo, "cm")
        print("Distancia planificada:", distancia_mision, "m")
        print("Tiempo estimado:", round(tiempo, 2), "s")
        print("Consumo previsto:", round(consumo, 2),
            "puntos porcentuales")
        print("Batería final estimada:", round(bateria_final, 2), "%")

    print()
    print("Comprobación finalizada")

  **Pruebas de funcionamiento**

  Un buen programador no se limita a comprobar que su programa funciona una vez. Debe probar diferentes situaciones, incluyendo casos extremos.

  Utiliza estos datos para comprobar el funcionamiento del programa.

  .. list-table::
    :widths: 30 30 30 30 30 
    :header-rows: 1
    :class: tabla-comparativa

    * - **Batería (%)**
      - **Tempertira (ºC)**
      - **Obstáculo (cm)**
      - **Misión (m)**
      - **Resultado esperado**
    * - 85
      - 32
      - 45
      - 60
      - Autorizada
    * - 15
      - 32
      - 45
      - 60
      - Batería baja
    * - 85
      - 60
      - 45
      - 60
      - Temperatura elevada
    * - 85
      - 32
      - 45
      - 50
      - Obstáculo
    * - 30
      - 32
      - 45
      - 50
      - Reserva insuficiente
    * - 120
      - 32
      - 45
      - 60
      - Datos incorrectos
    * - 40
      - 50
      - 20
      - 60
      - Autorizada

  Utiliza una velocidad de **0.5 m/s** en todas esta pruebas.

  La última prueba es especialmente interesante porque comprueba los valores límite de varias condiciones.


  .. raw:: html

    <iframe
        src="_static/simuladores/mision-marte-3.html"
        width="100%"
        height="900"
        style="display: block; border: 0; border-radius: 12px;"
        title="Simulador de Misión Marte 3.0"
        onload="
            const frame = this;
            const contenido = frame.contentDocument.querySelector('main');
            const ajustar = () => {
                frame.style.height = Math.ceil(
                    contenido.getBoundingClientRect().height + 2
                ) + 'px';
            };
            ajustar();
            new ResizeObserver(ajustar).observe(contenido);
        ">
    </iframe>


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

.. container:: bloque-didactico bloque-ejercicio-basico

  **U03-01. Positivo, negativo o cero**
  
  Solicita un número al usuario e indica si es positivo, negativo o igual a cero.

.. container:: bloque-didactico bloque-ejercicio-basico

  **U03-02. Mayor de dos números**
  
  Solicita dos números y muestra cuál es el mayor. Si ambos son iguales, indícalo también.

.. container:: bloque-didactico bloque-ejercicio-basico

 **U03-03. Múltiplos de 5**
  
  Solicita un número entero y determina si es múltiplo de cinco.

.. container:: bloque-didactico bloque-ejercicio-basico

 **U03-04. Clasificación de calificaciones**
  
  Solicita una calificación numérica entre 0 y 10. Clasifícala como insuficiente (menos de 5), suficiente (desde 5 hasta menos de 6), bien (desde 6 hasta menos de 7), notable (desde 7 hasta menos de 9) o sobresaliente (desde 9 hasta 10). Detecta las calificaciones fuera del intervalo.

.. container:: bloque-didactico bloque-ejercicio-basico
  
 **U03-05. Semáforo inteligente**
  
  Solicita el color de un semáforo. Si es rojo, muestra «Detenerse»; si es amarillo, «Precaución»; si es verde, «Avanzar». Informa de cualquier color no reconocido. Utiliza los nombres de los colores en minúsculas.

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-06. Mayor de tres números**
  
  Solicita tres números y muestra el valor del mayor utilizando estructuras condicionales. El programa debe funcionar correctamente cuando dos o tres valores sean iguales. No utilices la función max().

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-07. Calculadora interactiva**
  
  Solicita dos números y muestra un menú para seleccionar suma, resta, multiplicación o división. Realiza la operación seleccionada. Controla las opciones incorrectas y evita la división entre cero.

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-08. Tienda de componentes electrónicos**
  
  Solicita el importe de una compra. Aplica un descuento del 5 % si alcanza 50 euros, del 10 % si alcanza 100 euros y del 15 % si alcanza 200 euros. Los descuentos no son acumulables. Muestra el importe original, el descuento y el precio final. Rechaza los importes negativos.

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-09. Control de acceso al laboratorio**
  
  Solicita un código de acceso y pregunta si el usuario dispone de autorización. Permite el acceso únicamente si introduce el código ficticio «ESP32» y confirma su autorización mediante «s». En caso contrario, indica qué requisito no se cumple. Se trata de una simulación.

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-10. Sistema de refrigeración**
  
  Solicita la temperatura de un dispositivo. Si es inferior a 35 °C, mantén el ventilador apagado; desde 35 hasta menos de 50 °C, actívalo a velocidad baja; desde 50 hasta menos de 70 °C, a velocidad alta; a partir de 70 °C, muestra una orden de apagado de emergencia. Los umbrales son ficticios.

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-11. Alarma de seguridad**
  
  Solicita el estado de un sensor de movimiento, un sensor de apertura de puerta y el estado de activación de la alarma. Representa cada estado mediante un número 0 o 1 y comprueba su validez. Activa la alarma únicamente si está armada y al menos uno de los sensores detecta una incidencia.

.. container:: bloque-didactico bloque-ejercicio-intermedio
  
 **U03-12. Depósito de agua automático**
  
  Solicita la capacidad máxima de un depósito y la cantidad de agua que contiene. Comprueba que la capacidad es positiva y que el volumen es válido. Calcula el porcentaje de llenado. Activa la bomba si el nivel es inferior al 20 %, mantenla apagada en los demás casos y genera un aviso de depósito casi lleno si el nivel alcanza el 95 %.

.. container:: bloque-didactico bloque-reto
  
 **U03-13. Robot autónomo: evita obstáculos**
  
  Solicita tres distancias en centímetros: frontal, izquierda y derecha. Rechaza las distancias negativas. Si la distancia frontal es de al menos 20 cm, ordena avanzar. En caso contrario, gira hacia el lateral que disponga de más espacio siempre que tenga al menos 20 cm libres. Si ambos laterales tienen la misma distancia suficiente, prioriza la derecha. Si ninguno tiene espacio suficiente, detén el robot.

.. container:: bloque-didactico bloque-reto
  
 **U03-14. Aparcamiento inteligente**
  
  Solicita el número total de plazas, el número de plazas ocupadas y si un vehículo desea entrar o salir. Valida los datos. Autoriza la entrada si quedan plazas libres y la salida si existe al menos una plaza ocupada. Actualiza la ocupación cuando la operación sea posible y muestra el número de plazas libres y el porcentaje de ocupación final.

.. container:: bloque-didactico bloque-reto
  
 **U03-15. Invernadero inteligente avanzado**
  
  Solicita la temperatura, humedad del suelo, luminosidad ambiental y si el depósito de agua contiene agua. Utiliza escalas de 0 a 100 para humedad y luminosidad, y 0 o 1 para la disponibilidad de agua. Valida estos datos. Activa la ventilación por encima de 30 °C, la calefacción por debajo de 15 °C y la iluminación por debajo del 30 %. Activa el riego por debajo del 40 % de humedad únicamente si hay agua disponible; en caso contrario, genera un aviso. Muestra el estado de todos los actuadores.

.. container:: bloque-didactico bloque-reto
  
 **U03-16. Rescate en Marte**
  
  Un robot debe desplazarse hasta un vehículo averiado y regresar a la base. Solicita la distancia de ida, la velocidad, el nivel de batería, el consumo por metro y si el camino está libre. Supón que el regreso tiene la misma longitud que la ida. Valida los datos, calcula la distancia total, el tiempo y la batería restante. Autoriza el rescate únicamente si el camino está libre y la batería prevista al finalizar es de al menos el 15 %. Informa de todos los motivos que impidan realizar la misión.

