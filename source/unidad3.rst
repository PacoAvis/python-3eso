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
