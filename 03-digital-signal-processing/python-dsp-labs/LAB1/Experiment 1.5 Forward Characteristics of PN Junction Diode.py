#Forward characteristics of PN junction diode
import numpy as np
import matplotlib.pyplot as plt
#Step 1: Defining the voltage axis
v=np.arange(0,1,0.001)
#Step 2: Parameters
vt=0.026 #Volt-equivalent of temp.
i_s=1/1000 #Reverse saturation current
n=1 #ideality factor
#Step 3: Equation of current through diode
i=i_s*(np.exp(v/(n*vt))-1)
#Step 4: Plotting the characteristics
plt.plot(v,i),plt.xlabel('Forward voltage')
plt.ylabel('Forward current')
plt.title('Forward characteristics of PN junction diode')
plt.show()