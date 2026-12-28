function varargout = proyecto(varargin)

% Begin initialization code - DO NOT EDIT
gui_Singleton = 1;
gui_State = struct('gui_Name',       mfilename, ...
                   'gui_Singleton',  gui_Singleton, ...
                   'gui_OpeningFcn', @proyecto_OpeningFcn, ...
                   'gui_OutputFcn',  @proyecto_OutputFcn, ...
                   'gui_LayoutFcn',  [] , ...
                   'gui_Callback',   []);
if nargin && ischar(varargin{1})
    gui_State.gui_Callback = str2func(varargin{1});
end

if nargout
    [varargout{1:nargout}] = gui_mainfcn(gui_State, varargin{:});
else
    gui_mainfcn(gui_State, varargin{:});
end
% End initialization code - DO NOT EDIT

% --- Executes just before proyecto is made visible.
function proyecto_OpeningFcn(hObject, eventdata, handles, varargin)

% Choose default command line output for proyecto
handles.output = hObject;

% Update handles structure
guidata(hObject, handles);

% --- Outputs from this function are returned to the command line.
function varargout = proyecto_OutputFcn(hObject, eventdata, handles) 
varargout{1} = handles.output;

% --- Executes on button press in boton_1G.
function boton_1G_Callback(hObject, eventdata, handles)

% --- Executes on button press in boton_2G.
function boton_2G_Callback(hObject, eventdata, handles)

function radio_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function radio_CreateFcn(hObject, eventdata, handles)

if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function cluster_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function cluster_CreateFcn(hObject, eventdata, handles)

if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on button press in f5.
function f5_Callback(hObject, eventdata, handles)

% --- Executes on button press in f10.
function f10_Callback(hObject, eventdata, handles)

% --- Executes on button press in f15.
function f15_Callback(hObject, eventdata, handles)

% --- Executes on button press in f25.
function f25_Callback(hObject, eventdata, handles)

function valor_n_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function valor_n_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function sectores_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function sectores_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function Q_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function Q_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes when selected object is changed in botones_tecnologia.
function botones_tecnologia_SelectionChangedFcn(hObject, eventdata, handles)
caso = get(hObject,'String');

%HABILITACION DE OPCIONES SEGUN LA TECNOLOGIA (1G - 2G)
set(handles.boton5MHz,'enable','on');
set(handles.boton10MHz,'enable','on');
set(handles.boton15MHz,'enable','on');
set(handles.boton25MHz,'enable','on');

switch caso
    case '1G'
        set(handles.ancho_sub,'String','30');
        set(handles.boton15MHz,'enable','off');
        set(handles.boton25MHz,'enable','off');
    case '2G'
        set(handles.ancho_sub,'String','200');
        set(handles.boton5MHz,'enable','off');
end

% --- Executes when selected object is changed in botones_anchobanda.
function botones_anchobanda_SelectionChangedFcn(hObject, eventdata, handles)
caso1 = get(hObject,'String');

% --- Executes on button press in boton15MHz.
function boton15MHz_Callback(hObject, eventdata, handles)

% --- Executes on button press in boton_calcular.
%CALCULOS
function boton_calcular_Callback(hObject, eventdata, handles)

%SELECCION DE TECNOLOGIA Y ANCHO DE BANDA
%SEGUN EL ANCHO DE BANDA
if (get(handles.boton5MHz, 'Value' ) ~= 0)
    ancho_banda = 5000;
end
if (get(handles.boton10MHz, 'Value' ) ~= 0)
    ancho_banda = 10000;
end
if (get(handles.boton15MHz, 'Value' ) ~= 0)
    ancho_banda = 15000;
end
if (get(handles.boton25MHz, 'Value' ) ~= 0)
    ancho_banda = 25000;
end

%SEGUN LA TECNOLOGIA
if (get(handles.boton1G, 'Value' ) ~= 0)
    ancho_subportadora = 30;
    nro_subportadoras = floor(ancho_banda/ancho_subportadora);
    canales = 1; %1 canal para FDMA
end
if (get(handles.boton2G, 'Value' ) ~= 0)
    ancho_subportadora = 200;
    nro_subportadoras = floor(ancho_banda/ancho_subportadora-1);
    canales = 8; %8 canales para FDMA + TDMA
end

%OBTENER VALORES DE ENTRADA POR TECLADO
R = str2num(get(handles.radio,'String'));       %RADIO DE COBERTURA
J = str2num(get(handles.cluster,'String'));     %VALOR DE CLUSTER
n = str2num(get(handles.valor_n,'String'));     %VALOR DE n
k = str2num(get(handles.sectores,'String'));    %NUMERO DE SECTORES
Q = str2num(get(handles.Q,'String'));           %INDICE DE REUTILIACION

%OPERACIONES
D = R*sqrt(3*J);                                %DISTANCIA DE REUTILIZACION
if (Q == 1) 
    D=0;
end
Sr = J*R*R*3*sqrt(3)/2;                         %AREA DE CLUSTER
area_total = Sr*Q;                              %ÁREA TOTAL
if(J == 1 && Q == 1)
    area_total = pi*R*R;
    Sr = pi*R*R;
end
if(k == 1)                                      %RELACION DE PROTECCION
    rp = 10*log10((1/6)*((D/R)-1)^n);
    if(Q == 1)
        rp = 0;
    end
elseif(k == 3)
    rp = 10*log10((1/3)*((D/R)-1)^n);
    if(Q == 1)
        rp = 0;
    end
end
freq_celda = floor(nro_subportadoras/J);        %FRECUENCIAS / CELDA
freq_sector = floor(freq_celda/k);              %FRECUENCIAS / SECTOR
canal_sector = freq_sector*canales;             %CANALES / SECTOR
canal_celda = canal_sector*k;                   %CANALES / CELDA
canal_cluster = canal_celda*J;                  %CANALES / CLUSTER
canal_total = canal_cluster*Q;                  %CANALES / AREA DE SERVICIO

%IDENTIFICADOR DE NUMERO ROMBICO
contador = 0;
if(J > 0)
    for i=0:100
        for j=0:100
            if(J==i*i+j*j+i*j)
                contador = 1;
            end
        end
    end
end

%TESTEANDO ERRORES
error = 0;
%ERROR SELECCION DE ANCHO DE BANDA
if(get(handles.boton1G, 'Value' ) ~= 0 && (get(handles.boton15MHz, 'Value' ) ~= 0 || get(handles.boton25MHz, 'Value' ) ~= 0))
    set(handles.error_banda,'String','Error, debe seleccionar una frecuencia para 1G');
    error = 1;
elseif(get(handles.boton2G, 'Value' ) == 0)
    set(handles.error_banda,'String',' ');
end
if(get(handles.boton2G, 'Value' ) ~= 0 && (get(handles.boton5MHz, 'Value' ) ~= 0))
    set(handles.error_banda,'String','Error, debe seleccionar una frecuencia para 2G');
    error = 1;
elseif(get(handles.boton1G, 'Value' ) == 0)
    set(handles.error_banda,'String',' ');
end
%RADIO DE COBERTURA 'R' FUERA DE RANGO
if(R > 20)
    set(handles.error_R,'String','Error, R demasiado grande');
    error = 1;
elseif(R <= 0)
    set(handles.error_R,'String','Error, valor no válido para R');
    error = 1;
elseif(R < 0.02)
    set(handles.error_R,'String','Error, R demasiado pequeño');
    error = 1;
else
    set(handles.error_R,'String',' ');
end
%ERROR EN VERIFICACION DEL VALOR DE 'J'
if(contador == 0 && J > 0)
    set(handles.error_J,'String','Error, J no es un número rómbico');
    error = 1;
elseif(contador == 0 && J <= 0)
    set(handles.error_J,'String','Error, valor no válido para J');
    error = 1;
else
    set(handles.error_J,'String',' ');
end
%ERROR 'n' FUERA DE RANGO
if(n<2.7 || n>5)
    set(handles.error_n,'String','Error, n debe estar entre 2.7 a 5');
    error = 1;
else
    set(handles.error_n,'String',' ');
end
%ERROR NUMERO DE SECTOR INCORRECTO
if(k ~= 1 && k ~= 3)
    set(handles.error_k,'String','Error, k debe ser 1 o 3');
    error = 1;
else
    set(handles.error_k,'String',' ');
end
%ERROR INDICE DE REUTILIZACION 'Q'
if(Q < 1)
    set(handles.error_Q,'String','Error, valor no válido para Q');
    error = 1;
else
    set(handles.error_Q,'String',' ');
end

if (error == 1)
    %BORRAR RESULTADOS
    set(handles.subportadoras,'String',' ');
    set(handles.distancia,'String',' ');
    set(handles.area_cluster,'String',' ');
    set(handles.area_total,'String',' ');
    set(handles.relacion,'String',' ');

    set(handles.freq_sector,'String',' ');
    set(handles.canales_sector,'String',' ');
    set(handles.canales_celda,'String',' ');
    set(handles.canales_cluster,'String',' ');
    set(handles.canales_totales,'String',' ');

    set(handles.advertencia_rp,'String',' ');

    set(handles.tabla,'Data','');
    error=0;
else
    %MOSTRANDO RESULTADOS
    set(handles.subportadoras,'String',nro_subportadoras);  %NUMERO DE SUBPORTADORAS
    set(handles.distancia,'String',D);                      %DISTANCIAS DE REUTILIZACION
    set(handles.area_cluster,'String',Sr);                  %AREA DE CLUSTER
    set(handles.area_total,'String',area_total);            %AREA TOTAL CUBIERTA
    set(handles.relacion,'String',rp);                      %RELACION DE PROTECCION
    set(handles.advertencia_rp,'String',' ');               %BORRAR ADVERTENCIA rp PREVIA
    %ADVERTENCIA PARA Q
    if (Q == 1)
        set(handles.error_Q,'String','Advertencia: no hay reutilización de f');
    end
    %ADVERTENCIA RELACION DE PROTECCION
    if (rp < 8)
        set(handles.advertencia_rp,'String','Advertencia: red no viable (rp<8dB)');
    elseif(rp > 12)
        set(handles.advertencia_rp,'String','Advertencia:  (rp>12dB)');
    end
    set(handles.freq_sector,'String',freq_sector);          %FRECUENCIAS / SECTOR
    set(handles.canales_sector,'String',canal_sector);      %CANALES / SECTOR
    set(handles.canales_celda,'String',canal_celda);        %CANALES / CELDA
    set(handles.canales_cluster,'String',canal_cluster);    %CANALES / CLUSTER
    set(handles.canales_totales,'String',canal_total);      %CANALES / AREA DE SERVICIO

    f = 1;
    %MOSTRANDO TABLA
    if(J>0)
        letra = char('A');
        valor = 1;
        for i = 1:(nro_subportadoras/(J*k)+3)
            for j = 1:(J*k)
                if(i == 1)
                    frecuencia(i,j) = {[num2str(valor) letra]};
                    valor = valor + 1;
                    if(valor > J)
                        valor = 1;
                        letra = char(letra+1);
                    end
                elseif(i == 2)
                    frecuencia(i,j) = {['k=' num2str(j)]};
                elseif(f<=nro_subportadoras)
                    frecuencia(i,j) = {num2str(f)};
                    f = f+1;
                end
            end
        end
    set(handles.tabla,'Data',frecuencia);
    end
end

% --------------------------------------------------------------------
function archivo_Callback(hObject, eventdata, handles)
%ARCHIVO TABLA COMO ARCHIVO EXCEL
function exp_excel_Callback(hObject, eventdata, handles)
[nombre,direccion] = uiputfile({'*.xlsx','Libro de Excel'},'Guardar');
tabla_a_xls = get(handles.tabla,'Data');
xlswrite([direccion, nombre],tabla_a_xls);