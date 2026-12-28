#Generation of three phase sine wave
import numpy as np
import matplotlib.pyplot as plt
t=np.linspace(0,1,100)
#Parameters of sine wave
A=1 #Amplitude
f=5 #Frequency
#Three different phases of sine wave
phi_1,phi_2,phi_3=0, 120, 240
x1=A*np.sin(2*np.pi*f*t+phi_1*np.pi/180)
x2=A*np.sin(2*np.pi*f*t+phi_2*np.pi/180)
x3=A*np.sin(2*np.pi*f*t+phi_3*np.pi/180)
#Plotting the result
plt.plot(t,x1,'b',t,x2,'r',t,x3,'g')
plt.xlabel('Time (t)'),plt.ylabel('Amplitude (V)')
plt.title('Three phase sinusoidal signal')
plt.legend(['Phase-1','Phase-2','Phase-3'],loc=1) 
plt.show()
