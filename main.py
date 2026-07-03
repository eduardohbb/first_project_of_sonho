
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
#target: (x_target, y_target, yaw_target)

def euler_modificado(V:float, omega:float, dt: float, target: dict) -> tuple:

   #Diminir a Linha pra n ficar grande
   dTheta = omega * dt
   Vxdt = V*dt

   #Euler Modificado
   x_k1 = target["x_k"] + math.cos(target["theta_k"] + dTheta/2)*Vxdt
   y_k1 = target["y_k"] + math.sin(target["theta_k"] + dTheta/2)*Vxdt
   theta_k1 = target["theta_k"] + dTheta

   print(f"x: {x_k1} y: {y_k1} z: {theta_k1}")

   return x_k1,y_k1,theta_k1



   
