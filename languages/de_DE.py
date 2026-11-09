class General:
    apply = "Ü&bernehmen"
    autostartItem = "Autostart"
    browse = "Suchen..."
    cancel = "Abbrechen"
    choose = "Auswählen"
    configTree = "Konfigurations-Baum"
    deleteLinkedItems = "Wenigstens ein Element außerhalb der momentanen Selektion verweist auf ein Element innerhalb der zu löschenden Selektion. Wenn sie diese Selektion löschen, wird das verweisende Element nicht mehr richtig funktionieren.\n\nSind sie sicher, dass sie die Selektion löschen wollen?"
    deleteManyQuestion = "Dieses Element hat %s Unterelemente.\n\nSollen wirklich alle gelöscht werden?"
    deletePlugin = "Dieses Plugin wird von Befehlen in ihrer aktuellen Konfiguration benutzt.\n\nSie können es erst entfernen, wenn alle Befehle die dieses Plugin benutzen\nvorher ebenfalls entfernt wurden."
    deleteQuestion = "Soll dieses Element wirklich gelöscht werden?"
    help = "&Hilfe"
    moreTag = "mehr..."
    no = "&Nein"
    noOptionsAction = "Diese Aktion hat keine einstellbaren Optionen."
    noOptionsPlugin = "Dieses Plugin hat keine einstellbaren Optionen."
    ok = "Ok"
    pluginLabel = "Plugin: %s"
    settingsActionCaption = "Befehls-Element Einstellungen"
    settingsEventCaption = "Ereignis-Element Einstellungen"
    settingsPluginCaption = "Plugin-Element Einstellungen"
    test = "&Test"
    unnamedEvent = "<Unbenanntes Ereignis>"
    unnamedFile = "<Unbenannte Datei>"
    unnamedFolder = "<Unbenannter Ordner>"
    unnamedMacro = "<Unbenanntes Makro>"
    yes = "&Ja"
class MainFrame:
    onlyLogAssigned = "Nur &zugewiesene und aktivierte Ereignisse aufzeichnen"
    onlyLogAssignedToolTip = "Wenn markiert, zeigt das Log nur noch Ereignisse an, die in der momentanen\nKonstellation der Konfiguration ein Makro ausführen werden. Deshalb sollte diese\nOption *nicht* aktiviert werden, wenn man neue Ereignisse zuweisen will."
    class Logger:
        caption = "Log"
        welcomeText = "---> Willkommen beim EventGhost <---"
    class Menu:
        About = "&Über EventGhost..."
        AddAction = "&Befehl hinzufügen"
        AddEvent = "&Ereignis hinzufügen"
        AddFolder = "&Ordner hinzufügen"
        AddMacro = "&Makro hinzufügen"
        AddPlugin = "&Plugin hinzufügen"
        Apply = "Änderungen &anwenden"
        CheckUpdate = "Auf neuere Version prüfen..."
        ClearLog = "Log löschen"
        Close = "S&chließen"
        CollapseAll = "Alle einklappen"
        ConfigurationMenu = "&Konfiguration"
        Configure = "Element &konfigurieren..."
        Copy = "&Kopieren"
        Cut = "&Ausschneiden"
        Delete = "&Löschen"
        Disabled = "Element &deaktivieren"
        EditMenu = "&Bearbeiten"
        Execute = "Element &ausführen"
        Exit = "&Beenden"
        ExpandAll = "Alle ausklappen"
        ExpandOnEvents = "Selektiere Elemente bei Ausführung"
        Export = "Exportieren..."
        FileMenu = "&Datei"
        Find = "S&uchen..."
        FindNext = "&Weitersuchen"
        HelpContents = "&Hilfethemen"
        HelpMenu = "&Hilfe"
        HideShowToolbar = "Symbolleiste"
        Import = "Importieren..."
        IndentLog = "Log einrücken"
        LogActions = "Auch Befehle aufzeichnen"
        LogMacros = "Auch Makros aufzeichnen"
        LogTime = "Auch Zeiten aufzeichnen"
        New = "&Neu"
        Open = "Ö&ffnen..."
        Options = "&Einstellungen..."
        Paste = "E&infügen"
        PythonShell = "Python Shell"
        Redo = "&Wiederholen"
        Rename = "Element &umbenennen"
        Reset = "Zurücksetzen"
        Save = "&Speichern"
        SaveAs = "Speichern &unter..."
        SelectAll = "&Alles markieren"
        Undo = "&Rückgängig"
        ViewMenu = "&Ansicht"
        WebForum = "Forum"
        WebHomepage = "Homepage"
        WebWiki = "Wiki"
    class Messages:
        cantAddAction = "Sie können kein Befehls-Element an dieser Stelle hinzufügen.\n\nBitte selektieren sie ein Makro-Element oder ein Element innerhalb eines Makros um ein Befehls-Element hinzuzufügen."
        cantAddEvent = "Sie können kein Ereignis-Element an dieser Stelle hinzufügen.\n\nBitte selektieren sie ein Makro-Element oder ein Element innerhalb eines Makros um ein Ereignis-Element hinzuzufügen."
        cantConfigure = "Sie können dieses Element nicht konfigurieren.\n\nNur Befehls-, Ereignis- und Plugin-Elemente sind konfigurierbar."
        cantDisable = "Sie können dieses Element nicht deaktivieren.\n\nEine Deaktivierung des Wurzel-Elementes und des Autostart-Elementes sind nicht möglich."
        cantExecute = "Sie können dieses Element nicht ausführen.\n\nOrdner-Elemente, Ereignis-Elemente und das Wurzel-Element können nicht ausgeführt werden."
        cantRename = "Sie können dieses Element nicht umbenennen.\n\nNur Ordner-, Makro- und Befehls-Elemente können umbenannt werden."
    class SaveChanges:
        dontSaveButton = "&Nicht Speichern"
        mesg = "Die Datei wurde verändert.\n\nAktuelle Änderungen speichern?\n"
        saveButton = "&Speichern"
    class TaskBarMenu:
        Exit = "Beenden"
        Hide = "EventGhost verstecken"
        Show = "EventGhost wiederherstellen"
    class Tree:
        caption = "Konfiguration"
class Error:
    FileNotFound = 'Datei "%s" konnte nicht gefunden werden.'
    InAction = 'Fehler in Befehl: "%s"'
    configureError = "Fehler beim Konfigurieren von: %s"
    pluginLoadError = "Fehler beim Laden der Plugin-Datei %s."
    pluginNotActivated = 'Plugin "%s" ist nicht aktiviert'
    pluginStartError = "Fehler beim Start des Plugins: %s"
class Exceptions:
    DeviceInitFailed = "Gerät kann nicht initialisiert werden!"
    DeviceNotFound = "Gerät nicht gefunden!"
    DeviceNotReady = "Gerät ist nicht bereit!"
    DriverNotFound = "Treiber nicht gefunden!"
    DriverNotOpen = "Kann den Treiber nicht öffnen!"
    InitFailed = "Initialisierung fehlgeschlagen!"
    PluginLoadError = "Fehler beim Laden des Plugins!"
    PluginNotFound = "Plugin nicht gefunden!"
    ProgramNotFound = "Programm nicht gefunden!"
    ProgramNotRunning = "Programm ist nicht gestartet!"
    SerialOpenFailed = "Kann den seriellen Anschluss nicht öffnen!"
class CheckUpdate:
    ManErrorMesg = "Es konnte nicht festgestellt werden, ob es eine neuere Version von EventGhost gibt.\n\nBitte versuchen sie es später noch einmal."
    ManOkMesg = "Es ist keine neuere Version von EventGhost verfügbar."
    downloadButton = "Download-Seite besuchen"
    newVersionMesg = "Eine neuere Version von EventGhost wurde veröffentlicht.\n\n Diese Version:      %s\n    Aktuellste Version: %s\n\nWollen Sie die Download-Seite besuchen?"
    waitMesg = "Bitte warten sie während EventGhost die Update-Informationen bezieht."
class AddActionDialog:
    descriptionLabel = "Beschreibung"
    title = "Befehl auswählen..."
class AddPluginDialog:
    author = "Autor:"
    descriptionBox = "Beschreibung"
    externalPlugins = "Steuerung externer Geräte"
    noInfo = "Keine Information verfügbar."
    noMultiload = "Dieses Plugin unterstützt kein Mehrfachladen und\nSie haben schon eine Instanz dieses Plugins in ihrer Konfiguration."
    noMultiloadTitle = "Mehrfachladen nicht möglich"
    otherPlugins = "Sonstige"
    programPlugins = "Programmsteuerung"
    remotePlugins = "Fernbedienungsempfänger"
    title = "Plugin hinzufügen..."
    version = "Version:"
class AddActionGroupDialog:
    caption = "Befehle hinzufügen?"
    message = "EventGhost kann einen Ordner mit allen Befehlen dieses Plugins dem Konfigurationsbaum hinzufügen. Wenn Sie dieses wollen, selektieren Sie bitte unten die Stelle an dem dies geschehen soll und drücken die OK-Schaltfläche.\n\nAnsonsten drücken Sie bitte die Abbrechen-Schaltfläche."
class EventItem:
    eventItem = "Ereignis-Element"
    eventName = "Ereignis Name:"
    notice = "Hinweis: Sie können ein Ereignis-Element auch zuweisen, indem Sie es vom Log auf ein Makro-Element ziehen."
class OptionsDialog:
    CheckUpdate = "Auf neuere Version prüfen beim Programmstart"
    HideOnClose = "Minimiere wenn Schließen-Schaltfläche gedrückt wird"
    HideOnStartup = "Minimiert starten"
    LanguageGroup = "Sprache"
    StartGroup = "Beim Start"
    StartWithWindows = "Automatisch mit Windows starten"
    Tab1 = "Allgemein"
    Title = "Einstellungen"
    UseAutoloadFile = "Lade Datei beim Start:"
    confirmDelete = "Zeige Warnhinweis beim Löschen von Elementen"
    limitMemory1 = "Begrenze Speicherverbrauch wenn minimiert auf"
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "Groß-/Kleins&chreibung beachten"
    direction = "Suchrichtung"
    down = "Nach &unten"
    findButton = "&Weitersuchen"
    notFoundMesg = '"%s" kann nicht gefunden werden.'
    searchLabel = "&Suchen nach:"
    searchParameters = "Auch &Parameter von Aktionen durchsuchen"
    title = "Suchen"
    up = "Nach &oben"
    wholeWordsOnly = "Nu&r ganzes Wort suchen"
class AboutDialog:
    Author = "Autor: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "Über EventGhost"
    Version = "Version: %s (build %s)"
    tabAbout = "Über EventGhost"
    tabChangelog = "Versionshistorie"
    tabLicense = "Lizenzabkommen"
    tabSpecialThanks = "Besonderer Dank"
    tabSystemInfo = "System Information"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Diese Aktionen betreffen hauptsächlich die Kern-Funktionen von EventGhost."
        class AutoRepeat:
            name = "Automatische Wiederholung"
            description = "Ein Makro, dem dieser Befehl hinzugefügt wurde, wird solange wiederholt, wie die auslösende Taste gedrückt gehalten wird."
            seconds = "Sekunden"
            text1 = "Beginne erste Wiederholung nach"
            text2 = "mit einer Wiederholung alle"
            text3 = "Beschleunige Wiederholungen innerhalb von"
            text4 = "auf eine Wiederholung alle"
        class Comment:
            name = "Beschreibung"
            description = "Ein Befehl der nichts tut, aber zur Kommentierung der Konfiguration benutzt werden kann."
        class DisableItem:
            name = "Deaktiviere ein Element"
            description = "Deaktiviere ein Element"
            label = "Deaktiviere: %s"
            text1 = "Bitte wählen Sie das zu deaktivierende Element:"
        class EnableExclusive:
            name = "Aktiviere exklusiv Ordner/Makro"
            description = "Aktiviert einen Ordner oder ein Makro, wobei gleichzeitig alle anderen Ordner/Makros, die auf der gleichen Baumebene liegen, deaktiviert werden."
            label = "Aktiviere exklusiv: %s"
            text1 = "Bitte wählen Sie das exklusiv zu aktivierende Element:"
        class EnableItem:
            name = "Aktiviere ein Element"
            description = "Aktiviere ein Element"
            label = "Aktiviere: %s"
            text1 = "Bitte wählen Sie das zu aktivierende Element:"
        class FlushEvents:
            name = "Verwerfe alle ausstehenden Ereignisse"
            description = 'Diese Aktion verwirft alle Ereignisse die sich momentan in der Verarbeitungsschlange befinden.\n\nDieses ist nützlich, wenn ein Makro eine ziemlich lange Zeit zum Verarbeiten braucht und sich Ereignisse innherhalb dieser Zeit angesammelt haben, die nicht verarbeitet werden sollen.\n\n<p><b>Beispiel:</b> Sie haben ein lang andauerndes "Starte System" Makro, welches ca. 90 Sekunden braucht um z.B. einen Projektor anzuschalten und dann verschiedene Programme zu starten. Der Benutzer wird von dieser Ausführung nichts sehen, bis endlich der Projektor ein Bild zeigt und daher u.U. aus Ungeduld die auslösende Taste mehrfach drücken, was dazu führen würde, dass diese lange Verarbeitung wieder und wieder gestartet wird. Um dieses zu verhindern, können Sie die "Verwerfe alle ausstehenden Ereignisse" Aktion an das Ende Ihres Makros stellen, wodurch die überflüssigen Tastendruck-Wiederholungen entfernt werden.'
        class JumpIfLongPress:
            name = "Wenn langer Tastendruck"
            description = "Springt zu einem anderen Makro, wenn die auslösende Taste länger als die eingestellte Zeit gedrückt wird."
            label = "Wenn Tastendruck länger als %s s, gehe zu: %s"
            text1 = "Wenn die Taste länger als"
            text2 = "Sekunden gedrückt wird, springe zu dem"
            text3 = "Makro:"
            text4 = "Makro auswählen..."
            text5 = "Bitte wählen Sie das Makro, welches bei einem langen\nTastendruck angesprungen werden soll."
        class NewJumpIf:
            name = "Sprungbefehl"
            description = "Springt zu einem anderen Makro, wenn die angegebene Bedingung zutrifft."
            choices = [
                "letzter Befehl erfolgreich",
                "letzter Befehl nicht erfolgreich",
                "Immer",
            ]
            labels = [
                'Wenn erfolgreich springe zu "%s"',
                'Wenn erfolglos springe zu "%s"',
                'Springe zu "%s"',
                'Wenn erfolgreich springe zu "%s" und kehre zurück',
                'Wenn erfolglos springe zu "%s" und kehre zurück',
                'Springe zu "%s" und kehre zurück',
            ]
            mesg1 = "Wähle Makro..."
            mesg2 = "Bitte wählen sie das Makro, welches ausgeführt werden soll, wenn die Bedingung zutrifft."
            text1 = "Wenn:"
            text2 = "Springe zu:"
            text3 = "und kehre zurück nach der Ausführung"
        class PythonCommand:
            name = "Python Befehl"
            description = "Führt das angegebene Parameter als einzeiligen Python-Befehl aus."
            parameterDescription = "Python Anweisung:"
        class PythonScript:
            name = "Python Skript"
            description = "Über diesen Befehl können Python Skripte erzeugt werden, die alle Möglichkeiten der Programmiersprache Python bieten."
        class ShowOSD:
            name = "Zeige OSD"
            description = 'Zeigt einen einfaches "On Screen Display"'
            alignment = "Ausrichtung:"
            alignmentChoices = [
                "oben links",
                "oben rechts",
                "unten links",
                "unten rechts",
                "mittig",
                "mittig unten",
                "mittig oben",
                "mittig links",
                "mittig rechts",
            ]
            display = "Zeige auf Monitor:"
            editText = "Darzustellender Text:"
            label = "Zeige OSD: %s"
            osdColour = "OSD Farbe:"
            osdFont = "OSD Zeichensatz:"
            outlineFont = "Umrandungsfarbe"
            skin = "Benutze Skin"
            wait1 = "Blende OSD nach"
            wait2 = "Sekunden automatisch aus. (0 = nicht ausblenden)"
            xOffset = "Horizontaler Versatz X:"
            yOffset = "Vertikaler Versatz Y:"
        class StopProcessing:
            name = "Beende Bearbeitung dieses Ereignisses"
            description = "Wird dieser Befehl ausgeführt, dann sucht EventGhost nicht mehr nach weiteren Makros, die zu dem aktuellen Ereignis passen würden."
        class TriggerEvent:
            name = "Erzeuge Ereignis"
            description = "Erzeugt ein neues Ereignis (optional nach einiger Zeit)."
            labelWithTime = 'Erzeuge Ereignis "%s" nach %.2f Sekunden'
            labelWithoutTime = 'Erzeuge Ereignis "%s"'
            text1 = "Zu erzeugender Ereignis-Name:"
            text2 = "Verzögere das Ereignis um:"
            text3 = "Sekunden. (0 = erzeuge sofort)"
        class Wait:
            name = "Warte"
            description = "Unterbricht die Ausführung des Makros für eine angegebene Zeit, bevor der nächste Befehl ausgeführt wird."
            label = "Warte: %s s"
            seconds = "Sekunden"
            wait = "Warte"
    class System:
        name = "System"
        description = "Diese Aktionen steuern verschiedene Eigenschaften des Betriebssystems."
        forced = "Erzwungen: %s"
        forcedCB = "Erzwinge Schließung aller Programme"
        class ChangeDisplaySettings:
            name = "Ändere Anzeige-Einstellungen"
            description = "Anzeige-Eigenschaften ändern"
            colourDepth = "Farbtiefe:"
            display = "Bildschirm:"
            frequency = "Bildschirmfrequenz:"
            includeAll = "Modi anzeigen, die von dieser Monitor unter Umständen nicht unterstützt werden."
            label = "Setze Anzeige %d auf %dx%d@%d Hz"
            resolution = "Auflösung:"
            storeInRegistry = "Speichere Einstellung in der Registry."
        class ChangeMasterVolumeBy:
            name = "Verändere Master-Lautstärke"
            description = "Ändert die Gesamtlautstärke relativ."
            text1 = "Verändere Master-Lautstärke um"
            text2 = "Prozent."
        class Execute:
            name = "Starte Anwendung"
            description = "Startet eine ausführbare Datei."
            FilePath = "Pfad zur ausführbaren Datei:"
            Parameters = "Aufruf-Parameter:"
            ProcessOptions = (
                "Echtzeit",
                "Höher als normal",
                "Normal",
                "Niedriger als normal",
                "Niedrig",
            )
            ProcessOptionsDesc = "Prozess Priorität:"
            WaitCheckbox = "Auf Beendigung des Programmes warten bevor fortgeschritten wird."
            WindowOptions = (
                "Normal",
                "Minimiert",
                "Maximiert",
                "Versteckt",
            )
            WindowOptionsDesc = "Fenster-Optionen:"
            WorkingDir = "Startverzeichnis:"
            browseExecutableDialogTitle = "Wählen sie die ausführbare Datei"
            browseWorkingDirDialogTitle = "Wählen sie das Arbeitsverzeichnis"
            label = "Starte Anwendung: %s"
        class Hibernate:
            name = "Ruhezustand"
            description = "Wenn der Computer in den Ruhezustand wechselt, wird der Inhalt des Arbeitsspeichers gespeichert und der Computer wird heruntergefahren. Wenn er wieder gestartet wird, kehrt er zum vorherigen Zustand zurück. (Hibernation/S4)"
        class LockWorkstation:
            name = "Computer sperren"
            description = 'Dieser Befehl sendet eine Anforderung and das System den Bildschirm zu sperren. Den Computer zu sperren schützt ihn vor unbefugtem Zugriff. Dieser Befehl führt zu dem gleichen Ergebnis wie das Drücken von Ctrl+Alt+Del und das anschließende Klicken auf "Computer sperren".'
        class LogOff:
            name = "Benutzer abmelden"
            description = "Beendet alle Programme in der aktuellen Benutzeranmeldung. Anschließend wird der Benutzer abgemeldet."
        class MonitorGroup:
            name = "Bildschirm"
            description = "Diese Befehle steuern verschiedene Eigenschaften des Bildschirms."
        class MonitorPowerOff:
            name = "Bildschirm ausschalten"
            description = "Schaltet das Anzeigegerät in den Power-Off Zustand. Dies ist der energiesparenste Modus, den das Anzeigegerät unterstützt."
        class MonitorPowerOn:
            name = "Bildschirm reaktivieren"
            description = "Schaltet das Anzeigegerät wieder an, wenn es sich im Energeisparmodus oder Power-Off-Modus befindet. Stoppt auch einen eventuell laufenden Bildschirmschoner."
        class MonitorStandby:
            name = "Bildschirm standby"
            description = "Schaltet das Anzeigegerät in den Energiesparmodus."
        class MuteOff:
            name = "Stummschaltung aus"
            description = "Deaktiviert die Stummschaltung."
        class MuteOn:
            name = "Stummschaltung an"
            description = "Aktiviert die Stummschaltung."
        class OpenDriveTray:
            name = "Öffne/Schließe Laufwerksschublade"
            description = "Ermöglicht es die Laufwerksschublade von CD und DVD-Laufwerken zu öffnen und zu schließen."
            driveLabel = "Laufwerk:"
            labels = [
                "Öffne/Schließe Laufwerksschublade: %s",
                "Öffne Laufwerksschublade: %s",
                "Schließe Laufwerksschublade: %s",
            ]
            options = [
                "Laufwerksschublade wechselnd öffnen und schließen",
                "Nur Laufwerksschublade öffnen",
                "Nur Laufwerksschublade schließen",
            ]
            optionsLabel = "Wähle Aktion"
        class PlaySound:
            name = "Audiodatei abspielen"
            description = "Spielt eine Audiodatei ab."
            fileMask = "WAV-Dateien (*.WAV)|*.wav|Alle Dateien (*.*)|*.*"
            text1 = "Pfad zur Audiodatei:"
            text2 = "Warte auf Beendigung"
        class PowerDown:
            name = "Rechner ausschalten"
            description = "Fährt das System herunter und schaltet den Rechner aus."
        class PowerGroup:
            name = "Energieoptionen"
            description = "Diese Aktionen steuern den Energiestatus des Rechners."
        class Reboot:
            name = "Rechner neu starten"
            description = "Führt einen Neustart des Rechners aus."
        class RegistryChange:
            name = "Registrierungs-Wert ändern"
            description = "Verändert einen Wert in der Windows-Registrierung"
            actions = (
                "anlegen oder verändern",
                "nur ändern wenn vorhanden",
                "löschen",
            )
            labels = (
                'Ändere "%s" zu "%s"',
                'Ändere "%s" zu "%s" nur wenn vorhanden',
                'Lösche "%s"',
            )
        class RegistryGroup:
            name = "Registrierung"
            description = "Abfrage und Änderung von Werten in der Windows-Registrierung."
            actionText = "Aktion:"
            chooseText = "Registrierungs-Schlüssel wählen:"
            defaultText = "(Standard)"
            keyOpenError = "Fehler beim Öffnen des Registrierungs-Schlüssels"
            keyText = "Schlüssel:"
            keyText2 = "Schlüssel"
            newValue = "Neuer Wert"
            noKeyError = "Kein Schlüssel angegeben"
            noNewValueError = "Kein neuer Wert angegeben"
            noSubkeyError = "Kein Unterschlüssel angegeben"
            noTypeError = "Keinen Type angegeben"
            noValueNameError = "Kein Name für den Wert angegeben"
            noValueText = "Wert nicht gefunden"
            oldType = "Momentaner Typ:"
            oldValue = "Momentaner Wert:"
            typeText = "Typ:"
            valueChangeError = "Fehler beim Versuch den Wert zu ändern"
            valueName = "Name:"
            valueText = "Wert:"
        class RegistryQuery:
            name = "Registrierungs-Wert auslesen"
            description = "Fragt die Windows-Registrierung ab und liefert einen Wert zurück oder vergleicht ihn."
            actions = (
                "teste auf Existenz",
                "liefere als Resultat zurück",
                "vergleiche mit",
            )
            labels = (
                'Prüfe ob "%s" vorhanden',
                'Liefere "%s" als Resultat zurück',
                'Vergleiche "%s" mit "%s"',
            )
        class SetClipboard:
            name = "Zeichenkette in die Zwischenablage kopieren"
            description = "Kopiert eine als Parameter angegebene Zeichenkette in die System-Zwischenablage."
            error = "Kann Zwischenablage nicht öffnen"
        class SetDisplayPreset:
            fields = (
                "Gerät",
                "Links",
                "Oben",
                "Breite",
                "Höhe",
                "Frequenz",
                "Farbtiefe",
                "angeschlossen",
                "primär",
                "Flags",
            )
            query = "Abfrage der momentanen Anzeige-Einstellungen"
        class SetMasterVolume:
            name = "Setze Master-Lautstärke"
            description = "Setzt die Gesamtlautstärke auf einen absoluten Wert."
            text1 = "Setze Master-Lautstärke auf"
            text2 = "Prozent."
        class SetWallpaper:
            name = "Desktop-Hintergrund wechseln"
            description = "Wechselt das Desktop-Hintergrundbild."
            choices = (
                "Zentriert",
                "Nebeneinander",
                "Gestreckt",
            )
            fileMask = "Alle Bilddateien|*.jpg;*.bmp;*.gif|Alle Dateien (*.*)|*.*"
            text1 = "Pfad zur Bilddatei:"
            text2 = "Ausrichtung:"
        class ShowPicture:
            name = "Bild anzeigen"
            description = "Zeigt eine Bilddatei auf dem Bildschirm an."
            allFiles = "Alle Dateien"
            allImageFiles = "Alle Bilddateien"
            display = "Monitor:"
            path = "Pfad zur Bilddatei:"
        class SoundGroup:
            name = "Audiokarte"
            description = "Diese Aktionen steuern die Audio-Funktionen des Computers."
        class Standby:
            name = "Rechner standby"
            description = "Versetzt den Rechner in den energiesparenden Standby-Modus, bei dem der Arbeitsspeicher aber weiterhin mit Strom versorgt wird."
        class StartScreenSaver:
            name = "Starte Bildschirmschoner"
            description = "Startet den momentan im Betreibssystem ausgewählten Blidschrimschoner."
        class ToggleMute:
            name = "Stummschaltung umschalten"
            description = "Wechselt die Stummschaltung von aktiviert auf deaktiviert und umgekehrt."
        class WakeOnLan:
            name = "Wake on LAN"
            description = "Sendet ein spezielles Netzwerkpaket um einen ausgeschalteten Computer über die eingebaute Netzwerkkarte zu starten."
            parameterDescription = "MAC-Adresse der aufzuweckende Netzwerkkarten :"
    class Window:
        name = "Fenster"
        class BringToFront:
            name = "Fenster nach vorne bringen"
            description = "Bringt ein Fenster vor alle anderen Fenster des Desktops."
        class Close:
            name = "Fenster schließen"
            description = "Schließt Anwendungs-Fenster"
        class FindWindow:
            name = "Finde Fenster"
            description = 'Sucht ein oder mehrere Fenster, welche dann für weitere Befehle der Fenster-Gruppe als Ziel definiert werden.\n\n<p>Wenn ein Makro keinen "Finde Fenster" Befehl besitzt, werden alle Fenster Befehle dieses Makros nur auf das vorderste Fenster zielen.\n<p>In den Textfeldern können Sie die in geschweifte Klammern gesetzten Platzhalter {*} für beliebiger Zeichenfolgen und/oder {?} für genau ein Zeichen verwenden.'
            drag1 = "Ziehe mich auf\nein Fenster."
            drag2 = "Nun bewege mich\nauf ein Fenster."
            hide_box = "Verstecke EventGhost beim Ziehen"
            invisible_box = "Auch unsichtbare Objekte durchsuchen"
            label = "Finde Fenster: %s"
            label2 = "Finde vorderstes Fenster"
            matchNum1 = "Nur den Treffer Nr."
            matchNum2 = "zurückgeben"
            onlyFrontmost = "Nur vorderstes Fenster suchen"
            options = (
                "Programm:",
                "Fenster Name:",
                "Fenster Klasse:",
                "Unter-Fenster Name:",
                "Unter-Fenster Klasse:",
            )
            refresh_btn = "&Aktualisieren"
            stopMacro = [
                "Stoppe Makro wenn Ziel nicht gefunden",
                "Stoppe Makro wenn Ziel gefunden",
                "Niemals Makro stoppen",
            ]
            testButton = "Test"
            wait1 = "Warte bis zu "
            wait2 = "Sekunden auf das Erscheinen des Fensters."
        class Maximize:
            name = "Fenster maximieren"
            description = "Maximiert Fenster"
        class Minimize:
            name = "Fenster minimieren"
            description = "Minimiert Fenster"
        class MoveTo:
            name = "Fenster verschieben"
            description = "Verschiebt Fenster"
            label = "Fenster nach %s verschieben"
            text1 = "Setze horizontale Position X:"
            text2 = "Pixel"
            text3 = "Setze vertikale Position Y:"
            text4 = "Pixel"
        class Resize:
            name = "Fenstergröße ändern"
            description = "Ändert die Größe eines Fensters."
            label = "Ändere Fenstergröße auf %s, %s"
            text1 = "Setze Breite auf"
            text2 = "Pixel"
            text3 = "Setze Höhe auf"
            text4 = "Pixel"
        class Restore:
            name = "Fenster wiederherstellen"
            description = "Stellt die Größe eines vorher maximierten Fensters wieder her."
        class SendKeys:
            name = "Emuliere Tastatureingabe"
            description = 'Diese Aktion emuliert Tastatureingaben, die zur Kontrolle von anderen Programmen verwendet werden können. \n\n<p>Geben Sie einfach den zu tippenden Text in die Textbox ein. Um Sondertasten zu emulieren, muss ein Schlüsselwort in geschweifte Klammern gesetzt werden.\n<p>\nFor example if you want to have a cursor-up-key you write <b>{Up}</b>. You \ncan combine multiple keywords with the plus sign to get key-combinations like \n<b>{Shift+Ctrl+F1}</b> or <b>{Ctrl+V}</b>. The keywords are not \ncase-sensitive, so you can write {SHIFT+ctrl+F1} as well if you like. \n<p>\nSome keys differentiate between the left or the right side of the keyboard \nand can then be prefixed with an "L" or "R", like the Windows-Key:<br>\n<b>{Win}</b> or <b>{LWin}</b> or <b>{RWin}</b>\n<p>\nAnd here is the list of the remaining keywords EventGhost understands:<br>\n<b>{Ctrl}</b> or <b>{Control}<br>\n{Shift}<br>\n{Alt}<br>\n{Return}</b> or <b>{Enter}<br>\n{Back}</b> or <b>{Backspace}<br>\n{Tab}</b> or <b>{Tabulator}<br>\n{Esc}</b> or <b>{Escape}<br>\n{Spc}</b> or <b>{Space}<br>\n{Up}<br>\n{Down}<br>\n{Left}<br>\n{Right}<br>\n{PgUp}</b> or <b>{PageUp}<br>\n{PgDown}</b> or <b>{PageDown}<br>\n{Home}<br>\n{End}<br>\n{Ins}</b> or <b>{Insert}<br>\n{Del}</b> or <b>{Delete}<br>\n{Pause}<br>{Capslock}<br>\n{Numlock}<br>\n{Scrolllock}<br>\n{F1}, {F2}, ... , {F24}<br>\n{Apps}</b> (This is the context-menu-key)<b><br>\n<br>\n</b>These will emulate keys from the numpad:<b><br>\n{Divide}<br>{Multiply}<br>\n{Subtract}<br>\n{Add}<br>\n{Decimal}<br>\n{Numpad0}, {Numpad1}, ... , {Numpad9}</b>\n'
            insertButton = "&Einfügen"
            specialKeyTool = "Sondertasten Werkzeug"
            textToType = "Zu tippender Text:"
            useAlternativeMethod = "Verwende alternative Methode zur Emulation von Tastatureingaben."
            class Keys:
                backspace = "Rücktaste"
                context = "Kontextmenü Taste"
                delete = "Entfernen"
                down = "Pfeiltaste nach unten"
                end = "Ende"
                home = "Pos1"
                insert = "Einfügen"
                left = "Pfeiltaste nach links"
                num0 = "Ziffernblock 0"
                num1 = "Ziffernblock 1"
                num2 = "Ziffernblock 2"
                num3 = "Ziffernblock 3"
                num4 = "Ziffernblock 4"
                num5 = "Ziffernblock 5"
                num6 = "Ziffernblock 6"
                num7 = "Ziffernblock 7"
                num8 = "Ziffernblock 8"
                num9 = "Ziffernblock 9"
                numAdd = "Ziffernblock +"
                numDecimal = "Ziffernblock Dezimaltrenner"
                numDivide = "Ziffernblock /"
                numMultiply = "Ziffernblock *"
                numSubtract = "Ziffernblock -"
                pageDown = "Bild runter"
                pageUp = "Bild hoch"
                right = "Pfeiltaste nach rechts"
                space = "Leerschritt"
                up = "Pfeiltaste nach oben"
                win = "Windows Taste"
    class Mouse:
        name = "Maus"
        class GoDirection:
            name = "Starte Mausbewegung in eine Richtung"
            label = "Starte Mausbewegung in Richtung %.2f°"
            text1 = "Starte Mausbewegung in Richtung"
            text2 = "Grad."
        class LeftButton:
            name = "Linke Maustaste"
        class LeftDoubleClick:
            name = "Linke Maustaste Doppelklick "
        class MiddleButton:
            name = "Mittlere Maustaste"
        class MouseWheel:
            name = "Drehe Mausrad"
            description = "Emuliert Drehungen des Mausrades"
            label = "Drehe Mausrad um %d Rastungen"
            text1 = "Drehe Mausrad um"
            text2 = "Rastungen. (Negative Werte drehen nach unten)"
        class MoveAbsolute:
            name = "Setze Maus-Position"
            label = "Bewege Maus nach x:%s, y:%s"
            text1 = "Setze horizontale Position X:"
            text2 = "Pixel"
            text3 = "Setze vertikale Position Y:"
            text4 = "Pixel"
        class RightButton:
            name = "Rechte Maustaste"
        class RightDoubleClick:
            name = "Rechte Maustaste Doppelklick"
        class ToggleLeftButton:
            name = "Linke Maustaste umschalten"
    class FS20PCS:
        description = "<rst>\nSenden von Befehlen an FS20 Empfänger.\n\n|\n\n|fS20Image|_\n\n`Zum Shop <http://www.elv.de/output/controller.aspx?cid=74&detail=10&detail2=27743>`__\n\n.. |fS20Image| image:: picture.jpg\n.. _fS20Image: http://www.elv.de/\n"
        address = "Adresse:"
        errorFind = "ELV FS20 PCS wurde nicht gefunden"
        level = "Stufe:"
        repeat = "Wiederholungen:"
        repeatSuffix = "{0} ({1} Wiederholungen)"
        timedActionDescription = "Bietet zeitgesteuerte Kontrolle von FS20 Geräten"
        timedActionName = "Zeitgesteuerte Aktionen"
        timerValue = "Timerzeit:"
        class Dim:
            name = "Dimmen"
            description = "Dimmt sofort auf eine Helligkeitsstufe"
            labelFormat = "Dimme {0} auf {1:.02f}%"
        class DimAlternating:
            name = "Abwechselnd Herauf- bzw. Herunterdimmen"
            description = "Heraufdimmen bis Maximum, Pause, Herabdimmen bis Minimum, Pause, usw."
            labelFormat = "Dimme {0} abwechselnd herauf- bzw. herunter"
        class DimAlternatingOffTimer:
            name = "Abwechselnd Herauf- bzw. Herunterdimmen und nach Timerzeit ausstellen"
            description = "Dimme im Wechsel sofort eine Helligkeitsstufe herauf bzw. herab (bei langem Tastendruck mehrere Helligkeitsstufen herauf bis Maximum und nach kurzer Pause wieder herab bis Minimum usw. - solange Taste gedrückt wird) und schalte nach Timerzeit Aus (im Wechsel)"
            labelFormat = "Dimme {0} abwechselnd herauf- bzw. herunter und schalte nach {1} aus"
        class DimDown:
            name = "Herunterdimmen"
            description = "Eine Helligkeitsstufe dunkler dimmen"
            labelFormat = "Dimme {0} eine Helligkeitsstufe dunkler"
        class DimDownOffTimer:
            name = "Herunterdimmen und nach Timerzeit abschalten"
            description = "Eine Helligkeitsstufe dunkler dimmen und nach Timerzeit abschalten"
            labelFormat = "Dimme {0} eine Helligkeitsstufe dunkler und schalte nach {1} aus"
        class DimTimer:
            name = "In Timerzeit herunterdimmen"
            description = "Dimmt in Timerzeit auf eine Helligkeitsstufe"
            labelFormat = "Dimme {0} in {2} auf {1:.02f}%"
        class DimUp:
            name = "Heraufdimmen"
            description = "Eine Helligkeitsstufe heller dimmen"
            labelFormat = "Dimme {0} eine Helligkeitsstufe heller"
        class DimUpOffTimer:
            name = "Heraufdimmen und nach Timerzeit abschalten"
            description = "Eine Helligkeitsstufe heller dimmen und nach Timerzeit ausschalten"
            labelFormat = "Dimme {0} eine Helligkeitsstufe heller und schalte nach {1} aus"
        class Off:
            name = "Ausschalten"
            description = "Schaltet Gerät aus (dimmt auf 0%)"
            labelFormat = "Schalte {0} aus"
        class OffPreviousValueInternal:
            name = "Aus für interne Timerzeit, anschließend alter Wert"
            description = "Aus (dimmt auf 0%) für interne Timerzeit, anschließend alter Wert"
            labelFormat = "Schalte {0} für interne Timerzeit aus kehre anschließend auf alten Wert zurück"
        class OffPreviousValueTimer:
            name = "Aus für Timerzeit, anschließend alter Wert"
            description = "Aus (dimmt auf 0%) für Timerzeit, anschließend alter Wert"
            labelFormat = "Schalte {0} für {1} aus kehre anschließend auf alten Wert zurück"
        class OffTimer:
            name = "Aus in Timerzeit"
            description = "Schaltet Gerät in Timerzeit aus (dimmt auf 0%)"
            labelFormat = "Schalte {0} in {1} aus"
        class On:
            name = "Anschalten"
            description = "Schaltet Gerät ein (dimmt auf 100%)"
            labelFormat = "Schalte {0} an"
        class OnOffInternal:
            name = "Schalte Gerät für interne Timerzeit an (dimme auf 100%) und schalte anschließend ab"
            description = "Schaltet Gerät für interne Timerzeit an (dimmt auf 100%) und schalte anschließend ab"
            labelFormat = "Schalte {0} für interne Timerzeit an und schalte anschließend ab"
        class OnOffTimer:
            name = "Schalte Gerät für Timerzeit an (dimme auf 100%) und schalte anschließend ab"
            description = "Schaltet Gerät für Timerzeit an (dimmt auf 100%) und schalte anschließend ab"
            labelFormat = "Schalte {0} für {0} an und schalte anschließend ab"
        class OnPreviousStateInternal:
            name = "Schalte Gerät für interne Timerzeit an (dimme auf 100%) und kehre anschließend auf alten Zustand"
            description = "Schaltet Gerät für interne Timerzeit an (dimmt auf 100%) und kehrt anschließend zum vorherigen Zustand zurück"
            labelFormat = "Schalte {0} für interne Timerzeit an und kehre anschließend zum vorherigen Zustand zurück"
        class OnPreviousStateTimer:
            name = "Schalte Gerät für Timerzeit an (dimme auf 100%) und kehre anschließend auf alten Zustand"
            description = "Schaltet Gerät für Timerzeit an (dimmt auf 100%) und kehrt anschließend zum vorherigen Zustand zurück"
            labelFormat = "Schalte {0} für {1} an und kehre anschließend zum vorherigen Zustand zurück"
        class OnTimer:
            name = "An in Timerzeit"
            description = "Schaltet Gerät für Timerzeit ein (dimmt auf 100%)"
            labelFormat = "Schalte {0} für {1} an"
        class PreviousValue:
            name = "Mit früherem Wert einschalten"
            description = "Schaltet Gerät mit früherem Wert ein"
            labelFormat = "Schalte {0} mit früherem Wert ein"
        class PreviousValueOffInternal:
            name = "Mit früherem Wert für interne Timerzeit ein- und anschließend abschalten"
            description = "Schaltet Gerät mit früherem Wertfür interne Timerzeit ein und anschließend ab"
            labelFormat = "Schalte {0} mit früherem Wert für interne Timerzeit ein und anschließend ab"
        class PreviousValueOffTimer:
            name = "Mit früherem Wert für Timerzeit ein- und anschließend abschalten"
            description = "Schaltet Gerät mit früherem Wertfür Timerzeit ein und anschließend ab"
            labelFormat = "Schalte {0} mit früherem Wert für {1} ein und anschließend ab"
        class PreviousValuePreviousStateInternal:
            name = "Mit früherem Wert für interne Timerzeit einschalten und anschließend zu altem Zustand zurückkehren"
            description = "Schaltet Gerät mit früherem Wert für interne Timerzeit ein und kehrt anschließend zu altem Zustand zurück"
            labelFormat = "Schalte {0} mit früherem Wert für interne Timerzeit ein und kehre anschließend zu altem Zustand zurück"
        class PreviousValuePreviousStateTimer:
            name = "Mit früherem Wert für Timerzeit einschalten und anschließend zu altem Zustand zurückkehren"
            description = "Schaltet Gerät mit früherem Wert für Timerzeit ein und kehrt anschließend zu altem Zustand zurück"
            labelFormat = "Schalte {0} mit früherem Wert für {1} ein und  kehre anschließend zu altem Zustand zurück"
        class PreviousValueTimer:
            name = "In Timerzeit mit altem Wert einschalten"
            description = "Schaltet Gerät in Timerzeit mit altem Wert ein"
            labelFormat = "Schalte {0} in {1} mit altem Wert ein"
        class ProgramCode:
            name = "Anlernen von Hauscode und Adresse"
            description = "Lernt die Hauscode und Adresse ohne eine Aktion auszulösen."
            labelFormat = "Adresse {0} anlernen"
        class ProgramDimDownRampTimer:
            name = "Programmierung der internen Rampenzeit für Herabdimmen"
            description = "Programmiert die interne Rampenzeit für Herabdimmen"
            labelFormat = "Programmiere die internen Rampenzeit für Heraufdimmen von {0} auf {1}"
        class ProgramDimUpRampTimer:
            name = "Programmierung der internen Rampenzeit für Heraufdimmen"
            description = "Programmiert die interne Rampenzeit für Heraufdimmen"
            labelFormat = "Programmiere die internen Rampenzeit für Herabdimmen von {0} auf {1}"
        class ProgramFactoryDefaults:
            name = "Auf Auslieferzustand zurücksetzen"
            description = "Setzt ein Gerät auf den Auslieferzustand zurück.\n(wird nicht von allen FS20-Empfänger unterstützt)"
            labelFormat = "Setzt {0} auf Auslieferzustand zurück"
        class ProgramInternalTimer:
            name = "Programmierung der internen Timerzeit"
            description = "Programmiert die internen Timerzeit"
            labelFormat = "Programmiere die interne Timerzeit von {0} auf {1}"
        class ProgramTimer:
            name = "Programmierung der internen Timerzeit starten bzw. stoppen"
            description = "Starte bzw. stoppt die Programmierung der internen Timerzeit"
            labelFormat = "Starte bzw. stoppt die Programmierung der internen Timerzeit für {0}"
        class Toggle:
            name = "Umschalten"
            description = "Wechselt zwischen „Aus“ und „An, alter Wert“"
            labelFormat = "Wechsle {0} zwischen aus und vorherigem Wert"
        class ToggleTimer:
            name = "Umschalten nach Timerzeit"
            description = "Wechselt in Timerzeit zwischen „Aus“ und „An, alter Wert“"
            labelFormat = "Wechsle {0} zwischen aus und vorherigem Wert in {1}"
    class Joystick:
        name = "Joystick"
        description = "Dieses Plugin erlaubt es Joysticks und Gamepads als Ereignisquelle zu verwenden."
    class Keyboard:
        name = "Tastatur"
        description = "Dieses Plugin generiert Ereignisse bei Tastendruck (Hotkey)."
    class MediaPlayerClassic:
        name = "Media Player Classic"
        description = 'Fügt Aktionen zur Steuerung des <a href="http://sourceforge.net/projects/guliverkli/">Media Player Classic</a> hinzu'
        class AlwaysOnTop:
            name = "Immer im Vordergrund"
        class AudioDelayAdd10ms:
            name = "Audio Verzögerung +10ms"
        class AudioDelaySub10ms:
            name = "Audio Verzögerung -10ms"
        class BossKey:
            name = "Boss-Taste"
        class Close:
            name = "Datei schliessen"
        class DVDAngleMenu:
            name = "DVD Blickwinkel-Menü"
        class DVDAudioMenu:
            name = "DVD Audio-Menü"
        class DVDChapterMenu:
            name = "DVD Kapitel-Menü"
        class DVDMenuActivate:
            name = "DVD Menü aktivieren"
        class DVDMenuBack:
            name = "DVD Menü zurück"
        class DVDMenuDown:
            name = "DVD Menü runter"
        class DVDMenuLeave:
            name = "DVD Menü verlassen"
        class DVDMenuLeft:
            name = "DVD Menü links"
        class DVDMenuRight:
            name = "DVD Menü rechts"
        class DVDMenuUp:
            name = "DVD Menü hoch"
        class DVDNextAngle:
            name = "DVD Blickwinkel vorwärts"
        class DVDNextAudio:
            name = "DVD Audio vorwärts"
        class DVDNextSubtitle:
            name = "DVD Untertitel vorwärts"
        class DVDOnOffSubtitle:
            name = "DVD Untertitel An/Aus"
        class DVDPrevAngle:
            name = "DVD Blickwinkel zurück"
        class DVDPrevAudio:
            name = "DVD Audio zurück"
        class DVDPrevSubtitle:
            name = "DVD Untertitel zurück"
        class DVDRootMenu:
            name = "DVD Root-Menü"
        class DVDSubtitleMenu:
            name = "DVD Untertitel-Menü"
        class DVDTitleMenu:
            name = "DVD Titel-Menü"
        class DecreaseRate:
            name = "Geschwindigkeit verringern"
        class Exit:
            name = "Anwendung beenden"
        class FiltersMenu:
            name = "Filter Menü"
        class FrameStep:
            name = "Einzelbild vorwärts"
        class FrameStepBack:
            name = "Einzelbild zurück"
        class Fullscreen:
            name = "Vollbild"
        class FullscreenWOR:
            name = "Vollbild (w/o res.change)"
        class GoTo:
            name = "Gehe zu"
        class GroupDvdControls:
            name = "DVD Steuerung"
        class GroupExtendedControls:
            name = "Erweiterte Steuerung"
        class GroupMainControls:
            name = "Main Steuerung"
        class GroupViewModes:
            name = "Ansichten Steuerung"
        class IncreaseRate:
            name = "Geschwindigkeit erhöhen"
        class JumpBackwardKeyframe:
            name = "Rückwärts springen (Keyframe)"
        class JumpBackwardLarge:
            name = "Rückwärts springen (viel)"
        class JumpBackwardMedium:
            name = "Rückwärts springen (mittel)"
        class JumpBackwardSmall:
            name = "Rückwärts springen (gering)"
        class JumpForwardKeyframe:
            name = "Vorwärts springen (Keyframe)"
        class JumpForwardLarge:
            name = "Vorwärts springen (viel)"
        class JumpForwardMedium:
            name = "Vorwärts springen (mittel)"
        class JumpForwardSmall:
            name = "Vorwärts springen (gering)"
        class LoadSubTitle:
            name = "Untertitel laden"
        class Next:
            name = "Vorwärts"
        class NextAudio:
            name = "Audio vorwärts"
        class NextAudioOGM:
            name = "Audio vorwärts OGM"
        class NextPlaylistItem:
            name = "Playlisten Eintrag vorwärts"
        class NextSubtitle:
            name = "Untertitel vorwärts"
        class NextSubtitleOGM:
            name = "Untertitel vorwärts OGM"
        class OnOffSubtitle:
            name = "Untertitel An/Aus"
        class OpenDVD:
            name = "DVD öffnen"
        class OpenDevice:
            name = "Gerät öffnen"
        class OpenFile:
            name = "Datei öffnen"
        class Options:
            name = "Optionen"
        class Pause:
            name = "Pause"
        class Play:
            name = "Wiedergabe"
        class PlayPause:
            name = "Wiedergabe/Pause"
        class PlayerMenuLong:
            name = "Player Menü (lang)"
        class PlayerMenuShort:
            name = "Player Menü (kurz)"
        class PnSCenter:
            name = "Pan & Scan zentrieren"
        class PnSDecHeight:
            name = "Pan & Scan Decrease Höhe"
        class PnSDecSize:
            name = "Pan & Scan Decrease Größe"
        class PnSDecWidth:
            name = "Pan & Scan Decrease Breite"
        class PnSDown:
            name = "Pan & Scan runter"
        class PnSDownLeft:
            name = "Pan & Scan runter/links"
        class PnSDownRight:
            name = "Pan & Scan runter/rechts"
        class PnSIncHeight:
            name = "Pan & Scan Increase Höhe"
        class PnSIncSize:
            name = "Pan & Scan Increase Größe"
        class PnSIncWidth:
            name = "Pan & Scan Increase Breite"
        class PnSLeft:
            name = "Pan & Scan links"
        class PnSReset:
            name = "Pan & Scan Reset"
        class PnSRight:
            name = "Pan & Scan rechts"
        class PnSRotateAddX:
            name = "Pan & Scan Rotate X+"
        class PnSRotateAddY:
            name = "Pan & Scan Rotate Y+"
        class PnSRotateAddZ:
            name = "Pan & Scan Rotate Z+"
        class PnSRotateSubX:
            name = "Pan & Scan Rotate X-"
        class PnSRotateSubZ:
            name = "Pan & Scan Rotate Z-"
        class PnSUp:
            name = "Pan & Scan hoch"
        class PnSUpLeft:
            name = "Pan & Scan hoch/links"
        class PnSUpRight:
            name = "Pan & Scan hoch/rechts"
        class PnsRotateSubY:
            name = "Pan & Scan Rotate Y-"
        class PrevAudio:
            name = "Audio zurück"
        class PrevAudioOGM:
            name = "Audio zurück OGM"
        class PrevSubtitle:
            name = "Untertitel zurück"
        class PrevSubtitleOGM:
            name = "Untertitel zurück OGM"
        class Previous:
            name = "Zurück"
        class PreviousPlaylistItem:
            name = "Playlisten Eintrag zurück"
        class Properties:
            name = "Eigenschaften"
        class QuickOpen:
            name = "Schnelles Datei öffnen"
        class ReloadSubtitles:
            name = "Untertitel erneut laden"
        class ResetRate:
            name = "Geschwindigkeit zurücksetzen"
        class SaveAs:
            name = "Speichern als"
        class SaveImage:
            name = "Bild speichern"
        class SaveImageAuto:
            name = "Bild speichern (auto)"
        class SaveSubtitle:
            name = "Untertitel speichern"
        class Stop:
            name = "Stopp"
        class ToggleCaptionMenu:
            name = "Toggle Caption Menu"
        class ToggleCaptureBar:
            name = "Toggle Capture Bar"
        class ToggleControls:
            name = "Toggle Controls"
        class ToggleInformation:
            name = "Toggle Information"
        class TogglePlaylistBar:
            name = "Toggle Playlist Bar"
        class ToggleSeeker:
            name = "Toggle Seeker"
        class ToggleShaderEditorBar:
            name = "Toggle Shader Editor Bar"
        class ToggleStatistics:
            name = "Toggle Statistics"
        class ToggleStatus:
            name = "Toggle Status"
        class ToggleSubresyncBar:
            name = "Toggle Subresync Bar"
        class VidFrmDouble:
            name = "Video Frame doppelt"
        class VidFrmHalf:
            name = "Video Frame halb"
        class VidFrmInside:
            name = "Video Frame Inside"
        class VidFrmNormal:
            name = "Video Frame normal"
        class VidFrmOutside:
            name = "Video Frame Outside"
        class VidFrmStretch:
            name = "Video Frame Stretch"
        class ViewCompact:
            name = "Anzeige Kompakt"
        class ViewMinimal:
            name = "Anzeige Minimal"
        class ViewNormal:
            name = "Anzeige Normal"
        class VolumeDown:
            name = "Lautstärke leiser"
        class VolumeMute:
            name = "Lautstärke Stummschaltung"
        class VolumeUp:
            name = "Lautstärke lauter"
        class Zoom100:
            name = "Zoom 100%"
        class Zoom200:
            name = "Zoom 200%"
        class Zoom50:
            name = "Zoom 50%"
    class NetworkReceiver:
        name = "Netzwerk Ereignis Empfänger"
        description = 'Empfängt Ereignisse von einem "Netzwerk Ereignis Sender" Plugin.'
        eventPrefix = "Ereignis Prefix:"
        password = "Passwort:"
        port = "Port:"
    class NetworkSender:
        name = "Netzwerk Ereignis Sender"
        description = 'Sendet Ereignisse zu einem "Netzwerk Ereignis Empfänger" Plugin über das TCP/IP Protokoll.'
        password = "Passwort:"
        securityBox = "Sicherheit"
        tcpBox = "TCP/IP Einstellungen"
    class Serial:
        name = "Serieller Anschluss"
        description = "Allgemeine Kommunikation über einen seriellen Anschluss."
        baudrate = "Bits pro Sekunde:"
        bytesize = "Datenbits:"
        encoding = "Zeichenkodierung:"
        eventPrefix = "Ereignis-Prefix"
        flowcontrol = "Flusssteuerung:"
        generateEvents = "Generiere Ereignisse bei eintreffenden Daten"
        handshakes = [
            "Keine",
            "Xon / Xoff",
            "Hardware",
        ]
        parities = [
            "Keine",
            "Ungerade",
            "Gerade",
        ]
        parity = "Parität:"
        port = "Anschluss:"
        stopbits = "Stopbits:"
        terminator = "Endzeichen:"
        class Read:
            name = "Lese"
            read_all = "Lese soviele Zeichen wie momentan verfügbar sind."
            read_some = "Lese genau diese Anzahl an Zeichen:"
            read_time = "und warte maximal diese Anzahl an Millisekunden auf sie:"
        class Write:
            name = "Sende"
    class Speech:
        name = "Sprachausgabe"
        description = "Verwendet die Microsoft Speech API (SAPI) um Texte in Sprache zu wandeln."
        class TextToSpeech:
            name = "Text in Sprache"
            description = "Verwendet die Microsoft Speech API (SAPI) um Texte in Sprache zu wandeln."
            buttonInsertDate = "Datum einfügen"
            buttonInsertTime = "Zeit einfügen"
            errorCreate = "Kann Sprachobjekt nicht herstellen"
            errorNoVoice = "Die Stimme mit dem Namen %s ist nicht verfügbar"
            fast = "Schnell"
            label = "Spreche: %s"
            labelRate = "Geschwindigkeit:"
            labelVoice = "Stimme:"
            labelVolume = "Lautstärke:"
            loud = "Laut"
            normal = "Normal"
            silent = "Leise"
            slow = "Langsam"
            textBoxLabel = "Text"
            voiceProperties = "Spracheigenschaften"
    class SysTrayMenu:
        name = "System Tray Menü"
        description = "Ermöglicht es das Tray-Menü von EventGhost um eigene Menü-Einträge zu erweitern."
        addBox = "Hinzufügen:"
        addItemButton = "Menüeintrag"
        addSeparatorButton = "Trennlinie"
        deleteButton = "Entfernen"
        editEvent = "Ereignis:"
        editLabel = "Beschriftung:"
        eventHeader = "Ereignis"
        labelHeader = "Beschriftung"
        unnamedEvent = "Ereignis%s"
        unnamedLabel = "Neuer Menü-Eintrag %s"
    class TestPatterns:
        name = "Testbild"
        description = "Ermöglicht die Anzeige einer Reihe von Testbildern."
        aspectRatio = "Seitenverhältnis:"
        aspectRatios = [
            "1:1 Pixel-Zuordnung",
            "4:3 Vollbild",
            "16:9 Vollbild",
            "4:3 Vollbild nach ITU-R BT.601 PAL",
            "16:9 Vollbild nach ITU-R BT.601 PAL",
        ]
        backgroundColour = "Hintergrundfarbe:"
        coverage = "Abdeckung (Prozent):"
        display = "Bildschirm:"
        dotDiameter = "Durchmesser:"
        firstColour = "Erste Farbe:"
        foregroundColour = "Vordergrundfarbe:"
        lastColour = "Letzte Farbe:"
        lineSize = "Linienstärke:"
        makeDoubleBars = "Doppelte Balken"
        numElements = "Elementanzahl:"
        numHorizontalElements = "Anzahl horizontaler Elemente:"
        numVerticalElements = "Anzahl vertikaler Elemente:"
        numberFont = "Nummer Zeichensatz:"
        orientation = "Ausrichtung:"
        orientations = [
            "horizontal",
            "vertical",
        ]
        radius1 = "Radius:"
        radius2 = "% (0=ganzer Bildschirm)"
        secondColour = "Zweite Farbe:"
        showNumbers = "Zeige Nummern"
        useAntiAlias = "Verwende Anti-Aliasing"
        class Bars:
            name = "Balken"
        class Checkerboard:
            name = "Schachbrett"
        class Close:
            name = "Schließen"
        class Dots:
            name = "Punkte"
        class Focus:
            name = "Fokus"
        class Geometry:
            name = "Geometrie"
        class Grid:
            name = "Gitter"
        class IreWindow:
            name = "IRE Fenster"
        class Lines:
            name = "Linien"
        class SetDisplay:
            name = "Anzeige setzen"
        class SiemensStar:
            name = "Siemensstern"
    class USBRFID:
        description = "<rst>\nEmpfängt Codes ELV USB/RFID-Interface.\n\n|\n\n|productImage|_\n\n`Direct shop link <http://www.elv.de/output/controller.aspx?cid=74&detail=10&detail2=28049>`__\n\n.. |productImage| image:: picture.jpg\n.. _productImage: http://www.elv.de/ "
        duration = "Dauer"
        errorFind = "USB/RFID-Interface wurde nicht gefunden"
        class Buzzer:
            name = "Piepton"
            description = "Piepton einschalten"
            labelFormat = "Piepton für {0}0 ms einschalten"
        class GreenLED:
            name = "Grüne LED"
            description = "Grüne LED einschalten"
            labelFormat = "Grüne LED für {0}0 ms einschalten"
        class RedLED:
            name = "Rote LED"
            description = "Rote LED einschalten"
            labelFormat = "Rote LED für {0}0 ms einschalten"
    class USB_UIRT:
        name = "USB-UIRT"
        blinkRx = "Blinke bei Empfang"
        blinkTx = "Blinke beim Senden"
        irReception = "IR Empfang"
        legacyCodes = "Generiere UIRT2-kompatible Ereignisse"
        notFound = "<unbekannt>"
        redIndicator = "Funktion der roten Anzeige-LED"
        stopCodes = "Akzeptiere kurze Wiederholsequenzen als fortdauernde Ereignisse"
        uuFirmDate = "Firmware Datum: "
        uuFirmVersion = "Firmware Version: "
        uuInfo = "USB-UIRT Information"
        uuProtocol = "Protokoll Version: "
        class TransmitIR:
            name = "Sende IR"
            description = "Sendet eine IR-Code durch das USB-UIRT Gerät."
            infinite = "unendlich"
            irCode = "IR-Code:"
            learnButton = "Lerne IR-Code..."
            repeatCount = "Wiederholungen:"
            wait1 = "Warte auf:"
            wait2 = "ms IR Inaktivität vor Aussendung"
            zone = "Zone:"
            zoneChoices = (
                "Alle",
                "Anschlussbuchse R-Kontakt",
                "Anschlussbuchse L-Kontakt",
                "Interner Sender",
            )
            class LearnDialog:
                acceptBurstButton = "Akzeptiere Signalfolge"
                forceRaw = "Lernen im RAW-Modus erzwingen"
                frequency = "Frequenz"
                helpText = "1. Lassen Sie die Fernbedienung aus einer \nEntfernung von ungefähr 15 cm (oder auch weniger)\nauf die Vorderseite des USB-UIRT zeigen.\n\n2. DRÜCKEN und HALTEN Sie die gewünschte Taste\nder Fernbedienung, bis das Lernen abgeschlossen ist.\n"
                progress = "Lern-Fortschritt"
                signalQuality = "Signal"
                title = "Lerne IR-Code"
    class Webserver:
        name = "Webserver"
        description = "Ein kleiner Webserver, mit dem Ereignisse durch HTML-Webseiten generiert werden können."
        documentRoot = "Datenverzeichnis:"
        eventPrefix = "Ereignis Prefix:"
        port = "TCP/IP Port:"
    class X10:
        name = "X10 Fernbedienung"
        description = "<rst>\nPlugin für X10 kompatible Funkfernbedienungen.\n\nDies beinhaltet Fernbedienungen wie:\n\n* `ATI Remote Wonder \n  <http://www.ati.com/products/remotewonder/index.html>`_\n* `ATI Remote Wonder PLUS \n  <http://www.ati.com/products/remotewonderplus/index.html>`_\n* `SnapStream Firefly \n  <http://www.snapstream.com/products/firefly/>`_\n* `NVIDIA Personal Cinema Remote \n  <http://www.nvidia.com/object/feature_PC_remote.html>`_\n* `Marmitek PC Control \n  <http://www.marmitek.com/>`_\n* `Pearl Q-Sonic Master Remote 6in1 \n  <http://www.pearl.de/product.jsp?pdid=PE4444&catid=1601&vid=916&curr=DEM>`_\n* `Niveus PC Remote Control \n  <http://www.niveusmedia.com/>`_\n* Medion RF Remote Control\n* Packard Bell RF MCE Remote Control OR32E\n"
        allButton = "&Alle"
        errorMesg = "Kein X10 Empfänger gefunden!"
        idBox = "Aktivierte IDs:"
        noneButton = "&Keine"
        remoteBox = "Fernbedienungstyp:"
        usePrefix = "Ereignis-Prefix:"
