Ejercicios
=============

Soluciones a los retos del Tema 2
-----------------------------------

.. container:: bloque-didactico bloque-reto

    **U02-13. Sistema de coordenadas**
    
    Un robot comienza en una posición inicial introducida por el usuario. Solicita cuatro distancias no negativas correspondientes a desplazamientos hacia el norte, este, sur y oeste. Calcula su posición final y la distancia total recorrida.

     .. image:: _static/img/ejercicios/U02_13.png
        :align: center
        :scale: 30%
        :class: imagen-separada

    .. code-block:: python

        # Entrada de datos

        x = float(input("Coordenada inicial X: "))
        y = float(input("Coordenada inicial Y: "))

        norte = float(input("Distancia hacia el norte (m): "))
        este = float(input("Distancia hacia el este (m): "))
        sur = float(input("Distancia hacia el sur (m): "))
        oeste = float(input("Distancia hacia el oeste (m): "))

        # Actualización de la posición

        y += norte
        x += este
        y -= sur
        x -= oeste

        # Cálculo de la distancia total

        distancia_total = norte + este + sur + oeste

        # Presentación de resultados

        print()
        print("=" * 35)
        print("INFORME DE DESPLAZAMIENTO")
        print("=" * 35)

        print("Coordenada final X:", x, "m")
        print("Coordenada final Y:", y, "m")
        print("Distancia total:", distancia_total, "m")

.. container:: bloque-didactico bloque-reto

  **U02-014. Depósito inteligente**
  
  Solicita la capacidad máxima de un depósito en litros, la cantidad inicial de agua, el volumen añadido y el volumen extraído. Calcula la cantidad final de agua, el porcentaje de llenado y el espacio disponible. Supón que los datos son coherentes y el depósito no se desborda.

    .. math::

        V_{\text{final}}=V_{\text{inicial}}+V_{\text{añadido}}-V_{\text{extraído}}
        \\[15pt]
        \text{Llenado}=\frac{V_{\text{final}}}{\text{Capacidad}}\cdot100
        \\[15pt]
        V_{\text{disponible}}=\text{Capacidad}-V_{\text{final}}
    
    .. code-block:: python

        # Entrada de datos

        capacidad = float(input("Capacidad del depósito (L): "))
        agua = float(input("Cantidad inicial de agua (L): "))
        agua_anadida = float(input("Cantidad de agua añadida (L): "))
        agua_extraida = float(input("Cantidad de agua extraída (L): "))

        # Actualización del volumen de agua

        agua += agua_anadida
        agua -= agua_extraida

        # Cálculo del estado del depósito

        porcentaje = agua / capacidad * 100
        espacio_disponible = capacidad - agua

        # Presentación de resultados

        print()
        print("=" * 35)
        print("ESTADO DEL DEPÓSITO")
        print("=" * 35)

        print(f"Capacidad máxima: {capacidad:.2f} L")
        print(f"Cantidad de agua: {agua:.2f} L")
        print(f"Nivel de llenado: {porcentaje:.2f} %")
        print(f"Espacio disponible: {espacio_disponible:.2f} L")

.. container:: bloque-didactico bloque-reto

  **U02-015. Robot explorador de Marte**
  
  Diseña un programa que solicite el nombre de un robot, su posición inicial, las distancias recorridas hacia el norte y hacia el este, su velocidad constante y el consumo de batería por metro. 
  
  Calcula:
   * La posición final
   * La distancia recorrida
   * La distancia en linea recta desde el punto de partida
   * El tiempo de movimiento 
   * La batería restante. 
   
   Supón que comienza con la batería al 100%, que la velocidad es positiva y que dispone de energía suficiente.

   Utiliza el teorema de Pitágoras y recuerda que una raíz cuadrada puede expresarse como una potencia de exponente 0.5. 

    .. image:: _static/img/ejercicios/U02_15.png
        :align: center
        :scale: 30%
        :class: imagen-separada
    
    .. math::

        \begin{aligned}
        \text{Distancia total recorrida:}\quad
        &d_{\text{total}}=d_{\text{norte}}+d_{\text{este}}
        \\[15pt]
        \text{Distancia en línea recta:}\quad
        &d_{\text{recta}}=\sqrt{d_{\text{norte}}^{2}+d_{\text{este}}^{2}}
        \\[15pt]
        \text{Tiempo de desplazamiento:}\quad
        &t=\frac{d_{\text{total}}}{v}
        \\[15pt]
        \text{Batería restante:}\quad
        &B_{\text{final}}=100-d_{\text{total}}\cdot C
        \end{aligned}

    Donde :math:`C` representa el consumo de batería por metro, expresado en puntos porcentuales.

    .. code-block:: python

        # Constantes

        BATERIA_INICIAL = 100

        # Entrada de datos

        nombre = input("Nombre del robot: ")

        x_inicial = float(input("Coordenada inicial X: "))
        y_inicial = float(input("Coordenada inicial Y: "))

        norte = float(input("Distancia hacia el norte (m): "))
        este = float(input("Distancia hacia el este (m): "))

        velocidad = float(input("Velocidad del robot (m/s): "))
        consumo_por_metro = float(input("Consumo de batería por metro: "))

        # Cálculo de la posición final

        x_final = x_inicial + este
        y_final = y_inicial + norte

        # Cálculo de las distancias

        distancia_total = norte + este
        distancia_recta = (norte ** 2 + este ** 2) ** 0.5

        # Cálculo del tiempo de desplazamiento

        tiempo = distancia_total / velocidad

        # Cálculo del consumo de batería

        consumo_total = distancia_total * consumo_por_metro
        bateria_restante = BATERIA_INICIAL - consumo_total

        # Presentación de resultados

        print()
        print("=" * 40)
        print("       MISIÓN DE EXPLORACIÓN")
        print("=" * 40)

        print("Robot:", nombre)

        print(f"Posición inicial: ({x_inicial}, {y_inicial})")
        print(f"Posición final: ({x_final}, {y_final})")

        print(f"Distancia recorrida: {distancia_total:.2f} m")
        print(f"Distancia en línea recta: {distancia_recta:.2f} m")
        print(f"Tiempo de movimiento: {tiempo:.2f} s")

        print(f"Consumo de batería: {consumo_total:.2f} puntos porcentuales")
        print(f"Batería restante: {bateria_restante:.2f} %")

        print()
        print("MISIÓN FINALIZADA")