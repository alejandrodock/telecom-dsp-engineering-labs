function varargout = tallerPDH(varargin) 
    % Begin initialization code - DO NOT EDIT 
   gui_Singleton = 1; 
   gui_State = struct('gui_Name',       mfilename, ... 
                      'gui_Singleton',  gui_Singleton, ... 
                      'gui_OpeningFcn', @tallerPDH_OpeningFcn, ... 
                      'gui_OutputFcn',  @tallerPDH_OutputFcn, ... 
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
     
   function tallerPDH_OpeningFcn(hObject, ~, handles, varargin) 
   set(handles.imgAB,'Visible','off'); 
   set(handles.imgAC,'Visible','off'); 
   set(handles.imgBC,'Visible','off'); 
   handles.output = hObject; 
   guidata(hObject, handles); 
     
   function varargout = tallerPDH_OutputFcn(hObject, eventdata, handles) 
   varargout{1} = handles.output; 
   % --- Executes on selection change in capbuscada. 
   function capbuscada_Callback(hObject, eventdata, handles) 
   function capbuscada_CreateFcn(hObject, eventdata, handles) 
   if ispc && isequal(get(hObject,'BackgroundColor'), 
   get(0,'defaultUicontrolBackgroundColor')) 
       set(hObject,'BackgroundColor','white'); 
   end 
     
   % --- Executes on button press in calcular. 
   %BOTON CALCULAR 
   function calcular_Callback(hObject, eventdata, handles) 
   global ABtotNR ABtotR ABtotNRch ABtotRch  
   global BCtotNR BCtotR BCtotNRch BCtotRch 
   global ACtotNR ACtotR ACtotNRch ACtotRch 
   global CapRedundante CapNoRedundante 
   global ch cdc CM
   global CapacidadAB CapacidadBC CapacidadAC 
if 
isempty(get(handles.ABtotal,'String'))||isempty(get(handles.BCtotal,'String'))
||isempty(get(handles.ACtotal,'String')) 
 errordlg('Presione calcular para cada tramo','Advertencia');    
else 
CapacidadRemABr= ABtotR*ch- ABtotRch; 
CapacidadRemABnr= ABtotNR*ch- ABtotNRch; 
CapacidadRemBCr= BCtotR*ch- BCtotRch; 
CapacidadRemBCnr= BCtotNR*ch- BCtotNRch; 
CapacidadRemACr= ACtotR*ch- ACtotRch; 
CapacidadRemACnr= ACtotNR*ch- ACtotNRch; 
  
CapacidadAB = ABtotNR + ABtotR + BCtotR + ACtotR 
CapacidadBC = BCtotNR + ABtotR + BCtotR + ACtotR 
CapacidadAC = ACtotNR + ABtotR + BCtotR + ACtotR 
set(handles.E1deAB,'String',CapacidadAB); 
set(handles.E1deBC,'String',CapacidadBC); 
set(handles.E1deAC,'String',CapacidadAC); 
if (CapacidadAB>CM)||(CapacidadBC>CM)||(CapacidadAC>CM) 
    errordlg('Revise los datos ingresados, ya que en cada tramo no se debe superar %CM E1','ERROR',CM) 
else 
%DETERMINANDO EL MAYOR 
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
%CAPACIDAD REDUNDANTE 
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
         
        CapRedundante = ((CM - RutaCritica)*ch)+ CapacidadRemABr; 
        set(handles.REDUN,'String',CapRedundante) 
        CapNoRedundante = (((CM - CapacidadAB)+(CM - CapCritR2))*ch)+ 
CapacidadRemABnr; 
        set(handles.NOREDUN,'String',CapNoRedundante) 
         
        grafico=imread('tAB.png'); 
        image(grafico) 
        axis off  
%CAMBIA COLOR AL CUADRO 
 
        c=[0.7 0.08 0.08] 
        set(handles.imgAB,'Backgroundcolor',c); 
        a=[0.69 0.08 0.69] 
        b=[0.74 0.65 0.07] 
        set(handles.imgBC,'Backgroundcolor',a); 
        set(handles.imgAC,'Backgroundcolor',b); 
         
    case 2 %Capacidad Buscada BC 
        if CapacidadAB > CapacidadAC 
            CapCritR2 = CapacidadAB; 
        else  
            CapCritR2 = CapacidadAC; 
        end 
        CapRedundante = ((CM - RutaCritica)*ch)+ CapacidadRemBCr; 
        set(handles.REDUN,'String',CapRedundante) 
        CapNoRedundante = (((CM - CapacidadBC)+(CM - CapCritR2))*ch)+ 
CapacidadRemBCnr; 
        set(handles.NOREDUN,'String',CapNoRedundante) 
         
        grafico=imread('tBC.png'); 
        image(grafico) 
        axis off  
%CAMBIA COLOR AL CUADRO 
 
        c=[0.7 0.08 0.08] 
        a=[0.05 0.09 0.61] 
        b=[0.74 0.65 0.07] 
        set(handles.imgBC,'Backgroundcolor',c); 
        set(handles.imgAB,'Backgroundcolor',a); 
        set(handles.imgAC,'Backgroundcolor',b); 
         
    case 3 %Capacidad Buscada AC 
        if (CapacidadAB >= CapacidadBC) 
            CapCritR2 = CapacidadAB; 
        else  
            CapCritR2 = CapacidadBC; 
        end 
        CapRedundante = ((CM - RutaCritica)*ch)+ CapacidadRemACr 
        set(handles.REDUN,'String',CapRedundante) 
        CapNoRedundante = (((CM - CapacidadAC)+(CM - CapCritR2))*ch)+ 
CapacidadRemACnr 
        set(handles.NOREDUN,'String',CapNoRedundante) 
         
        grafico=imread('tAC.png'); 
        image(grafico) 
        axis off  
%CAMBIA COLOR AL CUADRO 
        c=[0.7 0.08 0.08]% 
        set(handles.imgAC,'Backgroundcolor',c); 
        a=[0.69 0.08 0.69] 
        b=[0.05 0.09 0.61] 
        set(handles.imgBC,'Backgroundcolor',a); 
        set(handles.imgAB,'Backgroundcolor',b); 
       end 
        
end 
end 
function cargarAB_Callback(hObject, eventdata, handles) 
global ABtotNR ABtotR ABtotNRch ABtotRch 
global ch cdc CM; 
a = get(handles.tipAB,'Value'); 
b = get(handles.ronoAB,'Value'); 
c = get(handles.tipAB1,'Value'); 
d = get(handles.ronoAB1,'Value'); 
AB=str2double(get(handles.AB,'String')); 
AB1=str2double(get(handles.AB1,'String')); 
mod1=mod(AB,1); 
mod1=mod(AB1,1); 
%IF PARA DETERMINAR LASEQUIVALENCIAS 
if isempty(get(handles.AB,'String')) || 
isempty(get(handles.AB1,'String'))||(mod(str2double(get(handles.AB,'String')),
1)~= 0)||(mod(str2double(get(handles.AB1,'String')),1)~= 0) 
 msgbox('Rellene los espacios faltantes, si no los requiere, llenelos con 0 o 
en todo caso ingreso un numero no valido','Advertencia','modal');    
else 
 switch a 
    case 1 
        ABe1= ceil(AB*(1/ch)); %ENTREGA UN VALOR ENTERO SUPERIOR 
        ABch= AB; 
    case 2 
        ABe1 = AB; 
        ABch= AB*ch; 
    case 3 
        ABe1 =cdc*AB; 
        ABch= AB*(cdc*ch); 
 end 
switch c 
    case 1 
        AB1e1= ceil(AB1*(1/ch)); 
        AB1ch= AB1; 
    case 2 
        AB1e1 = AB1; 
        AB1ch=AB1*ch; 
    case 3 
        AB1e1 =cdc*AB1; 
        AB1ch= AB1*(cdc*ch); 
end 
if (ABe1>CM) || (AB1e1>CM) 
    errordlg('Los valores superan lo estipulado, no deben ser mayores a la 
Capacidad Máxima','ERROR','modal'); 
else 
switch b 
    case 1 
        ABnr =ABe1; 
        ABnrch = ABch; 
    case 2 
        ABr =ABe1; 
        ABrch= ABch; 
end 
switch d 
    case 1 
        AB1nr =AB1e1; 
        AB1nrch=AB1ch; 
    case 2 
        AB1r =AB1e1; 
        AB1rch=AB1ch; 
end 
  
if (b==1) && (d==1) 
    ABtotNR= ABnr+AB1nr; 
    ABtotR= 0; 
elseif (b==1) && (d==2) 
    ABtotNR= ABnr; 
    ABtotR= AB1r; 
elseif (b==2) && (d==1) 
    ABtotNR= AB1nr; 
    ABtotR= ABr; 
else (b==2) && (d==2) 
    ABtotNR= 0; 
    ABtotR= ABr+AB1r; 
end 
set(handles.ABtotal,'String',ABtotNR) 
if (b==1) && (d==1) 
    ABtotNRch= ABnrch+AB1nrch; 
    ABtotRch= 0; 
elseif (b==1) && (d==2) 
    ABtotNRch= ABnrch; 
    ABtotRch= AB1rch; 
elseif (b==2) && (d==1) 
    ABtotNRch= AB1nrch; 
    ABtotRch= ABrch; 
else (b==2) && (d==2) 
    ABtotNRch= 0; 
    ABtotRch= ABrch+AB1rch; 
end 
%CAPACIDAD REMANENTE 
CapRemAB= (ABtotNR*ch)- ABtotNRch; 
set(handles.CapRemanAB,'String',CapRemAB); 
end 
end 
% --- Executes during object creation, after setting all properties. 
function NOREDUN_CreateFcn(~, eventdata, handles) 
  
% BOTON PARA ESCOGER TIPO PARA LA CAPACIDAD NO REDUNDANTE 
function tipCapbusNR_Callback(hObject, eventdata, handles) 
global CapNoRedundante 
global ch cdc CM; 
a=get(handles.tipCapbusNR,'Value'); 
switch a 
    case 1 
    set(handles.NOREDUN,'String',CapNoRedundante) 
    case 2 
    set(handles.NOREDUN,'String',ceil(CapNoRedundante*(1/ch))) 
end 
  
function tipCapbusNR_CreateFcn(hObject, eventdata, handles) 
if ispc && isequal(get(hObject,'BackgroundColor'), 
get(0,'defaultUicontrolBackgroundColor')) 
    set(hObject,'BackgroundColor','white'); 
end 
  
% CAJA PARA LA CAPACIDAD REDUNDANTE MAXIMA 
function REDUN_CreateFcn(hObject, eventdata, handles) 
  
% BOTON PARA ESCOGER TIPO PARA LA CAPACIDAD REDUNDANTE 
function tipCapbusR_Callback(hObject, eventdata, handles) 
global CapRedundante 
global ch cdc CM 
a=get(handles.tipCapbusR,'Value'); 
switch a 
    case 1 
    set(handles.REDUN,'String',CapRedundante) 
    case 2 
    set(handles.REDUN,'String',ceil(CapRedundante*(1/ch))) 
end 
function tipCapbusR_CreateFcn(hObject, eventdata, handles) 
if ispc && isequal(get(hObject,'BackgroundColor'), 
get(0,'defaultUicontrolBackgroundColor')) 
    set(hObject,'BackgroundColor','white'); 
end 
  
% TEXTO PARA INGRESAR AC: 
function AC_Callback(hObject, eventdata, handles) 
  
    % --- Executes during object creation, after setting all properties. 
    function AC_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
    % --- Executes on selection change in tipAC. 
    function tipAC_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function tipAC_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
    % --- Executes on selection change in ronoAC. 
    function ronoAC_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function ronoAC_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
    % --- Executes on button press in cargarAC. 
    function cargarAC_Callback(hObject, eventdata, handles) 
    global ACtotNR ACtotR ACtotNRch ACtotRch 
    global ch cdc CM; 
    a = get(handles.tipAC,'Value'); 
    b = get(handles.ronoAC,'Value'); 
    c = get(handles.tipAC1,'Value'); 
    d = get(handles.ronoAC1,'Value'); 
    AC=str2double(get(handles.AC,'String')); 
    AC1=str2double(get(handles.AC1,'String')); 
    if isempty(get(handles.AC,'String')) || 
    isempty(get(handles.AC1,'String'))||(mod(str2double(get(handles.AC,'String')),
    1)~= 0)||(mod(str2double(get(handles.AC1,'String')),1)~= 0) 
     msgbox('Rellene los espacios faltantes, si no los requiere, llenelos con 
    0','Advertencia','modal');    
    else 
    switch a 
        case 1 
            ACe1= ceil(AC*(1/ch)); 
            ACch= AC; 
        case 2 
            ACe1 = AC; 
            ACch= AC*ch; 
        case 3 
            ACe1 =cdc*AC; 
            ACch= AC*(ch*cdc); 
    end 
    switch c 
        case 1 
            AC1e1= ceil(AC1*(1/ch)); 
            AC1ch= AC1; 
        case 2 
            AC1e1 = AC1;
            AC1ch= AC1*ch; 
            case 3 
                AC1e1 =cdc*AC1; 
                AC1ch= AC1*(ch*cdc); 
        end 
        if (ACe1>CM) || (AC1e1>CM) 
            errordlg('Los valores superan lo estipulado, no deben ser mayores a la 
        Capacidad Máxima','ERROR','modal'); 
        else 
        switch b 
            case 1 
                ACnr =ACe1; 
                ACnrch = ACch; 
            case 2 
                ACr =ACe1; 
                ACrch= ACch; 
        end 
        switch d 
            case 1 
                AC1nr =AC1e1; 
                AC1nrch=AC1ch; 
            case 2 
                AC1r =AC1e1; 
                AC1rch=AC1ch; 
        end 
          
        if (b==1) && (d==1) 
            ACtotNR= ACnr+AC1nr; 
            ACtotR= 0; 
        elseif (b==1) && (d==2) 
            ACtotNR= ACnr; 
            ACtotR= AC1r; 
        elseif (b==2) && (d==1) 
            ACtotNR= AC1nr; 
            ACtotR= ACr; 
        else (b==2) && (d==2) 
            ACtotNR= 0; 
            ACtotR= ACr+AC1r; 
        end 
        set(handles.ACtotal,'String',ACtotNR); 
        if (b==1) && (d==1) 
            ACtotNRch= ACnrch+AC1nrch; 
            ACtotRch= 0; 
        elseif (b==1) && (d==2) 
            ACtotNRch= ACnrch; 
            ACtotRch= AC1rch; 
        elseif (b==2) && (d==1) 
            ACtotNRch= AC1nrch; 
            ACtotRch= ACrch; 
        else (b==2) && (d==2) 
            ACtotNRch= 0; 
            ACtotRch= ACrch+AC1rch; 
        end 
        %CAPACIDAD REMANENTE 
        CapRemAC= (ACtotNR*ch)- ACtotNRch; 
        set(handles.CapRemanAC,'String',CapRemAC); 
          
        end 
        end 
          
        % --- Executes during object creation, after setting all properties. 
        function ACtotal_CreateFcn(hObject, eventdata, handles) 
          
        % --- Executes on selection change in ronoACtotal. 
function ronoACtotal_Callback(hObject, eventdata, handles) 
    global ACtotNR ACtotR 
    global ch cdc CM 
    tipACtot=get(handles.tipACtotal,'Value'); 
    RNRACtotal=get(handles.ronoACtotal,'Value'); 
    switch tipACtot 
        case 2 
            if RNRACtotal==1 
                set(handles.ACtotal,'String',(ACtotNR)*ch); 
            else  
                set(handles.ACtotal,'String',(ACtotR)*ch); 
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
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipACtotal. 
    function tipACtotal_Callback(hObject, eventdata, handles) 
    global ACtotNR ACtotR 
    global ch cdc CM 
    tipACtot=get(handles.tipACtotal,'Value'); 
    RNRACtotal=get(handles.ronoACtotal,'Value'); 
    switch tipACtot 
        case 2 
            if RNRACtotal==1 
                set(handles.ACtotal,'String',(ACtotNR)*ch); 
            else  
                set(handles.ACtotal,'String',(ACtotR)*ch); 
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
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    function BC_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function BC_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
  
  
    % --- Executes on selection change in tipBC. 
    function tipBC_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function tipBC_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoBC. 
    function ronoBC_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function ronoBC_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on button press in cargarBC. 
    function cargarBC_Callback(hObject, eventdata, handles) 
    global BCtotNR BCtotR BCtotNRch BCtotRch 
    global ch cdc CM 
    a = get(handles.tipBC,'Value'); 
    b = get(handles.ronoBC,'Value'); 
    c = get(handles.tipBC1,'Value'); 
    d = get(handles.ronoBC1,'Value'); 
    BC=str2double(get(handles.BC,'String')); 
    BC1=str2double(get(handles.BC1,'String')); 
    if isempty(get(handles.BC,'String')) || 
    isempty(get(handles.BC1,'String'))||(mod(str2double(get(handles.BC,'String')),
    1)~= 0)||(mod(str2double(get(handles.BC1,'String')),1)~= 0) 
     msgbox('Rellene los espacios faltantes, si no los requiere, llenelos con 
    0','Advertencia','modal');    
    else 
    switch a 
        case 1 
            BCe1= ceil(BC*(1/ch)); 
            BCch=BC; 
        case 2 
            BCe1 = BC; 
            BCch= BC*ch; 
        case 3 
            BCe1 =cdc*BC; 
            BCch=BC*(ch*cdc); 
    end 
    switch c 
        case 1 
            BC1e1= ceil(BC1*(1/ch)); 
            BC1ch=BC1; 
        case 2 
            BC1e1 = BC1; 
            BC1ch=BC1*ch; 
        case 3 
            BC1e1 =cdc*BC1; 
            BC1ch=BC1*(ch*cdc); 
        end 
        if (BCe1>CM) || (BC1e1>CM) 
            errordlg('Los valores superan lo estipulado, no deben ser mayores a la 
        Capacidad Máxima','ERROR','modal'); 
        else 
        switch b 
            case 1 
                BCnr =BCe1; 
                BCnrch = BCch; 
            case 2 
                BCr =BCe1; 
                BCrch= BCch; 
        end 
        switch d 
            case 1 
                BC1nr =BC1e1; 
                BC1nrch=BC1ch; 
            case 2 
                BC1r =BC1e1; 
                BC1rch=BC1ch; 
        end 
        if (b==1) && (d==1) 
            BCtotNR= BCnr+BC1nr; 
            BCtotR= 0; 
        elseif (b==1) && (d==2) 
            BCtotNR= BCnr; 
            BCtotR= BC1r; 
        elseif (b==2) && (d==1) 
            BCtotNR= BC1nr; 
            BCtotR= BCr; 
        else (b==2) && (d==2) 
            BCtotNR= 0; 
            BCtotR= BCr+BC1r; 
        end 
        set(handles.BCtotal,'String',BCtotNR) 
        if (b==1) && (d==1) 
            BCtotNRch= BCnrch+BC1nrch; 
            BCtotRch= 0; 
        elseif (b==1) && (d==2) 
            BCtotNRch= BCnrch; 
            BCtotRch= BC1rch; 
        elseif (b==2) && (d==1) 
            BCtotNRch= BC1nrch; 
            BCtotRch= BCrch; 
        else (b==2) && (d==2) 
            BCtotNRch= 0; 
            BCtotRch= BCrch+BC1rch; 
        end 
        %CAPACIDAD REMANENTE 
        CapRemBC= (BCtotNR*ch)- BCtotNRch; 
        set(handles.CapRemanBC,'String',CapRemBC); 
          
        end 
        end 
          
        % --- Executes during object creation, after setting all properties. 
        function BCtotal_CreateFcn(hObject, eventdata, handles) 
          
        % --- Executes on selection change in tipBCtotal. 
        function tipBCtotal_Callback(hObject, eventdata, handles) 
        global BCtotNR BCtotR 
        global ch cdc CM 
        tipBCtot=get(handles.tipBCtotal,'Value'); 
        RNRBCtotal=get(handles.ronoBCtotal,'Value'); 
        switch tipBCtot 
            case 2 
                if RNRBCtotal==1 
                    set(handles.BCtotal,'String',(BCtotNR)*ch); 
                else  
                    set(handles.BCtotal,'String',(BCtotR)*ch); 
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
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
            set(hObject,'BackgroundColor','white'); 
        end 
          
          
        % --- Executes on selection change in ronoBCtotal. 
        function ronoBCtotal_Callback(hObject, eventdata, handles) 
        global BCtotNR BCtotR 
        global ch cdc CM 
        tipBCtot=get(handles.tipBCtotal,'Value'); 
        RNRBCtotal=get(handles.ronoBCtotal,'Value'); 
        switch tipBCtot 
            case 2 
                if RNRBCtotal==1 
                    set(handles.BCtotal,'String',(BCtotNR)*ch); 
                else  
                    set(handles.BCtotal,'String',(BCtotR)*ch); 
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
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
            set(hObject,'BackgroundColor','white'); 
        end 
          
          
          
        function AB_Callback(hObject, eventdata, handles) 
          
        % --- Executes during object creation, after setting all properties. 
        function AB_CreateFcn(hObject, eventdata, handles) 
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
            set(hObject,'BackgroundColor','white'); 
        end 
          
         
   % --- Executes on selection change in tipAB. 
function tipAB_Callback(hObject, eventdata, handles) 
  
    % --- Executes during object creation, after setting all properties. 
    function tipAB_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoAB. 
    function ronoAB_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function ronoAB_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes during object creation, after setting all properties. 
    function ABtotal_CreateFcn(hObject, eventdata, handles) 
      
    % --- Executes on selection change in ronoABtotal. 
    function ronoABtotal_Callback(hObject, eventdata, handles) 
    global ABtotNR ABtotR 
    global ch cdc CM 
    tipABtot=get(handles.tipABtotal,'Value'); 
    RNRABtotal=get(handles.ronoABtotal,'Value'); 
    switch tipABtot 
        case 2 
            if RNRABtotal==1 
                set(handles.ABtotal,'String',(ABtotNR)*ch); 
            else  
                set(handles.ABtotal,'String',(ABtotR)*ch); 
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
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipAB1. 
    function tipAB1_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function tipAB1_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
           
  
% --- Executes on selection change in ronoAB1. 
function ronoAB1_Callback(hObject, eventdata, handles) 
  
    % --- Executes during object creation, after setting all properties. 
    function ronoAB1_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
      
    function AB1_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function AB1_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
      
    function AB2_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function AB2_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipAB2. 
    function tipAB2_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function tipAB2_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoAB2. 
    function ronoAB2_Callback(hObject, eventdata, handles) 
      
    % --- Executes during object creation, after setting all properties. 
    function ronoAB2_CreateFcn(hObject, eventdata, handles) 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipABtotal. 
    function tipABtotal_Callback(hObject, eventdata, handles) 
    global ABtotNR ABtotR 
    global ch cdc CM 
    tipABtot=get(handles.tipABtotal,'Value'); 
    RNRABtotal=get(handles.ronoABtotal,'Value'); 
    switch tipABtot 
        case 2 
            if RNRABtotal==1 
                set(handles.ABtotal,'String',(ABtotNR)*ch); 
            else  
                set(handles.ABtotal,'String',(ABtotR)*ch); 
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
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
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
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipAC1. 
    function tipAC1_Callback(hObject, eventdata, handles) 
    % hObject    handle to tipAC1 (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    structure with handles and user data (see GUIDATA) 
      
    % Hints: contents = cellstr(get(hObject,'String')) returns tipAC1 contents as 
    cell array 
    %        contents{get(hObject,'Value')} returns selected item from tipAC1 
      
      
    % --- Executes during object creation, after setting all properties. 
    function tipAC1_CreateFcn(hObject, eventdata, handles) 
        % hObject    handle to tipAC1 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    empty - handles not created until after all CreateFcns called 
          
        % Hint: popupmenu controls usually have a white background on Windows. 
        %       See ISPC and COMPUTER. 
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
            set(hObject,'BackgroundColor','white'); 
        end 
          
          
        % --- Executes on selection change in ronoAC1. 
        function ronoAC1_Callback(hObject, eventdata, handles) 
        % hObject    handle to ronoAC1 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    structure with handles and user data (see GUIDATA) 
          
        % Hints: contents = cellstr(get(hObject,'String')) returns ronoAC1 contents as 
        cell array 
        %        contents{get(hObject,'Value')} returns selected item from ronoAC1 
          
          
        % --- Executes during object creation, after setting all properties. 
        function ronoAC1_CreateFcn(hObject, eventdata, handles) 
        % hObject    handle to ronoAC1 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    empty - handles not created until after all CreateFcns called 
          
        % Hint: popupmenu controls usually have a white background on Windows. 
        %       See ISPC and COMPUTER. 
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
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
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
            set(hObject,'BackgroundColor','white'); 
        end 
                
% --- Executes on selection change in tipBC1. 
function tipBC1_Callback(hObject, eventdata, handles) 
    % hObject    handle to tipBC1 (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    structure with handles and user data (see GUIDATA) 
      
    % Hints: contents = cellstr(get(hObject,'String')) returns tipBC1 contents as 
    cell array 
    %        contents{get(hObject,'Value')} returns selected item from tipBC1 
      
      
    % --- Executes during object creation, after setting all properties. 
    function tipBC1_CreateFcn(hObject, eventdata, handles) 
    % hObject    handle to tipBC1 (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    empty - handles not created until after all CreateFcns called 
      
    % Hint: popupmenu controls usually have a white background on Windows. 
    %       See ISPC and COMPUTER. 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoBC1. 
    function ronoBC1_Callback(hObject, eventdata, handles) 
    % hObject    handle to ronoBC1 (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    structure with handles and user data (see GUIDATA) 
      
    % Hints: contents = cellstr(get(hObject,'String')) returns ronoBC1 contents as 
    cell array 
    %        contents{get(hObject,'Value')} returns selected item from ronoBC1 
      
      
    % --- Executes during object creation, after setting all properties. 
    function ronoBC1_CreateFcn(hObject, eventdata, handles) 
    % hObject    handle to ronoBC1 (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    empty - handles not created until after all CreateFcns called 
      
    % Hint: popupmenu controls usually have a white background on Windows. 
    %       See ISPC and COMPUTER. 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipCapRemAB. 
    function tipCapRemAB_Callback(hObject, eventdata, handles) 
    global ABtotNR ABtotR ABtotNRch ABtotRch 
    global ch cdc CM 
    tipCapRemAB=get(handles.tipCapRemAB,'Value'); 
    ronoCapRemAB=get(handles.ronoCapRemAB,'Value'); 
    switch tipCapRemAB 
        case 1 
            if ronoCapRemAB==1 
                CapRemAB= (ABtotNR*ch)- ABtotNRch; 
                set(handles.CapRemanAB,'String',CapRemAB); 
            else 
                CapRemAB= (ABtotR*ch)- ABtotRch; 
                set(handles.CapRemanAB,'String',CapRemAB); 
            end 
        case 2 
            if ronoCapRemAB==1 
                CapRemAB= ceil(((ABtotNR*ch)- ABtotNRch)*(1/ch)) 
                set(handles.CapRemanAB,'String',CapRemAB); 
            else  
                CapRemAB= ceil(((ABtotR*ch)- ABtotRch)*(1/ch)) 
                set(handles.CapRemanAB,'String',CapRemAB); 
            end 
    end 
    function tipCapRemAB_CreateFcn(hObject, eventdata, handles) 
    % hObject    handle to tipCapRemAB (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    empty - handles not created until after all CreateFcns called 
      
    % Hint: popupmenu controls usually have a white background on Windows. 
    %       See ISPC and COMPUTER. 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoCapRemAB. 
    function ronoCapRemAB_Callback(hObject, eventdata, handles) 
    global ABtotNR ABtotR ABtotNRch ABtotRch 
    global ch cdc CM 
    tipCapRemAB=get(handles.tipCapRemAB,'Value'); 
    ronoCapRemAB=get(handles.ronoCapRemAB,'Value'); 
    switch tipCapRemAB 
        case 1 
            if ronoCapRemAB==1 
                CapRemAB= (ABtotNR*ch)- ABtotNRch; 
                set(handles.CapRemanAB,'String',CapRemAB); 
            else 
                CapRemAB= (ABtotR*ch)- ABtotRch; 
                set(handles.CapRemanAB,'String',CapRemAB); 
            end 
        case 2 
            if ronoCapRemAB==1 
                CapRemAB= ceil(((ABtotNR*ch)- ABtotNRch)*(1/ch)) 
                set(handles.CapRemanAB,'String',CapRemAB); 
            else  
                CapRemAB= ceil(((ABtotR*ch)- ABtotRch)*(1/ch)) 
                set(handles.CapRemanAB,'String',CapRemAB); 
            end 
    end 
    function ronoCapRemAB_CreateFcn(hObject, eventdata, handles) 
    % hObject    handle to ronoCapRemAB (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    empty - handles not created until after all CreateFcns called 
      
    % Hint: popupmenu controls usually have a white background on Windows. 
    %       See ISPC and COMPUTER. 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
     
  
% --- Executes on selection change in tipCapRemAC. 
function tipCapRemAC_Callback(hObject, eventdata, handles) 
    global ACtotNR ACtotR ACtotNRch ACtotRch 
    global ch cdc CM; 
    tipCapRemAC=get(handles.tipCapRemAC,'Value'); 
    ronoCapRemAC=get(handles.ronoCapRemAC,'Value'); 
    switch tipCapRemAC 
        case 1 
            if ronoCapRemAC==1 
                CapRemAC= (ACtotNR*ch)- ACtotNRch; 
                set(handles.CapRemanAC,'String',CapRemAC); 
            else 
                CapRemAC= (ACtotR*ch)- ACtotRch; 
                set(handles.CapRemanAC,'String',CapRemAC); 
            end 
        case 2 
            if ronoCapRemAC==1 
                CapRemAC= ceil(((ACtotNR*ch)- ACtotNRch)*(1/ch)) 
                set(handles.CapRemanAC,'String',CapRemAC); 
            else  
                CapRemAC= ceil(((ACtotR*ch)- ACtotRch)*(1/ch)) 
                set(handles.CapRemanAC,'String',CapRemAC); 
            end 
    end 
    function tipCapRemAC_CreateFcn(hObject, eventdata, handles) 
    % hObject    handle to tipCapRemAC (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    empty - handles not created until after all CreateFcns called 
      
    % Hint: popupmenu controls usually have a white background on Windows. 
    %       See ISPC and COMPUTER. 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoCapRemAC. 
    function ronoCapRemAC_Callback(hObject, eventdata, handles) 
    global ACtotNR ACtotR ACtotNRch ACtotRch 
    global ch cdc CM; 
    tipCapRemAC=get(handles.tipCapRemAC,'Value'); 
    ronoCapRemAC=get(handles.ronoCapRemAC,'Value'); 
    switch tipCapRemAC 
        case 1 
            if ronoCapRemAC==1 
                CapRemAC= (ACtotNR*ch)- ACtotNRch; 
                set(handles.CapRemanAC,'String',CapRemAC); 
            else 
                CapRemAC= (ACtotR*ch)- ACtotRch; 
                set(handles.CapRemanAC,'String',CapRemAC); 
            end 
        case 2 
            if ronoCapRemAC==1 
                CapRemAC= ceil(((ACtotNR*ch)- ACtotNRch)*(1/ch)) 
                set(handles.CapRemanAC,'String',CapRemAC); 
            else  
                CapRemAC= ceil(((ACtotR*ch)- ACtotRch)*(1/ch)) 
                set(handles.CapRemanAC,'String',CapRemAC); 
            end 
    end 
    function ronoCapRemAC_CreateFcn(hObject, eventdata, handles) 
        % hObject    handle to ronoCapRemAC (see GCBO) 
% eventdata  reserved - to be defined in a future version of MATLAB 
% handles    empty - handles not created until after all CreateFcns called 
  
% Hint: popupmenu controls usually have a white background on Windows. 
%       See ISPC and COMPUTER. 
if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in tipCapRemBC. 
    function tipCapRemBC_Callback(hObject, eventdata, handles) 
    global BCtotNR BCtotR BCtotNRch BCtotRch 
    global ch cdc CM 
    tipCapRemBC=get(handles.tipCapRemBC,'Value'); 
    ronoCapRemBC=get(handles.ronoCapRemBC,'Value'); 
    switch tipCapRemBC 
        case 1 
            if ronoCapRemBC==1 
                CapRemBC= (BCtotNR*ch)- BCtotNRch; 
                set(handles.CapRemanBC,'String',CapRemBC); 
            else 
                CapRemBC= (BCtotR*ch)- BCtotRch; 
                set(handles.CapRemanBC,'String',CapRemBC); 
            end 
        case 2 
            if ronoCapRemBC==1 
                CapRemBC= ceil(((BCtotNR*ch)- BCtotNRch)*(1/ch)); 
                set(handles.CapRemanBC,'String',CapRemBC); 
            else  
                CapRemBC= ceil(((BCtotR*ch)- BCtotRch)*(1/ch)); 
                set(handles.CapRemanBC,'String',CapRemBC); 
            end 
    end 
    function tipCapRemBC_CreateFcn(hObject, eventdata, handles) 
    % hObject    handle to tipCapRemBC (see GCBO) 
    % eventdata  reserved - to be defined in a future version of MATLAB 
    % handles    empty - handles not created until after all CreateFcns called 
      
    % Hint: popupmenu controls usually have a white background on Windows. 
    %       See ISPC and COMPUTER. 
    if ispc && isequal(get(hObject,'BackgroundColor'), 
    get(0,'defaultUicontrolBackgroundColor')) 
        set(hObject,'BackgroundColor','white'); 
    end 
      
      
    % --- Executes on selection change in ronoCapRemBC. 
    function ronoCapRemBC_Callback(hObject, eventdata, handles) 
    global BCtotNR BCtotR BCtotNRch BCtotRch 
    global ch cdc CM 
    tipCapRemBC=get(handles.tipCapRemBC,'Value'); 
    ronoCapRemBC=get(handles.ronoCapRemBC,'Value'); 
    switch tipCapRemBC 
        case 1 
            if ronoCapRemBC==1 
                CapRemBC= (BCtotNR*ch)- BCtotNRch; 
                set(handles.CapRemanBC,'String',CapRemBC); 
            else 
                CapRemBC= (BCtotR*ch)- BCtotRch; 
                set(handles.CapRemanBC,'String',CapRemBC); 
            end 
            case 2 
                if ronoCapRemBC==1 
                    CapRemBC= ceil(((BCtotNR*ch)- BCtotNRch)*(1/ch)); 
                    set(handles.CapRemanBC,'String',CapRemBC); 
                else  
                    CapRemBC= ceil(((BCtotR*ch)- BCtotRch)*(1/ch)); 
                    set(handles.CapRemanBC,'String',CapRemBC); 
                end 
        end 
        function ronoCapRemBC_CreateFcn(hObject, eventdata, handles) 
        % hObject    handle to ronoCapRemBC (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    empty - handles not created until after all CreateFcns called 
          
        % Hint: popupmenu controls usually have a white background on Windows. 
        %       See ISPC and COMPUTER. 
        if ispc && isequal(get(hObject,'BackgroundColor'), 
        get(0,'defaultUicontrolBackgroundColor')) 
            set(hObject,'BackgroundColor','white'); 
        end 
          
          
        % --- Executes during object creation, after setting all properties. 
        function axes1_CreateFcn(hObject, eventdata, handles) 
          
        % hObject    handle to axes1 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    empty - handles not created until after all CreateFcns called 
          
        % Hint: place code in OpeningFcn to populate axes1 
          
          
        % --- Executes on button press in pushbutton8. 
        function pushbutton8_Callback(hObject, eventdata, handles) 
        close 
        Caratula 
          
        % hObject    handle to pushbutton8 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    structure with handles and user data (see GUIDATA) 
          
          
        % --- Executes on key press with focus on pushbutton8 and none of its 
        controls. 
        function pushbutton8_KeyPressFcn(hObject, eventdata, handles) 
          
        % hObject    handle to pushbutton8 (see GCBO) 
        % eventdata  structure with the following fields (see 
        MATLAB.UI.CONTROL.UICONTROL) 
        %   Key: name of the key that was pressed, in lower case 
        %   Character: character interpretation of the key(s) that was pressed 
        %   Modifier: name(s) of the modifier key(s) (i.e., control, shift) pressed 
        % handles    structure with handles and user data (see GUIDATA) 
          
          
        % --- Executes on button press in pushbutton9. 
        function pushbutton9_Callback(hObject, eventdata, handles) 
        global CapacidadAB CapacidadBC CapacidadAC 
        set(handles.imgAB,'Visible','on'); 
        set(handles.imgAC,'Visible','on'); 
        set(handles.imgBC,'Visible','on'); %MUESTRA O ACTIVA EL CUADRO OCULTO 
        set(handles.imgAB,'String',CapacidadAB); 
        set(handles.imgBC,'String',CapacidadBC); 
        set(handles.imgAC,'String',CapacidadAC); 
          
        % hObject    handle to pushbutton9 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    structure with handles and user data (see GUIDATA) 
          
          
        % --- Executes during object creation, after setting all properties. 
        %DETERMINAR IMAGEN PRINCIPAL DEL AXES 
        function axes2_CreateFcn(hObject, eventdata, handles) 
        grafico=imread('imagen3.png'); 
        image(grafico) 
        axis off  
        % hObject    handle to axes2 (see GCBO) 
        % eventdata  reserved - to be defined in a future version of MATLAB 
        % handles    empty - handles not created until after all CreateFcns called 
          
        % Hint: place code in OpeningFcn to populate axes2 
         
        