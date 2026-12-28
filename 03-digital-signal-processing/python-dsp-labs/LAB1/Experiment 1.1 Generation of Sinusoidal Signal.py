#Experiment 1: Generation of sinusoidal signal
import numpy as np
import matplotlib.pyplot as plt
#Step 1: Defining the independent variable
t=np.linspace(0,1,1000)
#Step 2: Defining the parameters of sine wave
A=5 #Amplitude of sine wave
f=5 #Frequency of sine wave
ph=0 #Phase of sine wave
#Step 3: Expression of sine wave
x=A*np.sin(2*np.pi*f*t+ph)
#Step 4: Plotting the sine wave
plt.plot(t,x),plt.xlabel('Time'),plt.ylabel('Amplitude')
plt.title('A={}V,F={} Hz,$\phi={}^\circ$'.format(A,f,ph))
plt.show()
