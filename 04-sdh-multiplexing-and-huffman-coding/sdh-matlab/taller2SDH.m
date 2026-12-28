%TALLER2 : ETN1016 (1-2025)
%INTEGRANTES: 
%MENDOZA MENDOZA IVAN ALEJANDRO 
%PAUCARA CHOQUE MARIELA
%POMA CHAVEZ JOSUE IVAN

%%%%%%%%%%%%%%%%%CONFIGURACION DE LA GUI %%%%%%%%%%%%%%%%%%%%%%%%%%%%%
function varargout = taller2SDH(varargin)

    % Begin initialization code - DO NOT EDIT
    gui_Singleton = 1;
    gui_State = struct('gui_Name',       mfilename, ...
                       'gui_Singleton',  gui_Singleton, ...
                       'gui_OpeningFcn', @taller2SDH_OpeningFcn, ...
                       'gui_OutputFcn',  @taller2SDH_OutputFcn, ...
                       'gui_LayoutFcn',  [], ...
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


function taller2SDH_OpeningFcn(hObject, ~, handles, varargin)
handles.output = hObject;
guidata(hObject, handles);

function varargout = taller2SDH_OutputFcn(hObject, eventdata, handles)
varargout{1} = handles.output;


% --- Executes on selection change in capbuscada.
function capbuscada_Callback(hObject, eventdata, handles)
function capbuscada_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%%%%%LOGICA Y CALCULOS%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%BOTON CALCULAR CAPACIDAD LIBRE
function calcular_Callback(hObject, eventdata, handles)
global ABtotNR ABtotR ABtotNRch ABtotRch 
global BCtotNR BCtotR BCtotNRch BCtotRch
global ACtotNR ACtotR ACtotNRch ACtotRch
global CapRestaurada CapNoRestaurada

%%%%%%%%%%%%%%%%VALIDACION DE CAMPOS DE RESULTADOS DE CADA%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%SECCION%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
if isempty(get(handles.ABtotal,'String'))||isempty(get(handles.BCtotal,'String'))||isempty(get(handles.ACtotal,'String'))
 errordlg('Presione calcular para cada tramo','Advertencia');   
else

%%%%CALCULO DE CAPACIDADES REMANENTES 
%%%% r=restaudaras ; nr = no restauradas
CapacidadRemABr= ABtotR*30- ABtotRch;
CapacidadRemABnr= ABtotNR*30- ABtotNRch;
CapacidadRemBCr= BCtotR*30- BCtotRch;
CapacidadRemBCnr= BCtotNR*30- BCtotNRch;
CapacidadRemACr= ACtotR*30- ACtotRch;
CapacidadRemACnr= ACtotNR*30- ACtotNRch;

%%%%CALCULO DE CAPACIDADES UTILIZADAS
CapacidadAB = ABtotNR + ABtotR + BCtotR + ACtotR
CapacidadBC = BCtotNR + ABtotR + BCtotR + ACtotR
CapacidadAC = ACtotNR + ABtotR + BCtotR + ACtotR
set(handles.E1deAB,'String',CapacidadAB);
set(handles.E1deBC,'String',CapacidadBC);
set(handles.E1deAC,'String',CapacidadAC);

%%%%VALIDACION DE LIMITES
if (CapacidadAB>63)||(CapacidadBC>63)||(CapacidadAC>63)
    errordlg('Revise los datos ingresados, ya que en cada tramo no se debe superar 63 E1','ERROR')
else

%%%DETERMINANDO LA CAPACIDAD CRITICA
RutaCritica=CapacidadAB;
if RutaCritica>CapacidadBC
   if RutaCritica>CapacidadAC
       RutaCritica
   else RutaCritica=CapacidadAC;
   end
else
    RutaCritica=CapacidadBC;
    if RutaCritica>=CapacidadAC
        RutaCritica
    else
        RutaCritica=CapacidadAC;
        RutaCritica
    end
end

%CALCULO DE LA CAPACIDAD LIBRE BUSCADA
a = get(handles.tipCapbusR,'Value');
b = get(handles.tipCapbusNR,'Value');
capbuscada= get(handles.capbuscada,'Value');
switch capbuscada
    case 1 %Capacidad Buscada AB
        if CapacidadBC > CapacidadAC
            CapCritR2 = CapacidadBC;
        else 
            CapCritR2 = CapacidadAC;
        end
        CapRestaurada = ((63 - RutaCritica)*30)+ CapacidadRemABr;
        set(handles.REDUN,'String',CapRestaurada)
        CapNoRestaurada = (((63 - CapacidadAB)+(63 - CapCritR2))*30)+ CapacidadRemABnr;
        set(handles.NOREDUN,'String',CapNoRestaurada)
    case 2 %Capacidad Buscada BC
        if CapacidadAB > CapacidadAC
            CapCritR2 = CapacidadAB;
        else 
            CapCritR2 = CapacidadAC;
        end
        CapRestaurada = ((63 - RutaCritica)*30)+ CapacidadRemBCr;
        set(handles.REDUN,'String',CapRestaurada)
        CapNoRestaurada = (((63 - CapacidadBC)+(63 - CapCritR2))*30)+ CapacidadRemBCnr;
        set(handles.NOREDUN,'String',CapNoRestaurada)

    case 3 %Capacidad Buscada AC
        if (CapacidadAB >= CapacidadBC)
            CapCritR2 = CapacidadAB;
        else 
            CapCritR2 = CapacidadBC;
        end
        CapRestaurada = ((63 - RutaCritica)*30)+ CapacidadRemACr
        set(handles.REDUN,'String',CapRestaurada)
        CapNoRestaurada = (((63 - CapacidadAC)+(63 - CapCritR2))*30)+ CapacidadRemACnr
        set(handles.NOREDUN,'String',CapNoRestaurada)
       end
end
end
% CALCULAR CAPACIDADES TRAMO A-B
function cargarAB_Callback(hObject, eventdata, handles)
global ABtotNR ABtotR ABtotNRch ABtotRch
a = get(handles.tipAB,'Value');
b = get(handles.ronoAB,'Value');
c = get(handles.tipAB1,'Value');
d = get(handles.ronoAB1,'Value');
AB = str2double(get(handles.AB,'String'));
AB1 = str2double(get(handles.AB1,'String'));
if isempty(get(handles.AB,'String')) || isempty(get(handles.AB1,'String')) || (mod(str2double(get(handles.AB,'String')),1)~= 0) || (mod(str2double(get(handles.AB1,'String')),1)~= 0) || (str2double(get(handles.AB,'String'))<0) || (str2double(get(handles.AB1,'String'))<0)
    msgbox('Rellene los espacios faltantes, si no los requiere, llenelos con 0','Advertencia');   
else
    switch a
        case 1
            ABe1 = ceil(AB/32);
            ABch = AB;
        case 2
            ABe1 = AB;
            ABch = AB*32;
        case 3
            ABe1 = 16 * AB;
            ABch = 512 * AB;
    end
    if ABch < 25 && ABch > 0
        msgbox('Tienes pocos canales','Advertencia');
    elseif ABch > 30
        msgbox('Tienes suficientes canales','Información');
    end
    switch c
        case 1
            AB1e1 = ceil(AB1/30);
            AB1ch = AB1;
        case 2
            AB1e1 = AB1;
            AB1ch = AB1*30;
        case 3
            AB1e1 = 16*AB1;
            AB1ch = AB1*512;
    end
    if AB1ch < 25 && AB1ch > 0
        msgbox('Tienes pocos canales','Advertencia');
    elseif AB1ch > 30
        msgbox('Tienes suficientes canales','Información');
    end
    if (ABe1>63) || (AB1e1>63)
        errordlg('Se excede la capacidad máxima, no debe ser mayor a 63 E1','ERROR');
    else
        switch b
            case 1
                ABnr = ABe1;
                ABnrch = ABch;
            case 2
                ABr = ABe1;
                ABrch = ABch;
        end
        switch d
            case 1
                AB1nr = AB1e1;
                AB1nrch = AB1ch;
            case 2
                AB1r = AB1e1;
                AB1rch = AB1ch;
        end
        if (b==1) && (d==1)
            ABtotNR = ABnr + AB1nr;
            ABtotR = 0;
        elseif (b==1) && (d==2)
            ABtotNR = ABnr;
            ABtotR = AB1r;
        elseif (b==2) && (d==1)
            ABtotNR = AB1nr;
            ABtotR = ABr;
        else
            ABtotNR = 0;
            ABtotR = ABr + AB1r;
        end
        set(handles.ABtotal,'String',ABtotNR)
        if (b==1) && (d==1)
            ABtotNRch = ABnrch + AB1nrch;
            ABtotRch = 0;
        elseif (b==1) && (d==2)
            ABtotNRch = ABnrch;
            ABtotRch = AB1rch;
        elseif (b==2) && (d==1)
            ABtotNRch = AB1nrch;
            ABtotRch = ABrch;
        else
            ABtotNRch = 0;
            ABtotRch = ABrch + AB1rch;
        end
        CapRemAB = (ABtotNR*30) - ABtotNRch;
        set(handles.CapRemanAB,'String',CapRemAB);
    end
end 
% --- Executes during object creation, after setting all properties.
function NOREDUN_CreateFcn(~, eventdata, handles)

% BOTON PARA ESCOGER TIPO PARA LA CAPACIDAD NO RESTAURADA
function tipCapbusNR_Callback(hObject, eventdata, handles)
global CapNoRestaurada
a=get(handles.tipCapbusNR,'Value');
switch a
    case 1
    set(handles.NOREDUN,'String',CapNoRestaurada)
    case 2
    set(handles.NOREDUN,'String',ceil(CapNoRestaurada*(1/30)))
end

function tipCapbusNR_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function REDUN_CreateFcn(hObject, eventdata, handles)

% BOTON PARA ESCOGER TIPO PARA LA CAPACIDAD RESTAURADA
function tipCapbusR_Callback(hObject, eventdata, handles)
global CapRestaurada
a=get(handles.tipCapbusR,'Value');
switch a
    case 1
    set(handles.REDUN,'String',CapRestaurada)
    case 2
    set(handles.REDUN,'String',ceil(CapRestaurada*(1/30)))
end
function tipCapbusR_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% TEXTO PARA INGRESAR AC:
function AC_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function AC_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipAC.
function tipAC_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function tipAC_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoAC.
function ronoAC_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function ronoAC_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% CALCULAR CAPACIDADES TRAMO A-C
% --- Executes on button press in cargarAC.
function cargarAC_Callback(hObject, eventdata, handles)
global ACtotNR ACtotR ACtotNRch ACtotRch
a = get(handles.tipAC,'Value');
b = get(handles.ronoAC,'Value');
c = get(handles.tipAC1,'Value');
d = get(handles.ronoAC1,'Value');
AC = str2double(get(handles.AC,'String'));
AC1 = str2double(get(handles.AC1,'String'));
if isempty(get(handles.AC,'String')) || isempty(get(handles.AC1,'String')) || (mod(str2double(get(handles.AC,'String')),1)~= 0) || (mod(str2double(get(handles.AC1,'String')),1)~= 0) || (str2double(get(handles.AC,'String'))<0) || (str2double(get(handles.AC1,'String'))<0)
    msgbox('Rellene los espacios faltantes, si no los requiere, llenelos con 0','Advertencia');   
else
    switch a
        case 1
            ACe1 = ceil(AC/30);
            ACch = AC;
        case 2
            ACe1 = AC;
            ACch = AC*30;
        case 3
            ACe1 = 16*AC;
            ACch = 512*AC;
    end
    if ACch < 25 && ACch > 0
        msgbox('Tienes pocos canales','Advertencia');
    elseif ACch > 30
        msgbox('Tienes suficientes canales','Información');
    end
    switch c
        case 1
            AC1e1 = ceil(AC1/30);
            AC1ch = AC1;
        case 2
            AC1e1 = AC1;
            AC1ch = AC1*30;
        case 3
            AC1e1 = 16*AC1;
            AC1ch = AC1*512;
    end
    if AC1ch < 25 && AC1ch > 0
        msgbox('Tienes pocos canales','Advertencia');
    elseif AC1ch > 30
        msgbox('Tienes suficientes canales','Información');
    end
    if (ACe1>63) || (AC1e1>63)
        errordlg('Se excede la capacidad máxima, no debe ser mayor a 63 E1','ERROR');
    else
        switch b
            case 1
                ACnr = ACe1;
                ACnrch = ACch;
            case 2
                ACr = ACe1;
                ACrch = ACch;
        end
        switch d
            case 1
                AC1nr = AC1e1;
                AC1nrch = AC1ch;
            case 2
                AC1r = AC1e1;
                AC1rch = AC1ch;
        end
        if (b==1) && (d==1)
            ACtotNR = ACnr + AC1nr;
            ACtotR = 0;
        elseif (b==1) && (d==2)
            ACtotNR = ACnr;
            ACtotR = AC1r;
        elseif (b==2) && (d==1)
            ACtotNR = AC1nr;
            ACtotR = ACr;
        else
            ACtotNR = 0;
            ACtotR = ACr + AC1r;
        end
        set(handles.ACtotal,'String',ACtotNR);
        if (b==1) && (d==1)
            ACtotNRch = ACnrch + AC1nrch;
            ACtotRch = 0;
        elseif (b==1) && (d==2)
            ACtotNRch = ACnrch;
            ACtotRch = AC1rch;
        elseif (b==2) && (d==1)
            ACtotNRch = AC1nrch;
            ACtotRch = ACrch;
        else
            ACtotNRch = 0;
            ACtotRch = ACrch + AC1rch;
        end
        CapRemAC = (ACtotNR*30) - ACtotNRch;
        set(handles.CapRemanAC,'String',CapRemAC);
    end
end

% --- Executes during object creation, after setting all properties.
function ACtotal_CreateFcn(hObject, eventdata, handles)

% --- Executes on selection change in ronoACtotal.
function ronoACtotal_Callback(hObject, eventdata, handles)
global ACtotNR ACtotR
tipACtot=get(handles.tipACtotal,'Value');
RNRACtotal=get(handles.ronoACtotal,'Value');
switch tipACtot
    case 2
        if RNRACtotal==1
            set(handles.ACtotal,'String',(ACtotNR)*30);
        else 
            set(handles.ACtotal,'String',(ACtotR)*30);
        end
    case 1
        if RNRACtotal==1
            set(handles.ACtotal,'String',ACtotNR);
        else 
            set(handles.ACtotal,'String',ACtotR);
        end
end
% --- Executes during object creation, after setting all properties.
function ronoACtotal_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipACtotal.
function tipACtotal_Callback(hObject, eventdata, handles)
global ACtotNR ACtotR
tipACtot=get(handles.tipACtotal,'Value');
RNRACtotal=get(handles.ronoACtotal,'Value');
switch tipACtot
    case 2
        if RNRACtotal==1
            set(handles.ACtotal,'String',(ACtotNR)*30);
        else 
            set(handles.ACtotal,'String',(ACtotR)*30);
        end
    case 1
        if RNRACtotal==1
            set(handles.ACtotal,'String',ACtotNR);
        else 
            set(handles.ACtotal,'String',ACtotR);
        end
end
% --- Executes during object creation, after setting all properties.
function tipACtotal_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

%CALCULAR TRAMO B-C
function BC_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function BC_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end


% --- Executes on selection change in tipBC.
function tipBC_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function tipBC_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end


% --- Executes on selection change in ronoBC.
function ronoBC_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function ronoBC_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on button press in cargarBC.
function cargarBC_Callback(hObject, eventdata, handles)
global BCtotNR BCtotR BCtotNRch BCtotRch
a = get(handles.ronoBC,'Value');
b = get(handles.ronoBC,'Value');
c = get(handles.tipBC1,'Value');
d = get(handles.ronoBC1,'Value');
BC = str2double(get(handles.BC,'String'));
BC1 = str2double(get(handles.BC1,'String'));
if isempty(get(handles.BC,'String')) || isempty(get(handles.BC1,'String')) || (mod(str2double(get(handles.BC,'String')),1)~= 0) || (mod(str2double(get(handles.BC1,'String')),1)~= 0) || (str2double(get(handles.BC,'String'))<0) || (str2double(get(handles.BC1,'String'))<0)
    msgbox('Rellene los espacios faltantes, si no los requiere, llenelos con 0','Advertencia');   
else
    switch a
        case 1
            BCe1 = ceil(BC/30);
            BCch = BC;
        case 2
            BCe1 = BC;
            BCch = BC*30;
        case 3
            BCe1 = 16*BC;
            BCch = BC*512;
    end
    if BCch < 25 && BCch > 0
        msgbox('Tienes pocos canales','Advertencia');
    elseif BCch > 30
        msgbox('Tienes suficientes canales','Información');
    end
    switch c
        case 1
            BC1e1 = ceil(BC1/30);
            BC1ch = BC1;
        case 2
            BC1e1 = BC1;
            BC1ch = BC1*30;
        case 3
            BC1e1 = 16*BC1;
            BC1ch = BC1*512;
    end
    if BC1ch < 25 && BC1ch > 0
        msgbox('Tienes pocos canales','Advertencia');
    elseif BC1ch > 30
        msgbox('Tienes suficientes canales','Información');
    end
    if (BCe1>63) || (BC1e1>63)
        errordlg('Se excede la capacidad máxima, no debe ser mayor a 63 E1','ERROR');
    else
        switch b
            case 1
                BCnr = BCe1;
                BCnrch = BCch;
            case 2
                BCr = BCe1;
                BCrch = BCch;
        end
        switch d
            case 1
                BC1nr = BC1e1;
                BC1nrch = BC1ch;
            case 2
                BC1r = BC1e1;
                BC1rch = BC1ch;
        end
        if (b==1) && (d==1)
            BCtotNR = BCnr + BC1nr;
            BCtotR = 0;
        elseif (b==1) && (d==2)
            BCtotNR = BCnr;
            BCtotR = BC1r;
        elseif (b==2) && (d==1)
            BCtotNR = BC1nr;
            BCtotR = BCr;
        else
            BCtotNR = 0;
            BCtotR = BCr + BC1r;
        end
        set(handles.BCtotal,'String',BCtotNR)
        if (b==1) && (d==1)
            BCtotNRch = BCnrch + BC1nrch;
            BCtotRch = 0;
        elseif (b==1) && (d==2)
            BCtotNRch = BCnrch;
            BCtotRch = BC1rch;
        elseif (b==2) && (d==1)
            BCtotNRch = BC1nrch;
            BCtotRch = BCrch;
        else
            BCtotNRch = 0;
            BCtotRch = BCrch + BC1rch;
        end
        CapRemBC = (BCtotNR*30) - BCtotNRch;
        set(handles.CapRemanBC,'String',CapRemBC);
    end
end

% --- Executes during object creation, after setting all properties.
function BCtotal_CreateFcn(hObject, eventdata, handles)

% --- Executes on selection change in tipBCtotal.
function tipBCtotal_Callback(hObject, eventdata, handles)
global BCtotNR BCtotR
tipBCtot=get(handles.tipBCtotal,'Value');
RNRBCtotal=get(handles.ronoBCtotal,'Value');
switch tipBCtot
    case 2
        if RNRBCtotal==1
            set(handles.BCtotal,'String',(BCtotNR)*30);
        else 
            set(handles.BCtotal,'String',(BCtotR)*30);
        end
    case 1
        if RNRBCtotal==1
            set(handles.BCtotal,'String',BCtotNR);
        else 
            set(handles.BCtotal,'String',BCtotR);
        end
end
% --- Executes during object creation, after setting all properties.
function tipBCtotal_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoBCtotal.
function ronoBCtotal_Callback(hObject, eventdata, handles)
global BCtotNR BCtotR
tipBCtot=get(handles.tipBCtotal,'Value');
RNRBCtotal=get(handles.ronoBCtotal,'Value');
switch tipBCtot
    case 2
        if RNRBCtotal==1
            set(handles.BCtotal,'String',(BCtotNR)*30);
        else 
            set(handles.BCtotal,'String',(BCtotR)*30);
        end
    case 1
        if RNRBCtotal==1
            set(handles.BCtotal,'String',BCtotNR);
        else 
            set(handles.BCtotal,'String',BCtotR);
        end
end
% --- Executes during object creation, after setting all properties.
function ronoBCtotal_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function AB_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function AB_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipAB.
function tipAB_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function tipAB_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoAB.
function ronoAB_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function ronoAB_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end


% --- Executes during object creation, after setting all properties.
function ABtotal_CreateFcn(hObject, eventdata, handles)

% --- Executes on selection change in ronoABtotal.
function ronoABtotal_Callback(hObject, eventdata, handles)
global ABtotNR ABtotR
tipABtot=get(handles.tipABtotal,'Value');
RNRABtotal=get(handles.ronoABtotal,'Value');
switch tipABtot
    case 2
        if RNRABtotal==1
            set(handles.ABtotal,'String',(ABtotNR)*30);
        else 
            set(handles.ABtotal,'String',(ABtotR)*30);
        end
    case 1
        if RNRABtotal==1
            set(handles.ABtotal,'String',ABtotNR);
        else 
            set(handles.ABtotal,'String',ABtotR);
        end
end
% --- Executes during object creation, after setting all properties.
function ronoABtotal_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipAB1.
function tipAB1_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function tipAB1_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoAB1.
function ronoAB1_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function ronoAB1_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function AB1_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function AB1_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function AB2_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function AB2_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipAB2.
function tipAB2_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function tipAB2_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoAB2.
function ronoAB2_Callback(hObject, eventdata, handles)

% --- Executes during object creation, after setting all properties.
function ronoAB2_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipABtotal.
function tipABtotal_Callback(hObject, eventdata, handles)
global ABtotNR ABtotR
tipABtot=get(handles.tipABtotal,'Value');
RNRABtotal=get(handles.ronoABtotal,'Value');
switch tipABtot
    case 2
        if RNRABtotal==1
            set(handles.ABtotal,'String',(ABtotNR)*30);
        else 
            set(handles.ABtotal,'String',(ABtotR)*30);
        end
    case 1
        if RNRABtotal==1
            set(handles.ABtotal,'String',ABtotNR);
        else 
            set(handles.ABtotal,'String',ABtotR);
        end
end
% --- Executes during object creation, after setting all properties.
function tipABtotal_CreateFcn(hObject, eventdata, handles)
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function AC1_Callback(hObject, eventdata, handles)
% hObject    handle to AC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: get(hObject,'String') returns contents of AC1 as text
%        str2double(get(hObject,'String')) returns contents of AC1 as a double

% --- Executes during object creation, after setting all properties.
function AC1_CreateFcn(hObject, eventdata, handles)
% hObject    handle to AC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: edit controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipAC1.
function tipAC1_Callback(hObject, eventdata, handles)
% hObject    handle to tipAC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: contents = cellstr(get(hObject,'String')) returns tipAC1 contents as cell array
%        contents{get(hObject,'Value')} returns selected item from tipAC1

% --- Executes during object creation, after setting all properties.
function tipAC1_CreateFcn(hObject, eventdata, handles)
% hObject    handle to tipAC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoAC1.
function ronoAC1_Callback(hObject, eventdata, handles)
% hObject    handle to ronoAC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: contents = cellstr(get(hObject,'String')) returns ronoAC1 contents as cell array
%        contents{get(hObject,'Value')} returns selected item from ronoAC1

% --- Executes during object creation, after setting all properties.
function ronoAC1_CreateFcn(hObject, eventdata, handles)
% hObject    handle to ronoAC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

function BC1_Callback(hObject, eventdata, handles)
% hObject    handle to BC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: get(hObject,'String') returns contents of BC1 as text
%        str2double(get(hObject,'String')) returns contents of BC1 as a double

% --- Executes during object creation, after setting all properties.
function BC1_CreateFcn(hObject, eventdata, handles)
% hObject    handle to BC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: edit controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipBC1.
function tipBC1_Callback(hObject, eventdata, handles)
% hObject    handle to tipBC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: contents = cellstr(get(hObject,'String')) returns tipBC1 contents as cell array
%        contents{get(hObject,'Value')} returns selected item from tipBC1

% --- Executes during object creation, after setting all properties.
function tipBC1_CreateFcn(hObject, eventdata, handles)
% hObject    handle to tipBC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoBC1.
function ronoBC1_Callback(hObject, eventdata, handles)
% hObject    handle to ronoBC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% Hints: contents = cellstr(get(hObject,'String')) returns ronoBC1 contents as cell array
%        contents{get(hObject,'Value')} returns selected item from ronoBC1

% --- Executes during object creation, after setting all properties.
function ronoBC1_CreateFcn(hObject, eventdata, handles)
% hObject    handle to ronoBC1 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipCapRemAB.
function tipCapRemAB_Callback(hObject, eventdata, handles)
global ABtotNR ABtotR ABtotNRch ABtotRch
tipCapRemAB=get(handles.tipCapRemAB,'Value');
ronoCapRemAB=get(handles.ronoCapRemAB,'Value');
switch tipCapRemAB
    case 1
        if ronoCapRemAB==1
            CapRemAB= (ABtotNR*30)- ABtotNRch;
            set(handles.CapRemanAB,'String',CapRemAB);
        else
            CapRemAB= (ABtotR*30)- ABtotRch;
            set(handles.CapRemanAB,'String',CapRemAB);
        end
    case 2
        if ronoCapRemAB==1
            CapRemAB= ceil(((ABtotNR*30)- ABtotNRch)*(1/30))
            set(handles.CapRemanAB,'String',CapRemAB);
        else 
            CapRemAB= ceil(((ABtotR*30)- ABtotRch)*(1/30))
            set(handles.CapRemanAB,'String',CapRemAB);
        end
end
function tipCapRemAB_CreateFcn(hObject, eventdata, handles)
% hObject    handle to tipCapRemAB (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoCapRemAB.
function ronoCapRemAB_Callback(hObject, eventdata, handles)
global ABtotNR ABtotR ABtotNRch ABtotRch
tipCapRemAB=get(handles.tipCapRemAB,'Value');
ronoCapRemAB=get(handles.ronoCapRemAB,'Value');
switch tipCapRemAB
    case 1
        if ronoCapRemAB==1
            CapRemAB= (ABtotNR*30)- ABtotNRch;
            set(handles.CapRemanAB,'String',CapRemAB);
        else
            CapRemAB= (ABtotR*30)- ABtotRch;
            set(handles.CapRemanAB,'String',CapRemAB);
        end
    case 2
        if ronoCapRemAB==1
            CapRemAB= ceil(((ABtotNR*30)- ABtotNRch)*(1/30))
            set(handles.CapRemanAB,'String',CapRemAB);
        else 
            CapRemAB= ceil(((ABtotR*30)- ABtotRch)*(1/30))
            set(handles.CapRemanAB,'String',CapRemAB);
        end
end
function ronoCapRemAB_CreateFcn(hObject, eventdata, handles)
% hObject    handle to ronoCapRemAB (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipCapRemAC.
function tipCapRemAC_Callback(hObject, eventdata, handles)
global ACtotNR ACtotR ACtotNRch ACtotRch
tipCapRemAC=get(handles.tipCapRemAC,'Value');
ronoCapRemAC=get(handles.ronoCapRemAC,'Value');
switch tipCapRemAC
    case 1
        if ronoCapRemAC==1
            CapRemAC= (ACtotNR*30)- ACtotNRch;
            set(handles.CapRemanAC,'String',CapRemAC);
        else
            CapRemAC= (ACtotR*30)- ACtotRch;
            set(handles.CapRemanAC,'String',CapRemAC);
        end
    case 2
        if ronoCapRemAC==1
            CapRemAC= ceil(((ACtotNR*30)- ACtotNRch)*(1/30))
            set(handles.CapRemanAC,'String',CapRemAC);
        else 
            CapRemAC= ceil(((ACtotR*30)- ACtotRch)*(1/30))
            set(handles.CapRemanAC,'String',CapRemAC);
        end
end
function tipCapRemAC_CreateFcn(hObject, eventdata, handles)
% hObject    handle to tipCapRemAC (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoCapRemAC.
function ronoCapRemAC_Callback(hObject, eventdata, handles)
global ACtotNR ACtotR ACtotNRch ACtotRch
tipCapRemAC=get(handles.tipCapRemAC,'Value');
ronoCapRemAC=get(handles.ronoCapRemAC,'Value');
switch tipCapRemAC
    case 1
        if ronoCapRemAC==1
            CapRemAC= (ACtotNR*30)- ACtotNRch;
            set(handles.CapRemanAC,'String',CapRemAC);
        else
            CapRemAC= (ACtotR*30)- ACtotRch;
            set(handles.CapRemanAC,'String',CapRemAC);
        end
    case 2
        if ronoCapRemAC==1
            CapRemAC= ceil(((ACtotNR*30)- ACtotNRch)*(1/30))
            set(handles.CapRemanAC,'String',CapRemAC);
        else 
            CapRemAC= ceil(((ACtotR*30)- ACtotRch)*(1/30))
            set(handles.CapRemanAC,'String',CapRemAC);
        end
end
function ronoCapRemAC_CreateFcn(hObject, eventdata, handles)
% hObject    handle to ronoCapRemAC (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in tipCapRemBC.
function tipCapRemBC_Callback(hObject, eventdata, handles)
global BCtotNR BCtotR BCtotNRch BCtotRch
tipCapRemBC=get(handles.tipCapRemBC,'Value');
ronoCapRemBC=get(handles.ronoCapRemBC,'Value');
switch tipCapRemBC
    case 1
        if ronoCapRemBC==1
            CapRemBC= (BCtotNR*30)- BCtotNRch;
            set(handles.CapRemanBC,'String',CapRemBC);
        else
            CapRemBC= (BCtotR*30)- BCtotRch;
            set(handles.CapRemanBC,'String',CapRemBC);
        end
    case 2
        if ronoCapRemBC==1
            CapRemBC= ceil(((BCtotNR*30)- BCtotNRch)*(1/30));
            set(handles.CapRemanBC,'String',CapRemBC);
        else 
            CapRemBC= ceil(((BCtotR*30)- BCtotRch)*(1/30));
            set(handles.CapRemanBC,'String',CapRemBC);
        end
end
function tipCapRemBC_CreateFcn(hObject, eventdata, handles)
% hObject    handle to tipCapRemBC (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on selection change in ronoCapRemBC.
function ronoCapRemBC_Callback(hObject, eventdata, handles)
global BCtotNR BCtotR BCtotNRch BCtotRch
tipCapRemBC=get(handles.tipCapRemBC,'Value');
ronoCapRemBC=get(handles.ronoCapRemBC,'Value');
switch tipCapRemBC
    case 1
        if ronoCapRemBC==1
            CapRemBC= (BCtotNR*30)- BCtotNRch;
            set(handles.CapRemanBC,'String',CapRemBC);
        else
            CapRemBC= (BCtotR*30)- BCtotRch;
            set(handles.CapRemanBC,'String',CapRemBC);
        end
    case 2
        if ronoCapRemBC==1
            CapRemBC= ceil(((BCtotNR*30)- BCtotNRch)*(1/30));
            set(handles.CapRemanBC,'String',CapRemBC);
        else 
            CapRemBC= ceil(((BCtotR*30)- BCtotRch)*(1/30));
            set(handles.CapRemanBC,'String',CapRemBC);
        end
end
function ronoCapRemBC_CreateFcn(hObject, eventdata, handles)
% hObject    handle to ronoCapRemBC (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    empty - handles not created until after all CreateFcns called

% Hint: popupmenu controls usually have a white background on Windows.
%       See ISPC and COMPUTER.
if ispc && isequal(get(hObject,'BackgroundColor'), get(0,'defaultUicontrolBackgroundColor'))
    set(hObject,'BackgroundColor','white');
end

% --- Executes on button press in pushbutton8.
function pushbutton8_Callback(hObject, eventdata, handles)
close
% hObject    handle to pushbutton8 (see GCBO)
% eventdata  reserved - to be defined in a future version of MATLAB
% handles    structure with handles and user data (see GUIDATA)

% --- Executes on key press with focus on pushbutton8 and none of its controls.
function pushbutton8_KeyPressFcn(hObject, eventdata, handles)

% hObject    handle to pushbutton8 (see GCBO)
% eventdata  structure with the following fields (see MATLAB.UI.CONTROL.UICONTROL)
%	Key: name of the key that was pressed, in lower case
%	Character: character interpretation of the key(s) that was pressed
%	Modifier: name(s) of the modifier key(s) (i.e., control, shift) pressed
% handles    structure with handles and user data (see GUIDATA)
