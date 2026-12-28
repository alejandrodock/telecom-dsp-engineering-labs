#Generation of sine wave of different phase angles
import numpy as np
import matplotlib.pyplot as plt
t=np.linspace(0,1,100)
#Parameters of sine wave
A=1 #Amplitude
f=5 #Frequency
phi=[0,90,180,270] #Phase
#Generation of sine wave
for i in range(len(phi)):
 x=A*np.sin(2*np.pi*f*t+phi[i]*np.pi/180)
 #Plotting the result
 plt.subplot(2,2,i+1)
 plt.plot(t,x),plt.xlabel('Time (t)'),plt.ylabel('Amplitude (V)')
 plt.title('$\Phi ={}^\circ $'.format(phi[i]))
 plt.tight_layout()
plt.show()
