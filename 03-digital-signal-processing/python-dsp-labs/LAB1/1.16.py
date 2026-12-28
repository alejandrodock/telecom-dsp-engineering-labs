#Generation of rectangular and triangular pulse signal

import numpy as np

import matplotlib.pyplot as plt

#Step 1: Generation of signals

t=np.linspace(-2,2,100)

rect_pulse=abs(t)<1 #Rectangular pulse

tri_pulse=(1-abs(t))* (abs(t) < 1) #Triangular pulse

#Step 2: Plotting of the pulse signals

plt.subplot(2,1,1), plt.plot(t,rect_pulse)

plt.xlabel('Time (t)'), plt.ylabel('Amplitude (V)'), plt.title('Rectangular pulse')

plt.subplot(2,1,2), plt.plot(t,tri_pulse)

plt.xlabel('Time (t)'), plt.ylabel('Amplitude (V)'), plt.title('Triangular pulse')

plt.tight_layout()
plt.show()