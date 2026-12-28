% Coeficientes del numerador y denominador en la transformada Z
numerador = [1 -0.3 -0.4 0.2];
denominador = [1 -0.62 -0.928 0.6272];

% Encontrar los residuos, polos y parte directa
[residuos, polos, parte_directa] = residue(numerador, denominador);

% Rango de n para la señal (primeros 40 puntos)
n = 0:39;

% Inicializar la señal en el dominio del tiempo
x_n = zeros(size(n));

% Calcular la señal en el dominio del tiempo
for i = 1:length(residuos)
    x_n = x_n + residuos(i) * (polos(i) .^ n);
end

% Añadir la parte directa (si existe)
if ~isempty(parte_directa)
    x_n = x_n + parte_directa(1); % Considerar sólo la parte directa de orden cero
end

% Calcular la FFT de los primeros 40 puntos de la señal
X_f = fft(x_n);

% Aplicar la IFFT para recuperar la señal
x_n_recovered = ifft(X_f);

% Graficar la señal original y la señal recuperada
figure;

subplot(2,1,1);
stem(n, real(x_n), 'b', 'filled');
title('Señal Original (Primeros 40 Puntos)');
xlabel('n');
ylabel('x[n]');
grid on;

subplot(2,1,2);
stem(n, real(x_n_recovered), 'r', 'filled');
title('Señal Recuperada después de la IFFT');
xlabel('n');
ylabel('x[n] recuperado');
grid on;

% Comparación entre la señal original y la señal recuperada
figure;
plot(n, real(x_n), 'b-o', 'LineWidth', 1.5);
hold on;
plot(n, real(x_n_recovered), 'r--x', 'LineWidth', 1.5);
title('Comparación entre la Señal Original y la Señal Recuperada');
xlabel('n');
ylabel('Amplitud');
legend('Señal Original', 'Señal Recuperada');
grid on;
