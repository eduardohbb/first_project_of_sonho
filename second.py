import math

def exibir_valores_velocidades(vel: tuple):
    print(f"[V]: {vel[0]} m/s | [ω]: {vel[1]} rad/s ")

def calculate_velocity(target: tuple, current: tuple) -> tuple:

    #Bloco para extrair os valores das tuplas.
    x_target = target[0]
    y_target = target[1]
    yaw_target = target[2]

    x_current = current[0]
    y_current = current[1]
    yaw_current = current[2]

    #Erros do mundo real
    x = x_target - x_current
    y = y_target - y_current
    yaw = math.atan2(math.sin(yaw_target - yaw_current),math.cos(yaw_target - yaw_current))

    #Distancia do Robô ao Ponto desejado
    rho = math.sqrt(x**2 + y**2)

    #Angulo do Vetor que Aponta para o Ponto Desejado (Pesquisar sobre atan2)
    theta = math.atan2(y,x) 

    #==========MÁQUINA DE ESTADOS============#

    perto = 0.05 #5 centimetros
    rotacionado = 0.02 #dois

    #menor angulo entre theta e yaw_current
    Velocity = 0
    Omega = 0
    erro_theta = math.atan2(math.sin(theta - yaw_current),math.cos(theta - yaw_current))

    # 1. Girando em direção a (x_targey,y_target)
    if rho > perto and abs(erro_theta) > rotacionado:
        
        if erro_theta >= 0:
            Omega = 0.01
            Velocity = 0
        else:
            Omega = -0.01
            Velocity = 0

    # 2. Se movendo em direção a (x_target,y_target)
    elif rho > perto and abs(erro_theta) <= rotacionado:
       
        Velocity = 0.1
        Omega = 0

    # 3. Girando até chear em yaw_target
    elif rho <= perto and abs(yaw) > rotacionado:
        
        if yaw > 0:
            Omega = 0.01
            Velocity = 0
        elif yaw < 0:
            Omega = -0.01
            Velocity = 0

    # 4. Chegou em seu destino
    elif rho <= perto and abs(yaw) <= rotacionado:
        
        Velocity = 0
        Omega = 0

    vel = [Velocity, Omega]
    exibir_valores_velocidades(vel)

    return vel