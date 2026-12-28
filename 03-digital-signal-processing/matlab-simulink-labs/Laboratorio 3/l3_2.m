% Parámetros de las sinusoides
T1 = 1;       % Período de la primera sinusoide (1 seg)
T2 = 1/6;     % Período de la segunda sinusoide (1/6 seg)
f_s = 5;      % Frecuencia de muestreo (5 Hz)
t_cont = 0:0.001:2; % Tiempo continuo para la señal original

% Sinusoides originales (señales continuas)
x1_cont = sin(2*pi*t_cont/T1); % Sinusoide con T1
x2_cont = sin(2*pi*t_cont/T2); % Sinusoide con T2

% Tiempo discreto basado en la frecuencia de muestreo
t_disc = 0:1/f_s:2;

% Sinusoides muestreadas
x1_disc = sin(2*pi*t_disc/T1);
x2_disc = sin(2*pi*t_disc/T2);

% Gráficas
figure;

% Gráfico de la primera sinusoide (T1 = 1 seg)
subplot(2,2,1);
plot(t_cont, x1_cont, 'b', 'LineWidth', 1.5);
hold on;
stem(t_disc, x1_disc, 'r', 'filled');
title('Sinusoide 1 (T = 1 seg) y su Muestreo');
xlabel('Tiempo (seg)');
ylabel('Amplitud');
legend('Original', 'Muestreada');
grid on;

% Gráfico de la segunda sinusoide (T2 = 1/6 seg)
subplot(2,2,2);
plot(t_cont, x2_cont, 'b', 'LineWidth', 1.5);
hold on;
stem(t_disc, x2_disc, 'r', 'filled');
title('Sinusoide 2 (T = 1/6 seg) y su Muestreo');
xlabel('Tiempo (seg)');
ylabel('Amplitud');
legend('Original', 'Muestreada');
grid on;

% Gráfico mostrando el aliasing
subplot(2,1,2);
stem(t_disc, x2_disc, 'r', 'filled');
hold on;
plot(t_disc, x1_disc, 'g--o');
title('Aliasing: Sinusoide Original vs. Alias');
xlabel('Tiempo (seg)');
ylabel('Amplitud');
legend('Muestreada T2 = 1/6 seg', 'Muestreada T1 = 1 seg');
grid on;

