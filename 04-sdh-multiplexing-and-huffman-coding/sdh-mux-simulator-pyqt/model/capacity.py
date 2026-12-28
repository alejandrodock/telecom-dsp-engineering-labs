"""
capacity.py
-----------
Define valores de capacidad y conversiones de canales en un STM-1, E1, etc.
"""

# STM-1 ~ 155.52 Mbps
# Simplificamos a 63 E1 (algunas implementaciones usan 63, otras 63+1 de seńalización)
STM1_CAPACITY_E1 = 63  

# Un E1 tiene 31 canales de 64K (simplificado, asumiendo no hay canal de señalización)
E1_CHANNELS = 31

# Un E3 (~34 Mbps) se compone de 16 E1 aprox
E3_CAPACITY_E1 = 16

# Cantidad de canales de 64K en un E1 (31)
CHANNEL_64K_IN_E1 = 31
