% Parámetros
t = -2:0.01:2; % Tiempo continuo
f_max = 5; % Frecuencia máxima en la señal (debido a sinc(5*pi*t))
nyquist_rate = 2 * f_max; % Tasa de Nyquist

% Frecuencias de muestreo
fs_equal_nyquist = nyquist_rate;
fs_half_nyquist = nyquist_rate / 2;
fs_double_nyquist = nyquist_rate * 2;

% Señal original
x_t = sinc(5 * t).^2;

% Muestreo a la tasa de Nyquist
n_equal_nyquist = -20:20;
t_sampled_equal_nyquist = n_equal_nyquist / fs_equal_nyquist;
x_sampled_equal_nyquist = sinc(5 * t_sampled_equal_nyquist).^2;

% Muestreo a la mitad de la tasa de Nyquist
n_half_nyquist = -10:10;
t_sampled_half_nyquist = n_half_nyquist / fs_half_nyquist;
x_sampled_half_nyquist = sinc(5 * t_sampled_half_nyquist).^2;

% Muestreo al doble de la tasa de Nyquist
n_double_nyquist = -40:40;
t_sampled_double_nyquist = n_double_nyquist / fs_double_nyquist;
x_sampled_double_nyquist = sinc(5 * t_sampled_double_nyquist).^2;

% Gráfico de señales y espectros

figure;

% a) Tasa de Nyquist
subplot(3,2,1);
stem(t_sampled_equal_nyquist, x_sampled_equal_nyquist, 'b', 'filled', 'LineWidth', 1.5);
title('Señal Muestreada (Tasa de Nyquist)');
xlabel('Tiempo (t)');
ylabel('Amplitud');
grid on;

subplot(3,2,2);
X_f_equal_nyquist = fftshift(fft(x_sampled_equal_nyquist, length(t)));
f_equal_nyquist = linspace(-fs_equal_nyquist/2, fs_equal_nyquist/2, length(t));
plot(f_equal_nyquist, abs(X_f_equal_nyquist)/max(abs(X_f_equal_nyquist))*0.2, 'r', 'LineWidth', 1.5);
title('Espectro (Tasa de Nyquist)');
xlabel('Frecuencia (Hz)');
ylabel('Magnitud');
grid on;

% b) Mitad de la tasa de Nyquist
subplot(3,2,3);
stem(t_sampled_half_nyquist, x_sampled_half_nyquist, 'b', 'filled', 'LineWidth', 1.5);
title('Señal Muestreada (Mitad de Tasa de Nyquist)');
xlabel('Tiempo (t)');
ylabel('Amplitud');
grid on;

subplot(3,2,4);
X_f_half_nyquist = fftshift(fft(x_sampled_half_nyquist, length(t)));
f_half_nyquist = linspace(-fs_half_nyquist/2, fs_half_nyquist/2, length(t));
plot(f_half_nyquist, abs(X_f_half_nyquist)/max(abs(X_f_half_nyquist))*0.2, 'r', 'LineWidth', 1.5);
title('Espectro (Mitad de Tasa de Nyquist)');
xlabel('Frecuencia (Hz)');
ylabel('Magnitud');
grid on;

% c) Doble de la tasa de Nyquist
subplot(3,2,5);
stem(t_sampled_double_nyquist, x_sampled_double_nyquist, 'b', 'filled', 'LineWidth', 1.5);
title('Señal Muestreada (Doble de Tasa de Nyquist)');
xlabel('Tiempo (t)');
ylabel('Amplitud');
grid on;

subplot(3,2,6);
X_f_double_nyquist = fftshift(fft(x_sampled_double_nyquist, length(t)));
f_double_nyquist = linspace(-fs_double_nyquist/2, fs_double_nyquist/2, length(t));
plot(f_double_nyquist, abs(X_f_double_nyquist)/max(abs(X_f_double_nyquist))*0.2, 'r', 'LineWidth', 1.5);
title('Espectro (Doble de Tasa de Nyquist)');
xlabel('Frecuencia (Hz)');
ylabel('Magnitud');
grid on;

