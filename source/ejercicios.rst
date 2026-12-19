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


Soluciones a los retos del Tema 3
-----------------------------------

.. container:: bloque-didactico bloque-reto

    **U03-13. Robot autónomo: evita obstáculos**
  
    Solicita tres distancias en centímetros: frontal, izquierda y derecha. Rechaza las distancias negativas. Si la distancia frontal es de al menos 20 cm, ordena avanzar. En caso contrario, gira hacia el lateral que disponga de más espacio siempre que tenga al menos 20 cm libres. Si ambos laterales tienen la misma distancia suficiente, prioriza la derecha. Si ninguno tiene espacio suficiente, detén el robot.
  

    .. code-block:: python

        # Entrada de datos
        frontal = float(input("Distancia frontal (cm): "))
        izquierda = float(input("Distancia izquierda (cm): "))
        derecha = float(input("Distancia derecha (cm): "))

        DISTANCIA_MINIMA = 20

        # Validación de datos
        if frontal < 0 or izquierda < 0 or derecha < 0:
            print("ERROR: las distancias no pueden ser negativas")

        # Toma de decisiones
        elif frontal >= DISTANCIA_MINIMA:
            print("Avanzar")

        elif derecha >= izquierda and derecha >= DISTANCIA_MINIMA:
            print("Girar a la derecha")

        elif izquierda >= DISTANCIA_MINIMA:
            print("Girar a la izquierda")

        else:
            print("Detener robot")
    
.. container:: bloque-didactico bloque-reto

    **U03-14. Aparcamiento inteligente**
  
    Solicita el número total de plazas, el número de plazas ocupadas y si un vehículo desea entrar o salir. Valida los datos. Autoriza la entrada si quedan plazas libres y la salida si existe al menos una plaza ocupada. Actualiza la ocupación cuando la operación sea posible y muestra el número de plazas libres y el porcentaje de ocupación final.
  

    .. code-block:: python

        print("APARCAMIENTO INTELIGENTE")
        print("=" * 30)

        # Entrada de datos

        plazas_totales = int(input("Número total de plazas: "))
        plazas_ocupadas = int(input("Número de plazas ocupadas: "))

        # Validación de datos

        if plazas_totales <= 0:
            print("ERROR: el número total de plazas debe ser positivo")

        elif plazas_ocupadas < 0 or plazas_ocupadas > plazas_totales:
            print("ERROR: número de plazas ocupadas incorrecto")

        else:
            # Selección de la operación

            print("\n1. Entrada de vehículo")
            print("2. Salida de vehículo")

            opcion = input("Selecciona una opción: ")

            # Control de entrada

            if opcion == "1":
                if plazas_ocupadas < plazas_totales:
                    plazas_ocupadas += 1
                    print("Entrada autorizada")
                else:
                    print("Entrada denegada: aparcamiento completo")

            # Control de salida

            elif opcion == "2":
                if plazas_ocupadas > 0:
                    plazas_ocupadas -= 1
                    print("Salida autorizada")
                else:
                    print("Salida denegada: aparcamiento vacío")

            else:
                print("ERROR: opción no válida")

            # Cálculo del estado final

            plazas_libres = plazas_totales - plazas_ocupadas
            porcentaje = plazas_ocupadas / plazas_totales * 100

            # Informe de ocupación

            print("\nESTADO DEL APARCAMIENTO")
            print("=" * 30)
            print("Plazas totales:", plazas_totales)
            print("Plazas ocupadas:", plazas_ocupadas)
            print("Plazas libres:", plazas_libres)
            print("Ocupación:", round(porcentaje, 2), "%")

.. container:: bloque-didactico bloque-reto

    **U03-15. Invernadero inteligente avanzado**
  
    Solicita la temperatura, humedad del suelo, luminosidad ambiental y si el depósito de agua contiene agua. Utiliza escalas de 0 a 100 para humedad y luminosidad, y 0 o 1 para la disponibilidad de agua. Valida estos datos. Activa la ventilación por encima de 30 °C, la calefacción por debajo de 15 °C y la iluminación por debajo del 30 %. Activa el riego por debajo del 40 % de humedad únicamente si hay agua disponible; en caso contrario, genera un aviso. Muestra el estado de todos los actuadores.
  

    .. code-block:: python

        # INVERNADERO INTELIGENTE AVANZADO

        # 1. Entrada de datos

        temperatura = float(input("Temperatura (°C): "))
        humedad = float(input("Humedad del suelo (0-100 %): "))
        luminosidad = float(input("Luminosidad ambiental (0-100 %): "))
        agua = int(input("¿Hay agua en el depósito? (0-No / 1-Sí): "))

        # 2. Validación de datos

        if 0 <= humedad <= 100 and 0 <= luminosidad <= 100 and (agua == 0 or agua == 1):

            # Estado inicial de los actuadores

            ventilacion = "Desactivada"
            calefaccion = "Desactivada"
            iluminacion = "Desactivada"
            riego = "Desactivado"

            # 3. Control de temperatura

            if temperatura > 30:
                ventilacion = "Activada"

            elif temperatura < 15:
                calefaccion = "Activada"

            # 4. Control de iluminación

            if luminosidad < 30:
                iluminacion = "Activada"

            # 5. Control de riego

            if humedad < 40:
                if agua == 1:
                    riego = "Activado"
                else:
                    print("AVISO: depósito de agua vacío")

            # 6. Informe de funcionamiento

            print()
            print("=" * 35)
            print("     ESTADO DEL INVERNADERO")
            print("=" * 35)

            print("Temperatura:", temperatura, "°C")
            print("Humedad del suelo:", humedad, "%")
            print("Luminosidad:", luminosidad, "%")

            print()
            print("ESTADO DE LOS ACTUADORES")
            print("Ventilación:", ventilacion)
            print("Calefacción:", calefaccion)
            print("Iluminación:", iluminacion)
            print("Riego:", riego)

        else:
            print("ERROR: datos introducidos incorrectos")
    
.. container:: bloque-didactico bloque-reto

    **U03-16. Rescate en Marte**
  
    Un robot debe desplazarse hasta un vehículo averiado y regresar a la base. Solicita la distancia de ida, la velocidad, el nivel de batería, el consumo por metro y si el camino está libre. Supón que el regreso tiene la misma longitud que la ida. Valida los datos, calcula la distancia total, el tiempo y la batería restante. Autoriza el rescate únicamente si el camino está libre y la batería prevista al finalizar es de al menos el 15 %. Informa de todos los motivos que impidan realizar la misión.
  
    El programa se divide en cuatro partes: entrada de datos, validación, cálculos y toma de decisiones.

    La dificultad principal del ejercicio consiste en informar de **todos los motivos que impidan realizar la misión**, no solamente del primero.

    .. code-block:: python

        # RESCATE EN MARTE

        RESERVA_MINIMA = 15

        # 1. Entrada de datos

        distancia_ida = float(input("Distancia de ida (m): "))
        velocidad = float(input("Velocidad del robot (m/s): "))
        bateria = float(input("Nivel de batería (%): "))
        consumo_por_metro = float(input("Consumo por metro: "))
        camino_libre = input("¿El camino está libre? (s/n): ")

        # 2. Validación de datos

        datos_validos = True

        if distancia_ida <= 0:
            print("ERROR: la distancia debe ser positiva")
            datos_validos = False

        if velocidad <= 0:
            print("ERROR: la velocidad debe ser positiva")
            datos_validos = False

        if bateria < 0 or bateria > 100:
            print("ERROR: batería fuera de rango")
            datos_validos = False

        if consumo_por_metro < 0:
            print("ERROR: el consumo no puede ser negativo")
            datos_validos = False

        if camino_libre != "s" and camino_libre != "n":
            print("ERROR: debes introducir s o n")
            datos_validos = False

        # 3. Cálculos de la misión

        if datos_validos:

            distancia_total = distancia_ida * 2
            tiempo_total = distancia_total / velocidad
            consumo_total = distancia_total * consumo_por_metro
            bateria_final = bateria - consumo_total

            print()
            print("===== INFORME DE MISIÓN =====")
            print("Distancia total:", distancia_total, "m")
            print("Tiempo estimado:", round(tiempo_total, 2), "s")
            print("Consumo previsto:", round(consumo_total, 2), "pp")
            print("Batería restante:", round(bateria_final, 2), "%")

            # 4. Sistema de toma de decisiones

            print()

            if camino_libre == "s" and bateria_final >= RESERVA_MINIMA:
                print("RESCATE AUTORIZADO")
                print("Robot preparado para iniciar la misión")

            else:
                print("RESCATE NO AUTORIZADO")

                if camino_libre == "n":
                    print("- El camino no está libre")

                if bateria_final < RESERVA_MINIMA:
                    print("- Reserva de batería insuficiente")

        else:
            print("No se puede planificar la misión")