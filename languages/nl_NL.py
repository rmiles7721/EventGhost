class General:
    apply = "Toepassen"
    autostartItem = "Automatisch Starten"
    browse = "Bladeren"
    cancel = "Annuleren"
    choose = "Kiezen"
    configTree = "Configuratie Boom"
    deleteLinkedItems = "Ten minste 1 element buiten je selectie, verwijst naar een element in je selectie. Als je doorgaat met deze selectie te verwijderen zal het verwijzende element niet goed meer werken.\n\nBen je zeker dat je deze selectie wenst te verwijderen?"
    deleteManyQuestion = "Dit element heeft %s onderliggende elementen.\nBen je zeker dat je ze allemaal wenst te verwijderen?"
    deletePlugin = "Deze invoegtoepassing is in gebruik door acties in je configuratie.\nJe kan het niet verwijderen zolang er acties zijn die deze invoegtoepassing gebruiken."
    deleteQuestion = "Ben je zeker dat je dit element wenst te verwijderen?"
    help = "&Help"
    moreTag = "meer..."
    noOptionsAction = "Deze actie heeft geen configureerbare opties."
    noOptionsPlugin = "Deze invoegtoepassing heeft geen opties om in te stellen."
    ok = "OK"
    pluginLabel = "Invoegtoepassing: %s"
    test = "&Test"
    unnamedEvent = "<onbenoemde gebeurtenis>"
    unnamedFile = "<onbenoemd bestand>"
    unnamedFolder = "<onbenoemde Map>"
    unnamedMacro = "<onbenoemde Makro>"
class MainFrame:
    onlyLogAssigned = "&Log enkel toegewezen en geactiveerde gebeurtenissen."
    class Logger:
        caption = "Log"
        descriptionHeader = "Beschrijving"
        timeHeader = "Tijd"
        welcomeText = "---> Welkom bij EventGhost <---"
    class Menu:
        About = "&Over EventGhost..."
        AddAction = "Actie Toevoegen"
        AddEvent = "Gebeurtenis Toevoegen"
        AddFolder = "Map Toevoegen"
        AddMacro = "Makro Toevoegen"
        AddPlugin = "Invoegtoepassing Toevoegen"
        Apply = "&Wijzigingen Toepassen"
        CheckUpdate = "Controleren op nieuwe versies..."
        ClearLog = "Wis Log"
        Close = "&Sluiten"
        CollapseAll = "Alles &Toeklappen"
        ConfigurationMenu = "&Configuratie"
        Configure = "Configureer Element"
        Copy = "&Kopiëren"
        Cut = "&Knippen"
        Delete = "&Wissen"
        Disabled = "Element Uitschakelen"
        EditMenu = "&Bewerken"
        Execute = "Uitvoeren Element"
        Exit = "&Sluiten"
        ExpandAll = "Alles &Openklappen"
        ExpandOnEvents = "Autom. markeren bij gebeurtenis"
        ExpandTillMacro = "Autom. uitklappen enkel tot Makro"
        Export = "Exporteren..."
        FileMenu = "&Bestand"
        Find = "&Zoeken"
        FindNext = "Zoek &Volgende"
        HelpMenu = "&Help"
        HideShowToolbar = "Werkbalk"
        Import = "Importeer..."
        LogActions = "Log Acties"
        LogMacros = "Log Makros"
        LogTime = "Log Tijd"
        New = "&Nieuw"
        Open = "&Openen..."
        Options = "&Opties..."
        Paste = "&Plakken"
        Redo = "&Opnieuw"
        Rename = "Naam wijzigen"
        Reset = "Reset"
        Save = "&Opslaan"
        SaveAs = "Opslaan &Als..."
        SelectAll = "&Alles Selecteren"
        Undo = "&Ongedaan Maken"
        ViewMenu = "Weergave"
        WebForum = "Ondersteunings Forum"
        WebHomepage = "Thuis Pagina"
        WebWiki = "Wiki"
    class SaveChanges:
        mesg = "Het bestand werd gewijzigd.\n\nWenst u de wijzigingen op te slaan?"
        title = "Wijzigingen opslaan?"
    class TaskBarMenu:
        Exit = "&Sluiten"
        Hide = "Verberg EventGhost"
        Show = "Toon EventGhost"
    class Tree:
        caption = "Configuratie"
class Error:
    FileNotFound = 'Bestand "%s" kon niet worden gevonden.'
    InAction = 'Fout in Actie: "%s"'
    configureError = "Fout gedurende configuratie: %s"
    pluginLoadError = "Fout gedurende laden van invoegtoepassing %s."
    pluginNotActivated = 'Invoegtoepassing "%s" is niet geactiveerd'
    pluginStartError = "Fout tijdens opstarten Invoegtoepassing: %s"
class Exceptions:
    DeviceInitFailed = "Initialisatie Apparaat Mislukt!"
    DeviceNotFound = "Apparaat niet gevonden!"
    DeviceNotReady = "Apparaat niet klaar!"
    DriverNotFound = "Driver niet gevonden!"
    DriverNotOpen = "Driver kon niet worden geopend!"
    InitFailed = "Initialisatie Mislukt!"
    PluginNotFound = "Invoegtoepassing niet gevonden!"
    ProgramNotFound = "Applicatie niet gevonden!"
    ProgramNotRunning = "Applicatie is niet aan het uitvoeren!"
    SerialOpenFailed = "Kan de seriële poort niet openen!"
class CheckUpdate:
    ManErrorMesg = "Het was niet mogelijk de informatie van de EventGhost website te halen.\n\nProbeer later opnieuw a.u.b."
    ManErrorTitle = "Fout tijdens het controleren op nieuwere versies."
    ManOkMesg = "Deze versie van EventGhost is de nieuwste."
    ManOkTitle = "Geen nieuwere versie beschikbaar."
    downloadButton = "Ga naar Download Pagina"
    newVersionMesg = "Een nieuwere versie van EventGhost is beschikbaar.\n\n             Jouw Versie :            %s\n             Laatste Versie :        %s\n\nWens je de download pagina te bezoeken ?"
    title = "Nieuwe EventGhost versie beschikbaar..."
    waitMesg = "Gelieve te wachten terwijl EventGhost de update informatie verzamelt."
class AddActionDialog:
    descriptionLabel = "Beschrijving"
    title = "Selecteer een actie om toe te voegen..."
class AddPluginDialog:
    author = "Auteur:"
    descriptionBox = "Beschrijving"
    externalPlugins = "Externe Invoegtoepassing"
    noInfo = "Geen Info beschikbaar."
    noMultiload = "Deze Invoeg toepassing ondersteunt niet om meerdere malen te worden opgeladen en er is reeds een instantie in je configuratie aanwezig."
    noMultiloadTitle = "Geen meermaals laden mogelijk."
    otherPlugins = "Andere"
    programPlugins = "Programma Besturing"
    remotePlugins = "Afstandsbediening"
    title = "Kies een Invoegtoepassing om toe te voegen..."
    version = "Versie:"
class AddActionGroupDialog:
    caption = "Acties toevoegen?"
    message = "Eventghost kan een Map met alle acties voor deze Invoegtoepassing in uw configuratie toevoegen. Indien je dat wenst, selecteer eerst de lokatie waar het moet worden toegevoegd en druk dan op OK.\n\nIndien niet, druk op Cancel."
class OptionsDialog:
    CheckUpdate = "Controleer op nieuwere versies bij het opstarten."
    HideOnClose = "Zend naar systeemlade bij het afsluiten."
    HideOnStartup = "Verbergen bij het opstarten."
    LanguageGroup = "Taal"
    StartGroup = "Bij Start"
    StartWithWindows = "Opstarten als Windows start."
    Tab1 = "Algemeen"
    Title = "Opties"
    UseAutoloadFile = "Bestand vanzelf laden"
    Warning = "Taal veranderingen worden pas zichtbaar na een herstart van de applicatie."
    confirmDelete = "Bevestig verwijderen van de boom elementen."
    limitMemory1 = "Bespaar geheugenverbruik tijdens minimaliseren."
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "&Hoofdlettergevoelig"
    direction = "Richting"
    down = "&Neerwaarts"
    findButton = "&Zoek Volgende"
    notFoundMesg = '"%s" kon niet worden gevonden.'
    searchLabel = "Zoek:"
    searchParameters = "Zoek ook in actie parameters"
    title = "Zoeken"
    up = "&Opwaarts"
    wholeWordsOnly = "Enkel op het volledige woord zoeken"
class AboutDialog:
    Author = "Auteur: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "Over EventGhost"
    Version = "Versie: %s (compilatie %s)"
    tabAbout = "Over"
    tabChangelog = "Versie wijzigingen"
    tabLicense = "Licentie Overeenkomst"
    tabSpecialThanks = "Speciale Dank"
    tabSystemInfo = "Systeem Informatie"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Hier vind je acties die hoofdzakelijk de kernfunctionaliteit van EventGhost controleren."
        class AutoRepeat:
            name = "Herhaal vanzelf huidige macro"
            description = "Verandert de makro waar dit commando wordt toegevoegd in een zelf herhalende macro."
            seconds = "seconden"
            text1 = "Eerste herhaling starten na"
            text2 = "met één herhaling elke"
            text3 = "verhoog de herhaling de volgende"
            text4 = "tot één herhaling elke"
        class Comment:
            name = "Opmerking"
            description = "Gewoon een doe-niets actie die kan gebruikt worden om een opmerking in uw configuratie toe te voegen."
        class DisableItem:
            name = "Schakel een element uit"
            description = "Schakel een element uit"
            label = "Uitschakelen: %s"
            text1 = "Selecteer het uit te schakelen element:"
        class EnableExclusive:
            name = "Schakel exclusief een element aan"
            description = "Dit schakelt een specifieke map of makro in uw configuratie aan, maar schakelt ook alle andere broer/zuster mappen en makros uit, die in dezelfde hoogte in de boom hangen."
            label = "Schakel exclusief aan: %s"
            text1 = "Selecteer het exclusief aan te schakelen element:"
        class EnableItem:
            name = "Schakel een element aan"
            description = "Schakel een element aan"
            label = "Schakel aan: %s"
            text1 = "Selecteer het aan te schakelen element:"
        class FlushEvents:
            name = "Wis uitstaande gebeurtenissen"
            description = 'De "Wis Uitstaande Gebeurtenissen" wist alle onverwerkte gebeurtenissen die momenteel in de wachtrij om te verwerken zitten.\n\n<p>Het is nuttig in het geval een makro een lange uitvoeringsduur heeft en er ondertussen gebeurtenissen in de wachtrij zitten die niet meer verwerkt hoeven te worden.<p><b>Voorbeeld:</b> U heeft een lange "Start Systeem" makro die 90 seconden duurt om te verwerken. De gebruiker zal niets merken tot de projector oplicht, welke 60 seconden duurt. Het is te verwachten dat de gebruiker verschillende keren de afstandsbedieningsknop gebruikt die dan deze makro verschillende keren probeert uit te voeren en dus de lange wachttijd opnieuw teweeg brengt. Als je een "Wis Uitstaande Gebeurtenissen" makro aan het einde toevoegt, zullen de afstandsbedieningsknopdrukken die te veel zijn, verworpen worden.'
        class JumpIf:
            name = "Spring als"
            description = "Springt naar een andere makro, als de gespecifieerde python-evaluatie waar is."
            label1 = "Als %s ga naar %s"
            label2 = "Als %s ga langs %s"
            mesg1 = "Selecteer de makro..."
            mesg2 = "Gelieve de makro te selecteren die moet worden uitgevoerd indien de conditie waar is."
            text1 = "Als:"
            text2 = "Ga Naar:"
            text3 = "Keer terug na uitvoering"
        class JumpIfLongPress:
            name = "Spring als langdurig gedrukt"
            description = "Springt naar een andere makro, als de knop op de afstandsbediening langer dan de geconfigureerde tijd werd ingedrukt."
            label = "Als de knop %s seconden werd ingedrukt, ga naar: %s"
            text1 = "Als de knop langer werd ingedrukt dan"
            text2 = "seconden,"
            text3 = "spring naar:"
            text4 = "Selecteer de lange druk makro..."
            text5 = "Gelieve de makro te selecteren, die moet worden uitgevoerd als de gebeurtenis een lange gebeurtenis is."
        class NewJumpIf:
            name = "Spring"
            description = "Spring naar een andere makro, als de opgegeven conditie vervuld is."
            choices = [
                "laatste actie succesvol was ",
                "laatste actie onsuccesvol was",
                "altijd",
            ]
            labels = [
                'Indien succesvol spring naar "%s"',
                'Indien onsuccesvol spring naar "%s"',
                'Spring naar "%s"',
                'Indien succesvol spring naar "%s" en keer terug',
                'Indien onsuccesvol spring naar "%s" en keer terug',
                'Spring naar "%s" en keer terug',
            ]
            mesg1 = "Selecteer de makro..."
            mesg2 = "Gelieve de makro te selecteren die moet worden uitgevoerd als de conditie is vervuld."
            text1 = "Als:"
            text2 = "Spring Naar:"
            text3 = "en keer terug na uitvoering."
        class PythonCommand:
            name = "Python Opdracht"
            description = "Voert één Python opdracht uit."
            parameterDescription = "Python Opdracht:"
        class PythonScript:
            name = "Python Script"
            description = "Voert volledig functionerend Python script uit."
        class ShowOSD:
            name = "Toon OSD"
            description = "Toont een eenvoudige tekst op het scherm"
            alignment = "Uitlijning:"
            alignmentChoices = [
                "Boven Links",
                "Boven Rechts",
                "Onder Links",
                "Onder Rechts",
                "Scherm Centrum",
                "Onderaan Centrum",
                "Boven Centrum",
                "Links Centrum",
                "Rechts Centrum",
            ]
            display = "Toont op scherm:"
            editText = "Te tonen Tekst :"
            label = "Toon OSD: %s"
            osdColour = "Tekst kleur:"
            osdFont = "Tekst Lettertype:"
            outlineFont = "omlijn OSD:"
            skin = "Gebruik 'Skin'"
            wait1 = "Verberg OSD na"
            wait2 = "seconden (0 = nooit)"
            xOffset = "Horizontale verschuiving X: "
            yOffset = "Verticale verschuiving Y: "
        class StopIf:
            name = "Stop als"
            description = "Stopt een makro uit te voeren, als de opgegeven Python-evaluatie waar is."
            label = "Stop als %s"
            parameterDescription = "Python conditie:"
        class StopProcessing:
            name = "Stop deze gebeurtenis te verwerken"
            description = "Na deze actie zal EventGhost niet langer zoeken naar makros die met deze momenteel uit aan het voeren gebeurtenis overeenkomen."
        class TriggerEvent:
            name = "Genereer Gebeurtenis"
            description = "Zorgt er voor dat een gebeurtenis wordt gegenereerd (optioneel na enige tijd)"
            labelWithTime = 'Genereer gebeurtenis "%s" na %.2f seconden'
            labelWithoutTime = 'Genereer gebeurtenis "%s"'
            text1 = "Genereer Gebeurtenis string :"
            text2 = "Vertraag de generatie met:"
            text3 = "seconden. (0 = onmiddelijk)"
        class Wait:
            name = "Wacht enige tijd"
            description = "Wacht enige tijd"
            label = "Wacht: %s sec"
            seconds = "seconden"
            wait = "Wacht"
    class System:
        name = "Systeem"
        description = "Controleert verschillende aspecten van je systeem, zoals geluidskaart, grafische kaart, voedingsbeheer, etc."
        forced = "Geforceerd: %s"
        forcedCB = "Geforceerd sluiten van alle programmas"
        class ChangeDisplaySettings:
            name = "Verander Scherm Instellingen"
            description = "Verander Scherm Instellingen"
            colourDepth = "Kleur Diepte:"
            display = "Scherm:"
            frequency = "Frequentie:"
            includeAll = "Voeg schermconfiguraties die deze Monitor niet ondersteunt ook toe."
            label = "Configureer Scherm%d in configuratie %dx%d@%d Hz"
            resolution = "Resolutie:"
            storeInRegistry = "Sla configuratie in Windows Register op."
        class ChangeMasterVolumeBy:
            name = "Verander Hoofd Volume"
            description = "Verandert hoofdvolume relatief t.o.v. huidige waarde."
            text1 = "Verandert hoofdvolume met"
            text2 = "percent."
        class Execute:
            name = "Start Toepassing"
            description = "Start een *.exe bestand"
            FilePath = "Bestandspad naar *.exe:"
            Parameters = "Commando lijn opties:"
            ProcessOptions = (
                "Ware tijd",
                "Boven normaal",
                "Normaal",
                "onder normaal",
                "inactief",
            )
            ProcessOptionsDesc = "Process prioriteit:"
            WaitCheckbox = "Wachten tot toepassing is beëindigt alvorens verder te gaan."
            WindowOptions = (
                "Normaal",
                "Geminimaliseerd",
                "Gemaximaliseerd",
                "Verborgen",
            )
            WindowOptionsDesc = "Scherm opties:"
            WorkingDir = "Werkpad:"
            browseExecutableDialogTitle = "Kies de *.exe "
            browseWorkingDirDialogTitle = "Kies het werkpad."
            label = "Start Toepassing: %s"
        class Hibernate:
            name = "Hibernate Computer "
            description = "Deze functie zorgt ervoor dat het systeem in (hibernate) sluimerstand (S4) gaat. \n\nHibernate zorgt ervoor dat je de computer kan afsluiten en hem vervolgens terug kan inschakelen, waarna hij terug zal schakelen naar de toestand wanneer je hem hebt uitgeschakeld (alle programma's,... zullen geladen zijn). Het opstart proces zal ook sneller verlopen (bij traag opstartende computers)."
        class LockWorkstation:
            name = "Vergrendel Werkstation"
            description = "Deze functie zend een verzoek om het werkstation's scherm te vergrendelen. Een Werkstation vergrendelen verhindert ongeauthoriseerd gebruik. Deze functie heeft dezelfde werking als Crtl+Alt+Del drukken en vervolgens op vergrendel werkstation te klikken."
        class LogOff:
            name = "Afmelden huidige gebruiker"
            description = "Sluit alle lopende processen in de huidige aangemelde sessie. Daarna meldt het de gebruiker af."
        class MonitorGroup:
            name = "Scherm"
            description = "Deze acties controleren het stroomgebruik van het computerscherm."
        class MonitorPowerOff:
            name = "Zet het scherm uit"
            description = "Zet het scherm in de uit toestand. Dit is de meest stroomverbruik sparende configuratie die het scherm ondersteund."
        class MonitorPowerOn:
            name = "Zet het scherm aan"
            description = "Zet het scherm aan, als het in lage stroomverbruik of uit toestand is. Zal ook een uitvoerende screensaver stoppen met uitvoeren."
        class MonitorStandby:
            name = "Zet het scherm in spaarstand"
            description = "Zet het scherm in een lage stroomverbruik toestand."
        class MuteOff:
            name = "Zet Mute Uit"
            description = "Zet Mute Uit"
        class MuteOn:
            name = "Zet Mute Aan"
            description = "Zet Mute Aan"
        class OpenDriveTray:
            name = "Openen/Sluiten disk lade"
            description = "Bestuurt de disk lade van de CD/DVD-ROM speler."
            driveLabel = "Disk:"
            labels = [
                "Schakel disk lade om: %s",
                "Open disk lade",
                "Sluit disk lade",
            ]
            options = [
                "Schakel tussen openen en sluiten van de disk lade",
                "Enkel openen disk lade",
                "Enkel sluiten disk lade",
            ]
            optionsLabel = "Kies actie"
        class PlaySound:
            name = "Speel Geluid af"
            description = "Speel Geluid af"
            fileMask = "Wav-Bestanden (*.WAV)|*.wav|Alle-Bestanden (*.*)|*.*"
            text1 = "Pad naar geuidsbestand:"
            text2 = "Wacht tot beëindigt"
        class PowerDown:
            name = "Sluit computer af"
            description = "Sluit het systeem af en schakel de stroom uit. Het systeem moet de stroom-uit functie ondersteunen."
        class PowerGroup:
            name = "Stroomverbruik Beheer"
            description = "Deze acties zijn om de computer te onderbreken, slapen, herstarten en uit te schakelen. Je kan ook het werkstation vergrendelen en de gebruiker afmelden."
        class Reboot:
            name = "Herstart Computer"
            description = "Sluit systeem af en herstart de computer."
        class RegistryChange:
            name = "Verander Register Waarde"
            description = "Wijzigt een waarde in het Windows Register."
            actions = (
                "creëer of wijzig",
                "wijzig indien bestaand",
                "verwijder",
            )
            labels = (
                'Wijzig "%s" in %s',
                'Wijzig "%s" in %s indien bestaand',
                'Verwijder "%s"',
            )
        class RegistryGroup:
            name = "Register"
            description = "Bevraagt of wijzigt waarden in het Windows Register"
            actionText = "Actie:"
            chooseText = "Kies Register sleutel:"
            defaultText = "(Standaard)"
            keyOpenError = "Fout bij openen register sleutel"
            keyText = "Sleutel:"
            keyText2 = "Sleutel"
            newValue = "Nieuwe waarde:"
            noKeyError = "Geen sleutel opgegeven"
            noNewValueError = "Geen nieuwe waarde opgegeven"
            noSubkeyError = "Geen ondersleutel opgegeven"
            noTypeError = "Geen type opgegeven"
            noValueNameError = "Geen waarde naam opgegeven"
            noValueText = "Waarde niet gevonden"
            oldType = "Huidig Type:"
            oldValue = "Huidige Waarde:"
            typeText = "Type:"
            valueChangeError = "Fout bij wijzigen waarde"
            valueName = "Waarde naam:"
            valueText = "Waarde:"
        class RegistryQuery:
            name = "Bevraag Register"
            description = "Zoekt in het Windows register en levert of vergelijkt de waarde"
            actions = (
                "verifieer bestaan",
                "terug als uitkomst",
                "vergelijk met",
            )
            labels = (
                'Verifieer of "%s" bestaat',
                'Lever "%s" als uitkomst',
                'Vergelijk "%s" met %s',
            )
        class ResetIdleTimer:
            name = "Initialiseer inactieve Timer"
            description = "Initialiseer inactieve Timer"
        class SetClipboard:
            name = "Kopieer string naar klipbord"
            description = "Kopieert een string parameter naar het systeem klipbord."
            error = "Kan het klipbord niet openen."
        class SetDisplayPreset:
            name = "Configureer Scherm standaard instellingen"
            description = "Configureer Scherm standaard instellingen"
            fields = (
                "Toestel",
                "Links",
                "Boven",
                "Breedte",
                "Hoogte",
                "Frequentie",
                "Kleur Diepte",
                "Aangesloten",
                "Primair",
                "Vlaggen",
            )
            query = "Bevraag huidige systeem instellingen"
        class SetIdleTime:
            name = "Configureer inactieve tijd"
            description = "Configureer inactieve tijd. \nDit stelt de tijd in alvorens de inactive gebeurtenis (Idle) wordt gegenereerd."
            label1 = "Wacht"
            label2 = "seconden voor genereren van de inactieve gebeurtenis (Idle)."
        class SetMasterVolume:
            name = "Zet Hoofd Volume"
            description = "Configureer het hoofd volume met een absolute waarde."
            text1 = "Zet hoofd volume op"
            text2 = "percent."
        class SetSystemIdleTimer:
            name = "Configureer Systeem Inactieve timer"
            description = "Configureer Systeem Inactieve timer"
            choices = [
                "Schakel Systeem Inactive Timer uit",
                "Schakel Systeem Inactive Timer aan",
            ]
            text = "Kies optie:"
        class SetWallpaper:
            name = "Verander behangpapier"
            description = "Verander behangpapier"
            choices = (
                "Gecentreerd",
                "Overlappend",
                "Uitgerokken",
            )
            fileMask = "Alle Fotos|*.jpg;*.bmp;*.gif;*.png|Alle Bestanden (*.*)|*.*"
            text1 = "pad naar Foto bestand:"
            text2 = "Uitlijning:"
        class ShowPicture:
            name = "Toon Foto"
            description = "Toont een foto op het scherm."
            allFiles = "Alle Bestanden"
            allImageFiles = "Alle Fotos"
            display = "Scherm"
            path = "Pad naar foto (gebruik leeg pad om te wissen):"
        class SoundGroup:
            name = "Geluidskaart"
            description = "Deze acties controleren de Geluidskaart van je computer."
        class Standby:
            name = "Slaapstand"
            description = "Deze functie zet de computer uit, onderbreekt de stroom en gaat in een slaapstand. (Stand-By)"
        class StartScreenSaver:
            name = "Start de Windows schermbeveiliging"
            description = "Start de momenteel in Windows ingestelde schermbeveiliging."
        class ToggleMute:
            name = "Toggel Mute"
            description = "Toggel Mute"
        class WakeOnLan:
            name = "Wake on LAN"
            description = "Ontwaakt een andere computer door een speciaal netwerk pakket te verzenden."
            parameterDescription = "Te ontwaken Ethernet adapter MAC adres:"
    class Window:
        name = "Venster"
        description = "Acties gerelateerd aan het controleren van vensters op de desktop, zoals zoeken van specifieke vensters, verplaatsen, grootte veranderen en toetsen zenden naar vensters."
        class BringToFront:
            name = "Naar voorgrond brengen"
            description = "Naar de voorgrond brengen van een specifiek venster"
        class Close:
            name = "Sluiten"
            description = "Sluit een windows toepassing."
        class FindWindow:
            name = "Vind een venster"
            description = 'Zoekt een venster dat later als doel wordt gebruikt in daaropvolgende acties in de makro.\n\n<p>Als een makro geen "Vind Venster" actie bevat, zullen alle acties op het venster in de voorgrond worden toegepast.<p>In de invoervelden gebruik de accolade wildcard {*} om gelijk welke string volgorde en de {?} om een enkele letter te vinden.'
            drag1 = "Sleep me naar\neen venster"
            drag2 = "En Sleep me nu\nnaar een venster"
            hide_box = "Verberg EventGhost gedurende het slepen"
            invisible_box = "Zoek ook onzichtbare elementen"
            label = "Zoek Venster: %s"
            label2 = "Zoek bovenste venster"
            matchNum1 = "Enkel terugkeren"
            matchNum2 = "'de overeenkomst"
            onlyFrontmost = "Enkel overeenkomst bovenste venster "
            options = (
                "Toepassing:",
                "Venster Naam:",
                "Venster Klasse:",
                "Kind Naam:",
                "Kind Klasse:",
            )
            refresh_btn = "&Ververs"
            stopMacro = [
                "Stop de makro als het doel niet is gevonden",
                "Stop de makro als het doel is gevonden",
                "Nooit makro stoppen",
            ]
            testButton = "Testen"
            wait1 = "Wacht "
            wait2 = "seconden om het venster te laten verschijnen"
        class Maximize:
            name = "Maximaliseer"
            description = "Maximaliseer"
        class Minimize:
            name = "Minimaliseer"
            description = "Minimaliseer"
        class MoveTo:
            name = "Verplaats Absoluut"
            description = "Verplaats Absoluut"
            label = "Verplaats venster naar %s"
            text1 = "Zet horizontale positie X op"
            text2 = "pixels"
            text3 = "Zet verticale positie Y op"
            text4 = "pixels"
        class Resize:
            name = "Formaat"
            description = "Pas het Formaat van het venster aan tot de gewenste grootte."
            label = "Formaat Venster %s, %s"
            text1 = "Zet Breedte op"
            text2 = "pixels"
            text3 = "Zet hoogte op"
            text4 = "pixels"
        class Restore:
            name = "Herstel"
            description = "Herstel"
        class SendKeys:
            name = "Simuleer Toetsen"
            description = "Deze actie simuleert de toetsen van het toetsenbord om andere programmas te besturen. Typ gewoon de tekst die je wil in de edit box.\n\n<p>\nOm speciale toetsen te simuleren, moet je het sleutelwoord in accolades omsluiten.\nVb. Als je een pijltje naar boven toets wenst, schrijf je <b>{Up}</b>. Je kan ook meerdere sleutelwoorden combineren met het plus teken om toetscombinaties te verkrijgen zoals <b>{Shift+Ctrl+F1}</b> of <b>{Ctrl+V}</b>. De sleutelwoorden zijn niet hoofdlettergevoelig, dus je kan ook {SHIFT+ctrl+F1} schrijven indien gewenst.\n<p>"
            insertButton = "&Invoegen"
            specialKeyTool = "Speciale toets"
            textToType = "Tekst te typen:"
            useAlternativeMethod = "Gebruik alternative methode om toetsen te emuleren."
        class SendMessage:
            name = "Zend Bericht"
            description = "Gebruikt de Windows-API SendMessage functie om een venster een specifiek bericht te zenden. Kan ook de PostMessage functie gebruiken indien gewenst."
            text1 = "Gebruik de PostMessage i.p.v. de SendMessage functie."
        class SetAlwaysOnTop:
            name = "Zet de 'Altijd bovenaan' eigenschap aan"
            description = "Zet de 'Altijd bovenaan' eigenschap aan"
            actions = (
                "Wis altijd bovenaan",
                "Zet altijd bovenaan",
                "Toggel altijd bovenaan",
            )
            radioBox = "Kies actie:"
    class Mouse:
        name = "Muis"
        description = "Bevat de acties om de muis wijzer te besturen en om muis gebeurtenissen te emuleren."
        class GoDirection:
            name = "Start muisbeweging in een richting"
            description = "Start muisbeweging in een richting"
            label = "Start muisbeweging in richting van %.2f°"
            text1 = "Start muisbeweging in richting van"
            text2 = "graden. (0-360)"
        class LeftButton:
            name = "Linker muis knop"
            description = "Linker muis knop"
        class LeftDoubleClick:
            name = "Linker muis knop dubbelklik"
            description = "Linker muis knop dubbelklik"
        class MiddleButton:
            name = "Middenste muis knop"
            description = "Middenste muis knop"
        class MouseWheel:
            name = "Draai Muiswiel"
            description = "Draai Muiswiel"
            label = "Draai Muiswiel %d klikken"
            text1 = "Draai Muiswiel met"
            text2 = "klikken. (Negatief draait neerwaarts)"
        class MoveAbsolute:
            name = "Beweeg Absoluut"
            description = "Beweeg Absoluut"
            label = "Beweeg muis naar x:%s, y:%s"
            text1 = "Zet horizontale positie x op"
            text2 = "pixels"
            text3 = "Zet verticale positie y op"
            text4 = "pixels"
        class MoveRelative:
            name = "Beweeg Relatief"
            description = "Beweeg Relatief"
            label = "Verander muis positie met x:%s, y:%s"
            text1 = "Verander horizontale positie x met"
            text2 = "pixels"
            text3 = "Verander verticale positie y met"
            text4 = "pixels"
        class RightButton:
            name = "Rechter muis knop"
            description = "Rechter muis knop"
        class RightDoubleClick:
            name = "Rechter muis knop dubbelklik"
            description = "Rechter muis knop dubbelklik"
        class ToggleLeftButton:
            name = "Toggel linker muis knop"
            description = "Toggel linker muis knop"
    class SoundMixerEx:
        name = "Sound Mixer Ex"
        description = "Deze invoegtoepassing laat toe om bijna elke instelling die beschikbaar is op je geluidskaart in te stellen.\n\n<p>Werkt momenteel niet onder Windows Vista.</p>"
        class SetSoundFader:
            name = "Verander geluids demper/schuifknop"
            description = "Veranderen naar een selecteerbare geluids demper/schuifknop"
        class SetSoundSwitch:
            name = "Verander geluids schakelaar"
            description = "Veranderen naar een selecteerbare geluids schakelaar."
    class Speech:
        name = "Spraak"
        description = "Gebruikt de Tekst-naar-Spraak service van de Microsoft Speech API (SAPI)"
        class TextToSpeech:
            name = "Tekst naar Spraak"
            description = "Gebruikt de Microsoft Speech API (SAPI) om een tekst te spreken."
            buttonInsertDate = "Invoegen Datum"
            buttonInsertTime = "Invoegen Tijd"
            errorCreate = "Kan het stem object niet creëren."
            errorNoVoice = "Stem met naam %s is niet beschikbaar"
            fast = "Snel"
            label = "Spreek: %s"
            labelRate = "Snelheid:"
            labelVoice = "Stem:"
            labelVolume = "Geluidssterkte:"
            loud = "Luid"
            normal = "Normaal"
            silent = "Stil"
            slow = "Traag"
            textBoxLabel = "Tekst"
            voiceProperties = "Stem eigenschappen"
    class USB_UIRT:
        name = "USB-UIRT"
        description = 'Hardware Invoegtoepassing voor de <a href="http://www.usbuirt.com/">USB-UIRT</a> transceiver.\n\n<p><a href="http://www.usbuirt.com/"><p><center><img src="picture.jpg" alt="USB-UIRT" /></a></center>'
        blinkRx = "LED Licht op bij ontvangst IR"
        blinkTx = "LED Licht op bij verzenden IR"
        irReception = "IR ontvangst"
        legacyCodes = "Genereer 'legacy' UIRT2-compatibele gebeurtenissen"
        notFound = "<niet gevonden>"
        redIndicator = "Rood indicatie LED in werking"
        stopCodes = "Geef korte herhaal kodes door als langer durende gebeurtenissen"
        uuFirmDate = "Firmware Datum:"
        uuFirmVersion = "Firmware Versie:"
        uuInfo = "USB-UIRT Informatie"
        uuProtocol = "Protokol Versie:"
        class TransmitIR:
            name = "Verzend IR"
            description = "Verzend een IR kode via de USB-UIRT hardware."
            infinite = "Oneindig"
            irCode = "IR Kode:"
            learnButton = "Leer een IR Kode..."
            repeatCount = "Herhalings teller:"
            wait1 = "Wacht:"
            wait2 = "ms van IR inactiviteit alvorens te verzenden"
            zone = "Zone:"
            zoneChoices = (
                "Alle",
                "Ext. Jack R-Pin",
                "Ext. Jack L-Pin",
                "Interne Zender",
            )
            class LearnDialog:
                acceptBurstButton = "Accepteer 'Burst'"
                forceRaw = "Forceer RAW-Mode leren"
                frequency = "Frequentie"
                helpText = "1. Richt afstandsbediening direct naar USB-UIRT ongeveer 20cm van de USB-UIRT voorkant.\n\n2. DRUK en BLIJF INGEDRUKT HOUDEN de gewenste knop op je afstandsbediening totdat het leren volledig gedaan is."
                progress = "Leer voortgang"
                signalQuality = "Signaal"
                title = "Leer IR Kode"
    class WMPlayer:
        name = "Windows Media Player"
        description = 'Voegt Acties toe om de <a href="http://www.microsoft.com/windows/windowsmedia/">Windows Media Player</a> te besturen.'
        class Exit:
            name = "Exit"
            description = "Sluit Windows Media Player."
        class FastForward:
            name = "Fast Forward"
            description = "Snel Vooruit Spoelen."
        class FastRewind:
            name = "Rewind"
            description = "Snel Achteruit Spoelen."
        class Fullscreen:
            name = "Fullscreen"
            description = "Wisselt tussen volledig scherm en normaal venster."
        class Library:
            name = "Library"
            description = 'Wisselt naar het "Library" venster.'
        class NextTrack:
            name = "Next Track"
            description = "Simuleert een druk op de 'volgende nummer' knop."
        class NowPlaying:
            name = "Now Playing"
            description = 'Wisselt naar het "Now Playing" venster.'
        class PreviousTrack:
            name = "Previous Track"
            description = "Simuleert een druk op de 'vorige nummer' knop."
        class Stop:
            name = "Stop"
            description = "Simuleert een druk op de 'stop' knop."
        class ToggleMute:
            name = "Toggle Mute"
            description = "Simuleert een druk op de 'Geluid Dempen' knop."
        class TogglePlay:
            name = "Toggle Play"
            description = "Simuleert een druk op de 'play / pauze' knop."
        class ToggleRepeat:
            name = "Toggle Repeat"
            description = "Toggelt 'Herhaal'."
        class ToggleShuffle:
            name = "Toggle Shuffle"
            description = "Toggelt 'Willekeurige Volgorde'."
        class VolumeDown:
            name = "Volume Down"
            description = "Verlaagt het WMPlayer volume met 5%."
        class VolumeUp:
            name = "Volume Up"
            description = "Verhoogt het WMPlayer volume met 5%."
