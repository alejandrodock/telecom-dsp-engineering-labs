#Real exponential function
import numpy as np
import matplotlib.pyplot as plt
#Step 1: Defining the time axis
t=np.linspace(-1,1,1000)
#Step 2: Defining the parameter 'alpha'
a,b=2,-2
#Step 3: Generation of function
x1=np.exp(a*t)
x2=np.exp(b*t)
#Step 4: Plotting of the function
plt.subplot(2,1,1),plt.plot(t,x1)
plt.xlabel('Time'),plt.ylabel('Amplitude'),plt.title('Exponentially growing function')
plt.subplot(2,1,2),plt.plot(t,x2)
plt.xlabel('Time'),plt.ylabel('Amplitude'),plt.title('Exponentially decaying function')
plt.tight_layout() 
plt.show()