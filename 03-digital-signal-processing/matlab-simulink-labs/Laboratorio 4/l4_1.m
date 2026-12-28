% Coeficientes del numerador y denominador en la transformada Z
numerador = [1 -0.3 -0.4 0.2];
denominador = [1 -0.62 -0.928 0.6272];

% Encontrar los residuos, polos y parte directa
[residuos, polos, parte_directa] = residue(numerador, denominador);

% Mostrar los residuos y polos
disp('Residuos:');
disp(residuos);
disp('Polos:');
disp(polos);
disp('Parte directa:');
disp(parte_directa);

% Rango de n para la señal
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

% Graficar la señal en el dominio del tiempo
figure;
stem(n, real(x_n), 'filled');
title('Señal en el dominio del tiempo');
xlabel('n');
ylabel('x[n]');
grid on;
