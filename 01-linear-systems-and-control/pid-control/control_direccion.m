%--------------------------------------------------------------------------
% MATLAB SCRIPT PARA REPRODUCIR LA FIGURA 7.6 DEL EJEMPLO 7.4
% Versión 3: Se eliminan las flechas de anotación y se reemplazan por
% etiquetas de texto claras para indicar la tendencia de los parámetros.
%--------------------------------------------------------------------------

clear all; 
close all; 
clc;

%% 1. Parámetros y Definición del Sistema (Planta)
% El parámetro gamma no está especificado, se asume un valor razonable.
gamma = 0.5; 

% Matrices del espacio de estados del sistema en lazo abierto
A = [0 1; 0 0];
B = [gamma; 1];
C = [1 0];
D = 0;

% Vector de tiempo para la simulación
t_sim = 0:0.1:20;

%% 2. Escenario (a): Variando omega_c con zeta_c fija
% Genera los datos para la Figura 7.6(a)

zeta_c_fixed = 0.7;
omega_c_values = [0.5, 0.7, 1];
% Estilos de línea y colores para una visualización clara
line_styles = {'--', '-', ':'}; 
colors = {'#0072BD', '#D95319', '#EDB120'}; % Azul, Naranja, Amarillo
line_widths = {1.5, 1.5, 2}; 

figure(1);
sgtitle('Figura 7.6(a): Efecto de variar \omega_c (\zeta_c = 0.7)', 'FontWeight', 'bold');

% --- Gráfica Superior (a): Posición Lateral ---
subplot(2, 1, 1);
hold on;
grid on;

% --- Gráfica Inferior (a): Ángulo de Dirección ---
subplot(2, 1, 2);
hold on;
grid on;

% Handles para las leyendas
h_plots_a = gobjects(length(omega_c_values), 1); 

% Bucle para simular y graficar cada valor de omega_c
for i = 1:length(omega_c_values)
    wc = omega_c_values(i);
    zc = zeta_c_fixed;
    
    % Calcular las ganancias del controlador
    k1 = wc^2;
    k2 = 2*zc*wc - gamma*wc^2;
    kf = k1;
    K = [k1, k2];
    
    % Construir el sistema en lazo cerrado
    A_cl = A - B*K;
    B_cl = B*kf;
    sys_cl = ss(A_cl, B_cl, C, D);
    
    % Simular la respuesta al escalón
    [y, t, x] = step(sys_cl, t_sim);
    
    % Calcular la señal de control u(t) = delta(t)
    u = kf - (x * K');
    
    % Graficar la posición lateral
    subplot(2, 1, 1);
    plot(t, y, 'LineStyle', line_styles{i}, 'Color', colors{i}, 'LineWidth', line_widths{i});
    
    % Graficar el ángulo de dirección
    subplot(2, 1, 2);
    h_plots_a(i) = plot(t, u, 'LineStyle', line_styles{i}, 'Color', colors{i}, 'LineWidth', line_widths{i});
end

% --- Formato y Anotaciones para la Figura (a) ---
% Gráfica superior
subplot(2, 1, 1);
plot(t, ones(size(t)), 'k--', 'LineWidth', 1); % Línea de referencia
axis([0 20 0 1.2]);
ylabel('Lateral position y/b');
% Etiqueta de texto para indicar la tendencia
text(2.5, 0.35, 'Aumenta \omega_c \rightarrow', 'FontSize', 11, 'FontWeight', 'bold', 'BackgroundColor', 'white');

% Gráfica inferior
subplot(2, 1, 2);
axis([0 20 -0.1 1.1]);
ylabel('Steering angle \delta [rad]');
xlabel('Normalized time v_0 t / b');
legend_labels_a = arrayfun(@(wc) sprintf('\\omega_c = %.1f rad/s', wc), omega_c_values, 'UniformOutput', false);
legend(h_plots_a, legend_labels_a, 'Location', 'northeast');
% Etiqueta de texto para indicar la tendencia
text(2.5, 0.45, 'Aumenta \omega_c \rightarrow', 'FontSize', 11, 'FontWeight', 'bold', 'BackgroundColor', 'white');


%% 3. Escenario (b): Variando zeta_c con omega_c fija
% Genera los datos para la Figura 7.6(b)

omega_c_fixed = 0.7;
zeta_c_values = [0.5, 0.7, 1];
% El orden de los grosores se ajusta para coincidir con la figura original
line_widths_b = {2, 1.5, 1.5};

figure(2);
sgtitle('Figura 7.6(b): Efecto de variar \zeta_c (\omega_c = 0.7)', 'FontWeight', 'bold');

% --- Gráfica Superior (b): Posición Lateral ---
subplot(2, 1, 1);
hold on;
grid on;

% --- Gráfica Inferior (b): Ángulo de Dirección ---
subplot(2, 1, 2);
hold on;
grid on;

h_plots_b = gobjects(length(zeta_c_values), 1); 

% Bucle para simular y graficar cada valor de zeta_c
for i = 1:length(zeta_c_values)
    wc = omega_c_fixed;
    zc = zeta_c_values(i);
    
    % Calcular las ganancias
    k1 = wc^2;
    k2 = 2*zc*wc - gamma*wc^2;
    kf = k1;
    K = [k1, k2];
    
    % Construir el sistema en lazo cerrado
    A_cl = A - B*K;
    B_cl = B*kf;
    sys_cl = ss(A_cl, B_cl, C, D);
    
    % Simular
    [y, t, x] = step(sys_cl, t_sim);
    
    % Calcular la señal de control
    u = kf - (x * K');
    
    % Graficar la posición lateral
    subplot(2, 1, 1);
    plot(t, y, 'LineStyle', line_styles{i}, 'Color', colors{i}, 'LineWidth', line_widths_b{i});
    
    % Graficar el ángulo de dirección
    subplot(2, 1, 2);
    h_plots_b(i) = plot(t, u, 'LineStyle', line_styles{i}, 'Color', colors{i}, 'LineWidth', line_widths_b{i});
end

% --- Formato y Anotaciones para la Figura (b) ---
% Gráfica superior
subplot(2, 1, 1);
plot(t, ones(size(t)), 'k--', 'LineWidth', 1);
axis([0 20 0 1.4]);
ylabel('Lateral position y/b');
% Etiqueta de texto para indicar la tendencia (el sobreimpulso disminuye)
text(3, 1.2, 'Aumenta \zeta_c \downarrow', 'FontSize', 11, 'FontWeight', 'bold', 'BackgroundColor', 'white', 'VerticalAlignment', 'middle');

% Gráfica inferior
subplot(2, 1, 2);
axis([0 20 -0.2 0.8]);
ylabel('Steering angle \delta [rad]');
xlabel('Normalized time v_0 t / b');
legend_labels_b = arrayfun(@(zc) sprintf('\\zeta_c = %.1f', zc), zeta_c_values, 'UniformOutput', false);
legend(h_plots_b, legend_labels_b, 'Location', 'northeast');
% Etiqueta de texto para indicar la tendencia (la oscilación disminuye)
text(3.5, 0.5, 'Aumenta \zeta_c \downarrow', 'FontSize', 11, 'FontWeight', 'bold', 'BackgroundColor', 'white', 'VerticalAlignment', 'middle');