clear 
clc

Gp = tf([0.71], [39, 1])
Gc = pidtune(Gp, 'PID')
