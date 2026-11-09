class General:
    apply = "Aplicar"
    autostartItem = "AutoIniciar"
    browse = "Explorar..."
    cancel = "Cancelar"
    choose = "Escoger"
    configTree = "Opciones de Configuracion"
    deleteLinkedItems = "Al menos un elemento no seleccionado esta referenciado en un elemento que si ha sido seleccionado. Si desea continuar borrando la actual seleccion, el elemento referido no volvera a operar correctamente nunca mas.\n\nEsta ud. seguro de querer borrar la seleccion actual?"
    deleteManyQuestion = "Este Elemento tiene %s subelementos.\nEsta ud. seguro de que quiere borrar todos ellos?"
    deletePlugin = "Este plugin es usado por alguna accion de su configuracion actual.\nNo puede se borrado, hasta que las acciones que estan usando el plugin hallan sido eliminadas."
    deleteQuestion = "Esta ud. seguro que quiere borrar este elemento?"
    help = "&Ayuda"
    moreTag = "mas..."
    noOptionsAction = "Esta accion no tiene opciones configurables."
    noOptionsPlugin = "Este plugin no tiene opciones configurables"
    ok = "Aceptar"
    pluginLabel = "Plugin: %s"
    test = "&Test"
    unnamedEvent = "<evento sin nombre>"
    unnamedFile = "<fichero sin nombre>"
    unnamedFolder = "<directorio sin nombre>"
    unnamedMacro = "<macro sin nombre>"
class MainFrame:
    onlyLogAssigned = "&Registrar solamente los eventos asignados y activados"
    class Logger:
        caption = "Log"
        descriptionHeader = "Descripcion"
        timeHeader = "Tiempo"
        welcomeText = "---> Bienvenido a EventGhost <---"
    class Menu:
        About = "&Acerca de EventGhost"
        AddPlugin = "Añadir Plugin"
        Apply = "&Aplicar Cambios"
        CheckUpdate = "Comprobar actualizaciones ahora...."
        ClearLog = "Limpiar Log"
        Close = "&Cerrar"
        CollapseAll = "&Colapsar Todo"
        ConfigurationMenu = "&Configuracion"
        Copy = "&Copiar"
        Cut = "Cor&tar"
        Delete = "&Borrar"
        Disabled = "Deshabilitar Elemento"
        Configure = "Configurar Elemento"
        EditMenu = "&Editar"
        Execute = "Ejecutar Elemento"
        Exit = "&Salir"
        ExpandAll = "&Expandir Todo"
        ExpandOnEvents = "Auto Resaltar un evento"
        ExpandTillMacro = "Auto expandir solo hasta macro"
        Export = "Exportar..."
        FileMenu = "&Archivo"
        Find = "&Buscar"
        FindNext = "Buscar &Siguiente"
        HelpMenu = "&Ayuda"
        HideShowToolbar = "Barra de Herramientas"
        Import = "Importar..."
        LogActions = "Registro de Acciones "
        LogMacros = "Registro de Macros"
        LogTime = "Registro de Tiempos"
        New = "&Nuevo"
        AddAction = "Añadir Accion"
        AddEvent = "Añadir Evento"
        AddFolder = "Añadir directorio"
        AddMacro = "Añadir Macro"
        Open = "&Abrir"
        Options = "&Opciones..."
        Paste = "&Pegar"
        Redo = "&Rehacer"
        Rename = "Renombrar Elemento"
        Reset = "Inicializar"
        Save = "&Guardar"
        SaveAs = "Guardar &Como"
        SelectAll = "Seleccionar &Todo"
        Undo = "&Deshacer"
        ViewMenu = "Ver"
        WebForum = "Foros de Soporte"
        WebHomepage = "Pagina Web"
        WebWiki = "Wiki"
    class SaveChanges:
        mesg = "El fiche ha sido cambiado.\n\nDesea guardar los cambios?"
        title = "Guardar cambios?"
    class TaskBarMenu:
        Exit = "Salir"
        Hide = "Ocultar EventGhost"
        Show = "Mostrar EventGhost"
    class Tree:
        caption = "Configuracion"
class Error:
    FileNotFound = 'El fichero "%s" no pudo ser encontrado.'
    InAction = 'Error en la accion: %s"'
    pluginLoadError = "Se ha producido un error mientras se cargaba el plugin-archivo %s"
    pluginNotActivated = 'El Plugin "%s" no esta activado'
    pluginStartError = "Error iniciando el plugin: %s"
class Exceptions:
    DeviceInitFailed = "No se ha podido iniciar el dispositivo!"
    DeviceNotFound = "El dispositivo no se ha encontrado!"
    DeviceNotReady = "El dispositivo no esta listo!"
    DriverNotFound = "El controlador no se ha encontrado!"
    DriverNotOpen = "No se ha podido abrir el controlador!"
    InitFailed = "Fallo iniciando!"
    PluginNotFound = "Plugin no encontrado!"
    ProgramNotFound = "La aplicacion no ha podido ser encontrada!"
    ProgramNotRunning = "La aplicacion no esta en ejecucion!"
    SerialOpenFailed = "No se puede abrir el puerto serie"
class CheckUpdate:
    ManErrorMesg = "No ha sido posible obtener la informacion necesaria de la pagina de EventGhost.\n\nPor Favor intentelo nuevamente mas tarde."
    ManErrorTitle = "Se ha producido un error mientra se verificaba la actualizacion"
    ManOkMesg = "Su version de EventGhost esta actualizada."
    ManOkTitle = "No existe ninguna version nueva."
    downloadButton = "Visitar la pagina de descarga"
    newVersionMesg = "Una nueve version de EventGhos ha sido liberada.\n\n               Version actual:          %s\n               Ultima version:          %s\n\nDesea descargar la nueva version ?"
    title = "Una nueva version de EventGhost esta disponible..."
    waitMesg = "Por Favor espere mientra EventGhost actualiza la informacion."
class AddActionDialog:
    descriptionLabel = "Descripcion"
    title = "Seleccione una accion para añadir..."
class AddPluginDialog:
    author = "Autor:"
    descriptionBox = "Descripcion"
    externalPlugins = "Equipamiento externo"
    noInfo = "No hay informacion disponible."
    noMultiload = "Este plugin no soporta multiples ejecuciones y ud. tiene al menos una instacion de este plugin en su configuracion."
    noMultiloadTitle = "No son posibles multiples ejecuciones "
    otherPlugins = "Otros"
    programPlugins = "Control de programa"
    remotePlugins = "Receptor remoto"
    title = "Escoja un plugin para añadir..."
    version = "Version:"
class AddActionGroupDialog:
    caption = "Añadir Acciones?"
    message = "EventGhost puede añadir un directorio con todas las acciones para este plugin a su estructura de configuracion. Si es lo que ud. desea hacer, seleccione la ubicacion donde desea añadirlos y presione aceptar.\n\nEn caso contrario presione el boton de Cancelar."
class OptionsDialog:
    CheckUpdate = "Chequear nuevas versiones al iniciar"
    HideOnClose = "Enviar a la barra de sistema al cerrar"
    HideOnStartup = "Ocultar al iniciar"
    LanguageGroup = "Idioma"
    StartGroup = "Al iniciar"
    StartWithWindows = "Ejecutar al iniciar Windows"
    Tab1 = "General"
    Title = "Opciones"
    UseAutoloadFile = "Fichero Autocargado"
    Warning = "El cambio de idioma solo tendra efecto tras reiniciar la aplicacion."
    confirmDelete = "Confirmar borrado el borrado de un elemento de la configuracion."
    limitMemory1 = "Limitar el consumo de memoria mientras esta minimizado a"
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "&Diferenciar caracteres"
    direction = "Direccion"
    down = "&Abajo"
    findButton = "&Buscar siguiente"
    notFoundMesg = '"%s" no pudo ser encontrado.'
    searchLabel = "&Buscar por:"
    searchParameters = "Buscar tambien por los parametros de la accion"
    title = "Buscar"
    up = "&Arriba"
    wholeWordsOnly = "Coincidir &toda la palabra "
class AboutDialog:
    Author = "Autor: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "Acerca de EventGhost"
    Version = "Version: %s (build %s)"
    tabAbout = "Acerca de"
    tabChangelog = "Registro de cambios"
    tabLicense = "Acuerdo de Licencia"
    tabSpecialThanks = "Agradecimientos Especiales"
    tabSystemInfo = "Informacion de Sistema"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Aqui puede encontrar acciones que principalmente controlan el nucleo de EventGhost."
        class AutoRepeat:
            name = "Repetir automaticamente la macro actual"
            description = "Convierte la macro donde se añada este comando en macro que se repite automaticamente."
            seconds = "segundos"
            text1 = "Emprezar la primera repeticion despues de"
            text2 = "un repeticion cada"
            text3 = "Incrementar la repeticon la proxima"
            text4 = "a una repeticion cada"
        class Comment:
            name = "Comentario"
            description = "No realiza ninguna accion, puede ser utilizada para comentar su configuracion."
        class DisableItem:
            name = "Deshabilitar un elemento"
            description = "Deshabilitar un elemento"
            label = "Deshabilitar: %s"
            text1 = "Por favor seleccione el elemento que deberia ser deshabilitado:"
        class EnableExclusive:
            name = "Habilitar en modo exclusivo un directorio/macro"
            description = "Esto habilitara una carpeta o una macro especificada en su configuración, pero también inhabilita el resto de carpetas y las macros que sean parejos en el mismo nivel secundario de la estructura."
            label = "Habilitar exclusivamente:  %s"
            text1 = "Por favor seleccione el directorio/macro que deberia se activado:"
        class EnableItem:
            name = "Habilitar un elemento"
            description = "Habilitar un elemento en la estructura"
            label = "Habilitar: %s"
            text1 = "Por favor seleccione el elemento que deberia ser habilitado:"
        class FlushEvents:
            name = "Limpiar eventos pendientes"
            description = '"Limpiar eventos pendientes" limpia todos los eventos sin procesar que existan actualmente en la cola de procesos.\n\n<p> Es util en el caso de que una macro lleve tiempo procesandose, y existan eventos encolados durando el procedimiento que no deban ser procesados.<p><b>Ejemplo:</b> Se tiene una macro de "inicio de sistema" que consume 90 segundos en procesarse. El usuario final no ve nada hasta que el proyector se enciende , lo cual consume 60s. Es muy probable que dicho usuario presione varias veces el boton del mando que lanza la macro en una columna, causando que el largo procesi se lance una y otra vez. Si se coloca un comando de "limpiar eventos pendientes" al final de la macro, todas las pulsaciones innecesarias  se ignoraran.'
        class JumpIf:
            name = "Saltar si"
            description = "Salta a otra macro, si la evaluacion (python) es valida."
            label1 = "Si %s ir a %s "
            label2 = "Si %s ir a sub %s "
            mesg1 = "Seleccione la macro..."
            mesg2 = "or favor selecione la macro que deberia ser ejecutada, si la condicion es valida."
            text1 = "Si:"
            text2 = "Ir a:"
            text3 = "Volver tras ejecutar"
        class JumpIfLongPress:
            name = "Saltar si se presiona prolongadamente"
            description = "Salta a otra macro, si un boton del mando se mantiene pulsado mas tiempo del especificado."
            label = "Si el boton se presiona %s sec, ir a: %s"
            text1 = "Si el boton se mantiene pulsado mas de"
            text2 = "segundos,"
            text3 = "saltar a:"
            text4 = "Seleccionar la macro de pulsacion prolongada...."
            text5 = "Por favor selccecionar la macro, que sera disparada si el evento es un evento prolongado."
        class NewJumpIf:
            name = "Salta"
            description = "Salta a otra macro, si la condicion especificada se cumple"
            choices = [
                "ultima accion realizada",
                "la ultima accion fue fallida",
                "Siempre",
            ]
            labels = [
                'Si la condicion se cumple saltar a "%s"',
                'Si la condicion no se cumple salatar a "%s"',
                'Saltar a "%s"',
                'Si la condicion se cumple, saltar a "%s" y volver',
                'Si falla, saltar a "%s" y volver',
                'Saltar a "%s" y volver',
            ]
            mesg1 = "Seleccione la macro...."
            mesg2 = "Por favor seleccione la macro que quiera ejecutar, si la condicion se cumple."
            text1 = "Si:"
            text2 = "Saltar a:"
            text3 = "y volver tras ejecutar"
        class PythonCommand:
            name = "Comando de Python"
            description = "Ejecuta una sentencia simple de Python."
            parameterDescription = "Sentencia de Python:"
        class PythonScript:
            name = "Programa de Python"
            description = "Capacidades totales para ejecutar programa de Python."
        class ShowOSD:
            name = "Mostrar Informacion en Pantalla (OSD)"
            description = "Muestra una indicacion en pantalla."
            alignment = "Alineacion:"
            alignmentChoices = [
                "Arriba Izquierda",
                "Arriba derecha",
                "Abajo Izquierda",
                "Abajo derecha",
                "Centro de la pantalla",
                "Abajo centrado",
                "Arriba centrado",
                "Izquierda centrado",
                "Derecha centrado",
            ]
            display = "Mostrar en pantalla:"
            editText = "Texto a mostrar:"
            label = "Mostrar OSD: %s"
            osdColour = "Color OSD:"
            osdFont = "Fuente OSD:"
            outlineFont = "Contorno OSD"
            wait1 = "Ocultar OSD tras"
            wait2 = "segundos (0 = nunca)"
            xOffset = "Posicion horizontal X:"
            yOffset = "Posicion Vertical Y:"
        class StopIf:
            name = "Parar si"
            description = "Para la ejecucion de la macro actual, si la funcion de Python devuelve verdadero."
            label = "Para si %s"
            parameterDescription = "Condicion Python:"
        class StopProcessing:
            name = "Parar de procesar este evento"
            description = "Parar de procesar este evento"
        class TriggerEvent:
            name = "Lanzar el evento"
            description = "Causa que un evento sea generado (opcionalmente despues de un tiempo determinado)."
            labelWithTime = 'Lanzar el evento "%s" despues de  %.2f segundos'
            labelWithoutTime = 'Lanzar el evento "%s"'
            text1 = "El evento generara la cadena:"
            text2 = "Retardo en el disparo del evento:"
            text3 = "segundos.(0 = Lanzar inmediatamente)"
        class Wait:
            name = "Esperar un tiempo"
            description = "Esperar un tiempo"
            label = "Esperar: %s seg"
            seconds = "segundos"
            wait = "Esperar"
    class System:
        name = "Sistema"
        description = "Controla diferentes aspectos de su sistema, como la tarjeta de sonido, tarjeta grafica, encendido, etcetera."
        forced = "Fuerza: %s"
        forcedCB = "Fuerza el cierre de todos los programas"
        class ChangeDisplaySettings:
            name = "Cambia la configuracion de pantalla"
            description = "Cambia la configuracion de pantalla"
            colourDepth = "Profundidad de color:"
            display = "Pantalla:"
            frequency = "Frecuencia:"
            includeAll = "Incluir modos que el monitor podria no soportar."
            label = "Configurar el monitor %d en modo %dx%d@%d Hz"
            resolution = "Resolucion:"
            storeInRegistry = "Almacenar este modo en el registro."
        class ChangeMasterVolumeBy:
            name = "Cambiar volumen maestro"
            description = "Cambia el volumen maestro respecto de valor actual"
            text1 = "Cambiar el volumen maestro por"
            text2 = "por ciento."
        class Execute:
            name = "Inicia una aplicacion"
            description = "Inicia un fichero ejecutable."
            FilePath = "Ruta del ejecutable:"
            Parameters = "Opciones de la linea de comandos:"
            ProcessOptions = (
                "Tiempo Real",
                "Superior a normal",
                "Normal",
                "Menor de normal",
                "Detenido",
            )
            ProcessOptionsDesc = "Prioridad del proceso:"
            WaitCheckbox = "Esperar hasta que la aplicacion haya finalizado antes de proceder"
            WindowOptions = (
                "Normal",
                "Minimizada",
                "Maximizada",
                "Oculta",
            )
            WindowOptionsDesc = "Opciones de ventana:"
            WorkingDir = "Directorio de trabajo:"
            browseExecutableDialogTitle = "Escoja el ejecutable"
            browseWorkingDirDialogTitle = "Escoja el directorio de trabajo"
            label = "Iniciar programa: %s"
        class Hibernate:
            name = "Hibernar el ordenador"
            description = "Esat funcion suspende el sistema, apagando y entrando en modo de hibernacion (S4)."
        class LockWorkstation:
            name = "Bloquear la estacion de trabajo"
            description = "Esta funcion realiza una peticion para bloquear la pantalla de la estacion de trabajo. Bloqueando al estacion de trabajo se protege del acceso no autorizado de la misma. Esta funcion tiene el mismo resultado que si se pulsa Ctrl+Alt+Sup y se hace click sobre bloquear la estacion de trabajo."
        class LogOff:
            name = "Cierra la sesion del usuario actual"
            description = "Para todos los procesos en ejecucion en la sesion actual. Tras lo cual cierra la sesion del usuario."
        class MonitorGroup:
            name = "Pantalla"
            description = "Estas acciones controlan el estado de encendido de los dispositivos de visualizacion."
        class MonitorPowerOff:
            name = "Apaga el monitor"
            description = "Apaga el monitor. Se utilizara el modo mas economico que soporte el dispositivo."
        class MonitorPowerOn:
            name = "Enciende el monitor"
            description = "Enciende el monitor, cuando este en modo de bajo consumo o reposo. Tambien parara el salvapantallas."
        class MonitorStandby:
            name = "Pone el monitor en modo reposo"
            description = "Pone el monitor en modo de bajo consumo."
        class MuteOff:
            name = "Cambia Mute a apagado"
            description = "Cambia Mute a apagado"
        class MuteOn:
            name = "Cambia Mute a encendido"
            description = "Cambia Mute a encendido"
        class OpenDriveTray:
            name = "Abre/Cierra la bandeja"
            description = "Controla la bandeja del lector de CD/DVD"
            driveLabel = "Unidad:"
            labels = [
                "Cambiar la bandeja de la unidad: %s",
                "Expulsar la bandeja de la unidad: %s",
                "Cierra la bandeja de la unidad: %s",
            ]
            options = [
                "Cambiar entre abrir y cerrar la bandeja de la unidad",
                "Solamnte abrir la bandeja",
                "Solamente cerrar la bandeja",
            ]
            optionsLabel = "Escoger accion"
        class PlaySound:
            name = "Reproducir un sonido"
            description = "Reproducir un sonido"
            fileMask = "Wav-Files (*.WAV)|*.wav|All-Files (*.*)|*.*"
            text1 = "Ruta del fichero de sonido:"
            text2 = "Espera a finalizar"
        class PowerDown:
            name = "Apaga el ordenador"
            description = "Cierran el sistema y lo apagan. El sistema debe soportar esta funcionalidad."
        class PowerGroup:
            name = "Administracion de energia"
            description = "Estas acciones suspenden, hibernan, rebotan y apagan el ordenador. ambien pueden bloquear el equipo y cerrar la sesion del usuario actual."
        class Reboot:
            name = "Reinicia el ordenador"
            description = "Apaga el ordenador y reinicia el sistema"
        class RegistryChange:
            name = "Cambia un valor del registro"
            description = "Cambia un valor en el registro de windows"
            actions = (
                "crea o cambia",
                "cambia solamente si existe",
                "borra",
            )
            labels = (
                'Cambia "%s" por %s',
                'Cambia "%s" por %s solamente si existe',
                'Borra "%s"',
            )
        class RegistryGroup:
            name = "Registro"
            description = "Consulta o cambia valores en el registro."
            actionText = "Accion:"
            chooseText = "Escoja la clave del registro:"
            defaultText = "(Por defecto)"
            keyOpenError = "Error abriendo la clave del registro"
            keyText = "Clave:"
            keyText2 = "Clave"
            newValue = "Nuevo valor:"
            noKeyError = "Ninguna clave especificada"
            noNewValueError = "Ningun nuevo valor especificado"
            noSubkeyError = "Ninguna subclave especificada"
            noTypeError = "Ningun tipo especificado"
            noValueNameError = "Ningun valor especificado"
            noValueText = "valor no encontrado"
            oldType = "Tipo actual:"
            oldValue = "Valor actual:"
            typeText = "Tipo:"
            valueChangeError = "Error mientras se modificaba el valor"
            valueName = "Nombre del valor:"
            valueText = "Valor:"
        class RegistryQuery:
            name = "Busca en el registro"
            description = "Busca en el registro y devuelve o compara un valor"
            actions = (
                "Verifica si existe",
                "devuelve un resultado",
                "Compara con",
            )
            labels = (
                'Chequea si "%s" existe',
                'Devuelve "%s" como resultado',
                'Compara "%s" con %s',
            )
        class ResetIdleTimer:
            name = "Reiniciar el temporizador de inactividad"
            description = "Reiniciar el temporizador de inactividad"
        class SetClipboard:
            name = "Copiar una cadena al portapapeles"
            description = "Copia el parametro de cadena en el portapapeles"
            error = "No se puede acceder al portapapeles"
        class SetDisplayPreset:
            name = "Especificar configuracion grafica"
            description = "Especificar Configuracion grafica"
            fields = (
                "Dispositivo",
                "Izquierda",
                "Arriba",
                "Ancho",
                "Altura",
                "Frecuencia",
                "Profundidad de Color",
                "Enlazado",
                "Primario",
                "Marcar",
            )
            query = "Obtener configuracion grafica actual"
        class SetIdleTime:
            name = "Especificar periodo de inactividad"
            description = "Especificar periodo de inactividad"
            label1 = "Esperar"
            label2 = "segundos antes de lanzar un evento de inactividad"
        class SetMasterVolume:
            name = "Cambiar el volumen maestro"
            description = "Cambiar el volumen maestro a un valor absoluto"
            text1 = "Cambiar el volumen maestro a "
            text2 = "porcentaje."
        class SetSystemIdleTimer:
            name = "Activar el temporizador de inactividad del sistema"
            description = "Activar el temporizador de inactividad del sistema"
            choices = [
                "Deshabilitar el temporizador de inactividad del sistema",
                "Habilitar el temporizador de inactividad del sistema",
            ]
            text = "Escoja una opcion:"
        class SetWallpaper:
            name = "Cambiar el fondo de pantalla"
            description = "Cambiar el fondo de pantalla"
            choices = (
                "Centrado",
                "Mosaico",
                "Estirado",
            )
            fileMask = "Todos los fichero graficos |*.jpg;*.bmp;*.gif;*.png|Todos (*.*)|*.*"
            text1 = "Ruta del fichero grafico:"
            text2 = "Alineamiento:"
        class ShowPicture:
            name = "Mostrar una imagen"
            description = "Mostrar una imagen en pantalla."
            allFiles = "Todos los ficheros"
            allImageFiles = "Todos los ficheros graficos"
            display = "Monitor"
            path = "Ruta de la imagen (usar una ruta en blanco para limpiar):"
        class SoundGroup:
            name = "Tarjeta de Sonido"
            description = "Estas acciones controlan la tarjeta de sonido de su ordenador"
        class Standby:
            name = "Ponen el ordenador en modo espera"
            description = "Esta funcion suspende el sistema apagando y entrando en modo suspendido (espera)."
        class StartScreenSaver:
            name = "Inicia el salva pantallas"
            description = "Inicia el salvapantallas configurado actualmente en el sistema."
        class ToggleMute:
            name = "Cambia a Silencio "
            description = "Cambia a silencio"
        class WakeOnLan:
            name = "Encender por red"
            description = "Arranca otro ordenador mediante el envio de un paquete especial de red."
            parameterDescription = "Direccion MAC del adaptador de red del ordenador a iniciar:"
    class Window:
        name = "Ventana"
        description = "Acciones relativas al control de vantana en el escritorio, como encontrar un aventana especifica, moverla, redimensionarla y enviar pulsaciones de teclado a las mismas."
        class BringToFront:
            name = "Traen al frente"
            description = "Traer un ventana especificada a primer plano."
        class Close:
            name = "Cerrar"
            description = "Cerrar una aplicacion windows"
        class FindWindow:
            name = "Buscar una ventana"
            description = 'Buscar un aventana, que posteriormente sera usada como objetivo de futuras acciones de ventana en una macro.\n\n<p>Si una macro no tiene acciones de "Buscar una ventana", todas las acciones de ventana se aplicaran a la ventana en primer plano.<p>En las cajas de edicion se puede utilizar comodines {*} reemplazar cualquier cadena de caracteres o {?} para reeemplazar un caracter.'
            drag1 = "Arrastrame hasta\nuna ventana."
            drag2 = "Ahora mueveme\na una ventana."
            hide_box = "Ocultar EventGhost mientras se arrastra"
            invisible_box = "Buscar tambien elementos no visibles"
            label = "Buscar ventana: %s"
            label2 = "Buscar la ventana en primer plano"
            matchNum1 = "Solamente devolver"
            matchNum2 = "coincidencia"
            onlyFrontmost = "Solamente "
            options = (
                "Programa:",
                "Nombre de la ventana:",
                "Clase de Ventana:",
                "Ventana hija:",
                "Clase hija:",
            )
            refresh_btn = "&Refrescar"
            stopMacro = [
                "Parar la macro si el objetivo no es encontrado",
                "Parar la macro si el objetivo es encontrado",
                "Nunca parar la macro",
            ]
            testButton = "Probar"
            wait1 = "Esperar hasta"
            wait2 = "Segundos a que la ventana aparezca"
        class Maximize:
            name = "Maximizar"
            description = "Maximizar"
        class Minimize:
            name = "Minimizar"
            description = "Minimizar"
        class MoveTo:
            name = "Movimiento absoluto"
            description = "Movimiento absoluto"
            label = "Mover la ventana a %s"
            text1 = "Cambiar la posicion horizontal X a"
            text2 = "pixels"
            text3 = "Cambiar la posicion vertical Y a"
            text4 = "pixels"
        class Resize:
            name = "Redimensionar"
            description = "Redimensiona una ventana a un tamaño dado. "
            label = "Redimensionar ventana a %s, %s"
            text1 = "Cambiar anchura a"
            text2 = "pixels"
            text3 = "Cambiar altura a "
            text4 = "pixels"
        class Restore:
            name = "Restaurar"
            description = "Restaurar"
        class SendKeys:
            name = "Emular pulsaciones de teclado"
            description = "Esta accion emula la pulsacion de teclas con el fin de controlar programas. Unicamente incluye el texto que desees en la casilla de edicion.\n\n<p>\nPara emular teclas especiales, se deben encerrar las palabras clave entre corchetes. Por ejemplo si se desea un cursor arriba se debe escribir\n <b>{Up}</b>. Se pueden combinar multiples palabras clave con el simbolo de sumar para obtener combinaciones como <b>{Shift+Ctrl+F1}</b> or <b>{Ctrl+V}</b>. Las palabras clave no son sensibles a mayusculas\npor lo que se puede utilizar {SHIFT+ctrl+F1} si se prefiere. \n<p>"
            insertButton = "&Insertar"
            specialKeyTool = "Tecals especiales"
            textToType = "Texto a teclear:"
            useAlternativeMethod = "Usar metodo alternativo para emular pulsaciones de teclado"
            class Keys:
                backspace = "Retroceder"
                context = "Menu Contextual"
                delete = "Borrar"
                down = "Abajo"
                end = "Fin"
                enter = "Intro"
                escape = "Escape"
                home = "Inicio"
                insert = "Insertar"
                left = "Izquierda"
                num0 = "0 Teclado Numerico"
                num1 = "1 Teclado Numerico"
                num2 = "2 Teclado Numerico"
                num3 = "3 Teclado Numerico"
                num4 = "4 Teclado Numerico"
                num5 = "5 Teclado Numerico"
                num6 = "6 Teclado Numerico"
                num7 = "7 Teclado Numerico"
                num8 = "8 Teclado Numerico"
                num9 = "9 Teclado Numerico"
                numAdd = "Suma Teclado Numerico"
                numDecimal = "Decimal Teclado Numerico"
                numDivide = "Division Teclado Numerico"
                numMultiply = "Multiplicacion Teclado Numerico"
                numSubtract = "Resta Teclado Numerico"
                pageDown = "Pagina Abajo"
                pageUp = "Pagina Arriba"
                returnKey = "Retorno"
                right = "Derecha"
                space = "Espacio"
                tabulator = "Tabulador"
                up = "Arriba"
                win = "Tecla Windows"
        class SendMessage:
            name = "Enviar mensaje"
            description = "Usa la funcion SendMessage de la API de Windows para enviar a windows un mensaje. Se puede utilizar PostMessage si se desea."
            text1 = "Usar PostMessage en lugar de SendMessage "
        class SetAlwaysOnTop:
            name = "Activar la propiedad siempre encima"
            description = "Activar la propiedad siempre encima"
            actions = (
                "Limpiar siempre encima",
                "Habilitar siempre encima",
                "Cambiar siempre encima",
            )
            radioBox = "Escoja una opcion:"
    class Mouse:
        name = "Raton"
        description = "Permite acciones para controlar el raton y emulacion de eventos del raton"
        class GoDirection:
            name = "Iniciar movimiento del raton en una direccion"
            description = "Iniciar movimiento del raton en una direccion"
            label = "Iniciar movimiento del raton direccion %.2f°"
            text1 = "Empezar moviendo el puntero del raton en direccion"
            text2 = "grados (0-360)"
        class LeftButton:
            name = "Boton izquierdo del raton"
            description = "Boton izquierdo del raton"
        class LeftDoubleClick:
            name = "Doble pulsacion en el boton izquierdo del raton"
            description = "Doble pulsacion en el boton izquierdo del raton"
        class MiddleButton:
            name = "Boton central del raton"
            description = "Boton central del raton"
        class MouseWheel:
            name = "Girar rueda del raton"
            description = "Girar rueda del raton"
            label = "Girar rueda del raton %d intervalos"
            text1 = "Girar rueda del raton por"
            text2 = "intervalos. (valores negativos giran en retroceso)"
        class MoveAbsolute:
            name = "Movimiento absoluto"
            description = "Movimiento absoluto"
            label = "Mover el raton a: %s, y:%s"
            text1 = "Fijar la posicion horizontal X a"
            text2 = "pixels"
            text3 = "Fijar la posicion vertical Y a"
            text4 = "pixels"
        class MoveRelative:
            name = "Movimiento relativo"
            description = "Movimiento relativo"
            label = "Cambiar la posicion a x:%s, y:%s"
            text1 = "Cambiar la posicion horizontal X por"
            text2 = "pixels"
            text3 = "Cambiar la posicion vertical Y por "
            text4 = "pixels"
        class RightButton:
            name = "Boton derecho del raton"
            description = "Boton derecho del raton"
        class RightDoubleClick:
            name = "Doble pulsacion del boton derecho del raton"
            description = "Doble pulsacion del boton derecho del raton"
        class ToggleLeftButton:
            name = "Botón izquierdo de palanca"
            description = "Botón izquierdo de palanca del ratón"
