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

% Gráfico de la magnitud de la FFT
figure;
subplot(2,1,1);
stem(0:length(X_f)-1, abs(X_f), 'filled');
title('Magnitud de la FFT');
xlabel('Índice de Frecuencia');
ylabel('|X(f)|');
grid on;

% Gráfico de la fase de la FFT
subplot(2,1,2);
stem(0:length(X_f)-1, angle(X_f), 'filled');
title('Fase de la FFT');
xlabel('Índice de Frecuencia');
ylabel('Fase de X(f) (radianes)');
grid on;
