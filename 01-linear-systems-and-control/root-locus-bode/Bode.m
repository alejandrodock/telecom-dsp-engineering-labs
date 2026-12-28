pkg load control  % Cargar el paquete de control

% Definir la función de transferencia
num = [1];          % Numerador
den = [1, 1, 1];    % Denominador
G = tf(num, den);   % Función de transferencia

% Calcular el diagrama de Bode
[mag, phase, wout] = bode(G);

% Trazar el diagrama de magnitud
subplot(2, 1, 1);
semilogx(wout, 20*log10(mag));   % Convertir la magnitud a escala logarítmica
grid on;
xlabel('Frecuencia (rad/s)');
ylabel('Magnitud (dB)');
title('Diagrama de Bode - Magnitud');

% Trazar el diagrama de fase
subplot(2, 1, 2);
semilogx(wout, phase);
grid on;
xlabel('Frecuencia (rad/s)');
ylabel('Fase (grados)');
title('Diagrama de Bode - Fase');
