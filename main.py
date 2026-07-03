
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

#current: (x_real, y_real, yaw_real)
#target: (x_target, y_target, yaw_target)

def normalize_angle(angle):
   while angle > math.pi:
      angle -= 2.0 * math.pi
   while angle < -math.pi:
      angle += 2.0 * math.pi
   return angle

def trajetoria_bezier(current, target, num_steps = 60):
   x_c, y_c, yaw_c = current
   x_t, y_t, yaw_t = target
    
   p0 = (x_c, y_c)
   p3 = (x_t, y_t)
    
   d = math.sqrt((x_t - x_c)**2 + (y_t - y_c)**2)
    
   p1 = (p0[0] + (d * math.cos(yaw_c)) / 3.0, p0[1] + (d * math.sin(yaw_c)) / 3.0)
    
   p2 = (p3[0] - (d * math.cos(yaw_t)) / 3.0, p3[1] - (d * math.sin(yaw_t)) / 3.0)
          
   trajectory = []
   for i in range(num_steps):
      t = i / (num_steps - 1)
        
      x = (1-t)**3 * p0[0] + 3*(1-t)**2 * t * p1[0] + 3*(1-t) * t**2 * p2[0] + t**3 * p3[0]
      y = (1-t)**3 * p0[1] + 3*(1-t)**2 * t * p1[1] + 3*(1-t) * t**2 * p2[1] + t**3 * p3[1]
        
      vx = 3*(1-t)**2 * (p1[0] - p0[0]) + 6*(1-t)*t * (p2[0] - p1[0]) + 3*t**2 * (p3[0] - p2[0])
      vy = 3*(1-t)**2 * (p1[1] - p0[1]) + 6*(1-t)*t * (p2[1] - p1[1]) + 3*t**2 * (p3[1] - p2[1])
        
      if i == 0:
         yaw = yaw_c
      elif i == num_steps - 1:
         yaw = yaw_t
      else:
         yaw = math.atan2(vy, vx)
            
      trajectory.append((x, y, yaw))
        
   return trajectory

def euler_modificado(V:float, omega:float, dt: float, target: dict) -> tuple:

   #Diminir a Linha pra n ficar grande
   dTheta = omega * dt
   Vxdt = V*dt

   #Euler Modificado
   x_k1 = target["x_k"] + math.cos(target["theta_k"] + dTheta/2)*Vxdt
   y_k1 = target["y_k"] + math.sin(target["theta_k"] + dTheta/2)*Vxdt
   theta_k1 = target["theta_k"] + dTheta

   return x_k1,y_k1,theta_k1
   
def euler_inverso(current: tuple, target_local: tuple, dt: float) -> tuple:
   x_c, y_c, yaw_c = current
   x_alvo, y_alvo, yaw_alvo = target_local
    
   dx = x_alvo - x_c
   dy = y_alvo - y_c
   distancia = math.sqrt(dx**2 + dy**2)

   V = distancia / dt
    
   erro_yaw = normalize_angle(yaw_alvo - yaw_c)
   omega = erro_yaw / dt
    
   return V, omega

ultimo_target = None
indice_alvo = 0
c_bezier = []
def calculate_velocity(target: tuple, current: tuple) -> list:
   x_t, y_t, yaw_t = target
   x_c, y_c, yaw_c = current
   global ultimo_target
   global indice_alvo
   global c_bezier
    
   if target != ultimo_target or ultimo_target == None:
      c_bezier = trajetoria_bezier(current, target)
      indice_alvo = 1 
      ultimo_target = target
   
   x_alvo, y_alvo, yaw_alvo = c_bezier[indice_alvo]
   dx = x_alvo - x_c
   dy = y_alvo - y_c
   distancia = math.sqrt(dx**2 + dy**2)
    
   if distancia < 0.1 and indice_alvo < len(c_bezier) - 1:
      indice_alvo += 1
      x_alvo, y_alvo, yaw_alvo = c_bezier[indice_alvo]
      dx = x_alvo - x_c
      dy = y_alvo - y_c
      distancia = math.sqrt(dx**2 + dy**2)
        
   target_trajetoria = (x_alvo, y_alvo, yaw_alvo)
   dt_virtual = 0.5
   v_max = 2.5
   v, omega = euler_inverso(current, target_trajetoria, dt_virtual)
   v = min(v_max, v)

   if indice_alvo == len(c_bezier) - 1 and distancia < 0.015:
      v = 0.0 
      erro_final = normalize_angle(yaw_t - yaw_c)
      if abs(erro_final) > 0.015:
         omega = erro_final / dt_virtual
      else:
         omega = 0.0 
   return [v, omega]

valores = (0.0, 0.0, 0.0)
alvo = (3.0, 4.0, math.pi/6)
coordenates = ("x_k", "y_k", "theta_k")
target = dict(zip(coordenates, valores))
dt_simulacao = 0.05
for i in range(1000):
   current_pose = (target["x_k"], target["y_k"], target["theta_k"])
   v, omega = calculate_velocity(target=alvo, current=current_pose)
   x_k1, y_k1, theta_k1 = euler_modificado(V=v, omega=omega, dt=dt_simulacao, target=target)
   target = {"x_k": x_k1, "y_k": y_k1, "theta_k": theta_k1}
   print(target.items())
   if v == 0.0 and omega == 0.0:
        print(f"Destino alcançado na iteração {i}!")
        break