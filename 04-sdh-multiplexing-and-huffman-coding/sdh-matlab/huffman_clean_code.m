clear;

% Solicitar el número de símbolos
numSimbolos = input('Introduzca el número de símbolos (2 <= n <= 16): n = ');
if (numSimbolos < 2) || (numSimbolos > 16)
    fprintf('Error en el dato introducido!!!\n');
    pause(10);
    return;
end

% Solicitar las probabilidades de los símbolos
sumaProbabilidades = 0;
probabilidades = zeros(1, numSimbolos);
for i = 1:numSimbolos
    probabilidades(i) = input('Introduzca la probabilidad del símbolo: ');
    if (probabilidades(i) < 0) || (probabilidades(i) > 1)
        fprintf('Error en la probabilidad introducida!!!\n');
        pause(10);
        return;
    end
    sumaProbabilidades = sumaProbabilidades + probabilidades(i);
end

% Verificar que la suma de probabilidades sea 1
if abs(sumaProbabilidades - 1) > 1e-6
    fprintf('Error en los datos introducidos!!!\n');
    pause(10);
    return;
end

% Construir el árbol de Huffman
arbolHuffman = zeros(2 * numSimbolos - 1, 4); % [probabilidad, padre, hijo_izq, hijo_der]
for i = 1:numSimbolos
    arbolHuffman(i, 1) = probabilidades(i);
end
arbolHuffmanInicial = arbolHuffman;

% Generar el árbol de Huffman
for i = 1:numSimbolos - 1
    probabilidadesArbol = arbolHuffmanInicial(:, 1);
    [probOrdenadas, indices] = sort(probabilidadesArbol, 'descend');
    sumaMinimos = probOrdenadas(numSimbolos - i + 1) + probOrdenadas(numSimbolos - i);
    
    % Colocar la suma en el árbol
    arbolHuffmanInicial(numSimbolos + i, 1) = sumaMinimos;
    arbolHuffmanInicial(indices(numSimbolos - i + 1), 1) = 0; % Eliminar los valores sumados
    arbolHuffmanInicial(indices(numSimbolos - i), 1) = 0;

    % Asignar padres e hijos
    arbolHuffmanInicial(indices(numSimbolos - i + 1), 2) = numSimbolos + i;
    arbolHuffmanInicial(indices(numSimbolos - i), 2) = numSimbolos + i;
    arbolHuffmanInicial(numSimbolos + i, 3) = indices(numSimbolos - i + 1); % Hijo izquierdo
    arbolHuffmanInicial(numSimbolos + i, 4) = indices(numSimbolos - i);     % Hijo derecho

    % Refactorizar el árbol Huffman
    arbolHuffman(numSimbolos + i, 1) = sumaMinimos;
    arbolHuffman(indices(numSimbolos - i + 1), 2) = numSimbolos + i;
    arbolHuffman(indices(numSimbolos - i), 2) = numSimbolos + i;
    arbolHuffman(numSimbolos + i, 3) = indices(numSimbolos - i + 1);
    arbolHuffman(numSimbolos + i, 4) = indices(numSimbolos - i);
end

% Generar códigos Huffman
codigosHuffman = cell(1, numSimbolos);
for i = 1:numSimbolos
    codigosHuffman{i} = ''; % Inicializar como cadena vacía
end

for i = 1:numSimbolos
    nodoActual = i;
    while arbolHuffman(nodoActual, 2) ~= 0
        nodoPadre = arbolHuffman(nodoActual, 2);
        if arbolHuffman(nodoPadre, 3) == nodoActual
            codigosHuffman{i} = strcat('1', codigosHuffman{i}); % Hijo izquierdo: 1
        else
            codigosHuffman{i} = strcat('0', codigosHuffman{i}); % Hijo derecho: 0
        end
        nodoActual = nodoPadre;
    end
end

% Mostrar los códigos Huffman
fprintf('El código de Huffman es:\n');
for i = 1:numSimbolos
    fprintf('%f -- X%d = %s\n', arbolHuffman(i, 1), i, codigosHuffman{i});
end

% Calcular la longitud promedio del código
longitudPromedio = 0;
longitudesCodigos = zeros(1, numSimbolos);
for i = 1:numSimbolos
    longitudesCodigos(i) = length(codigosHuffman{i});
    longitudPromedio = longitudPromedio + longitudesCodigos(i) * arbolHuffman(i, 1);
end
fprintf('Longitud promedio de la palabra del código es: L = %f\n', longitudPromedio);

% Calcular la entropía de la fuente
entropiaFuente = 0;
for i = 1:numSimbolos
    if arbolHuffman(i, 1) > 0 % Evitar log(0)
        entropiaFuente = entropiaFuente - arbolHuffman(i, 1) * log2(arbolHuffman(i, 1));
    end
end
fprintf('Entropía de la fuente de información: H = %f\n', entropiaFuente);

% Calcular la eficiencia de codificación
eficienciaCodificacion = entropiaFuente / longitudPromedio;
fprintf('Eficiencia del código es: E = %f\n', eficienciaCodificacion);