
# ISSO COM BASE NO EXERCICIO 4 DA LISTA 7 DE C++
#┌────────────────────────────────────────────────────────┐
#│                      SEU PROJETO                       │
#│ Posição Atual + Posição Alvo  ───>  Calcula V e ω      │
#└───────────────────────────┬────────────────────────────┘
#                            │
#                            ▼ (Comando enviado ao robô)
#┌────────────────────────────────────────────────────────┐
#│                 EXERCÍCIO DE ODOMETRIA                 │
#│ V e ω medidos pelas rodas    ───>  Calcula Nova Posição│
#└────────────────────────────────────────────────────────┘
#

import math
import time
import second

#current: (x_real, y_real, yaw_real)
#current: (x_target, y_target, yaw_target)

def euler_modificado(velocities: tuple, dt: float, current: dict) -> tuple:

   v = velocities[0]
   omega = velocities[1]

   #Diminir a Linha pra n ficar grande
   dTheta = omega * dt
   Vxdt = v*dt

   #Definindo variaveis para a conta ficar simples
   x_k = current[0]
   y_k = current[1]
   theta_k = current[2]


   #Euler Modificado
   x_k1 = x_k + math.cos(theta_k + dTheta/2)*Vxdt
   y_k1 = y_k + math.sin(theta_k + dTheta/2)*Vxdt
   theta_k1 = theta_k + dTheta

   #transformando theta_k em um número de -pi a pi
   theta_k1 = math.atan2(math.sin(theta_k1), math.cos(theta_k1))
   return x_k1,y_k1,theta_k1

#Simulação
ponto_incial = (1.0,1.5,1.0)
ponto_final = (3.0,4.0,0.0)

velocities = second.calculate_velocity(ponto_final,ponto_incial)
ponto_atual = list(ponto_incial)

for _ in range(1000):
   ponto_atual = list(euler_modificado(velocities,0.1,tuple(ponto_atual)))
   print("Velocities") #Velocidade Anterior ao Passo
   velocities = second.calculate_velocity(ponto_final,tuple(ponto_atual))
   print("Position")
   print(f"[x]: {ponto_atual[0]}m [y]: {ponto_atual[1]}m [yaw]: {ponto_atual[2]}pi")
   print("---------")
   time.sleep(0.05)
   