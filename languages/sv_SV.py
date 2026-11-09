class General:
    apply = "Verkställ"
    autostartItem = "Autostart"
    browse = "Bläddra..."
    cancel = "Avbryt"
    choose = "Välj"
    configTree = "Konfigurationsträd"
    deleteLinkedItems = "Minst ett objekt utanför din markering refererar till ett objekt i din markering. Om du fortsätter att ta bort markeringen, kommer inte det refererande objektet att fungera längre.\n\nÄr du säker att du vill ta bort markeringen?"
    deleteManyQuestion = "Detta segment har %s subsegment.\nÄr du säker att du vill ta bort alla?"
    deletePlugin = "Detta plugin används av en eller flera actions i din onfguraton.\nDu ksn inte ts bort det innan alla actions som användet detta plugin har tagits bort."
    deleteQuestion = "Är du säker att du vill ta bort detta objekt"
    help = "&Hjälp"
    noOptionsAction = "Denna åtgärd har inga inställningar."
    noOptionsPlugin = "Detta plugin har inga inställningar."
    ok = "OK"
    pluginLabel = "Plugin: %s"
    unnamedEvent = "<icke namngiven händelse>"
    unnamedFile = "<icke namngiven fil>"
    unnamedFolder = "<icke namngiven katalog>"
    unnamedMacro = "<icke namngivet makro>"
class MainFrame:
    onlyLogAssigned = "&Logga endast tilldelade och aktiverade händelser"
    class Logger:
        caption = "Log"
        descriptionHeader = "Beskrivning"
        timeHeader = "Tid"
        welcomeText = "---> Välkommen till EventGhost <---"
    class Menu:
        About = "&Om EventGhost"
        AddPlugin = "Lägg till Plugin"
        Apply = "Verkställ"
        CheckUpdate = "Sök efter uppdateringar nu..."
        ClearLog = "Rensa Log"
        Close = "&Stäng"
        CollapseAll = "&Fäll ihop alla"
        ConfigurationMenu = "&Konfiguration"
        Copy = "&Kopiera"
        Cut = "K&lipp ut"
        Delete = "&Ta bort"
        Disabled = "Inaktivera objekt"
        Configure = "Konfigurera objekt"
        EditMenu = "&Redigera"
        Execute = "Exekvera objekt"
        Exit = "&Avsluta"
        ExpandAll = "&Expandera alla"
        ExpandOnEvents = "Markera automatiskt vid händelse"
        ExpandTillMacro = "Expandera automatskt endast till makro"
        Export = "Exportera..."
        FileMenu = "&Arkiv"
        Find = "&Sök..."
        FindNext = "Sök &Nästa"
        HelpMenu = "&Hjälp"
        HideShowToolbar = "Verktygsfält"
        Import = "Importera..."
        LogActions = "Logga händelser"
        LogMacros = "Logga Makron"
        LogTime = "Logga tid"
        New = "&Ny"
        AddAction = "Lägg till åtgärd"
        AddEvent = "Lägg till händelse"
        AddFolder = "Lägg till Katalog"
        AddMacro = "Lägg till Makro"
        Open = "&Öppna..."
        Options = "&Inställningar"
        Paste = "&Klistra in"
        Redo = "&Upprepa"
        Rename = "Byt namn"
        Reset = "Reset"
        Save = "&Spara"
        SaveAs = "&Spara som..."
        SelectAll = "Välj &alla"
        Undo = "&Ångra"
        ViewMenu = "Visa"
        WebForum = "Support forum"
        WebHomepage = "Hemsida"
        WebWiki = "Wikipedia"
    class SaveChanges:
        mesg = "Filen har ändrats\n\nVill du spara ändringarna?"
        title = "Spara ändringar?"
    class TaskBarMenu:
        Exit = "Avsluta"
        Hide = "Göm EventGhost"
        Show = "Visa EventGhost"
    class Tree:
        caption = "Konfiguration"
class Error:
    FileNotFound = 'Det går inte att hitta filen "%s"'
    InAction = 'Fel i åtgärd: "%s"'
    pluginLoadError = "Fel vid laddning av plugin %s."
    pluginNotActivated = 'Plugin "%s" är inte aktiverat'
    pluginStartError = "Fel vid start av plugin: %s"
class CheckUpdate:
    ManErrorMesg = "Det gick inte att hämta information från EventGhosts hemsida\n\nVänligen försök igen senare."
    ManErrorTitle = "Fel vid sökning efter uppdatering"
    ManOkMesg = "Detta är den senaste versionen av EventGhost."
    ManOkTitle = "Det finns ingen senare version"
    downloadButton = "Besök nerladdningssidan"
    newVersionMesg = "En senare version av EventGhost finns tillgänglig\n\n	Din version:	%s\n	Senaste versionen	%s\n\nVill du besöka nerladdningssidan nu?"
    title = "Ny EventGhost-version finns tillgänglig..."
    waitMesg = "Vänligen vänta medan EventGhost mottager uppdateringsinformation."
class AddActionDialog:
    descriptionLabel = "Beskrivning"
    title = "Välj en åtgärd att lägga till..."
class AddPluginDialog:
    author = "Författare:"
    descriptionBox = "Beskrivning"
    externalPlugins = "Extern utrustning"
    noInfo = "Det finns ingen information tillgänglig."
    noMultiload = "Detta plugin stödjer inte flera instaser. Du har redan en instans av detta plugin i din konfiguration."
    noMultiloadTitle = "Flera instanser inte möjliga"
    otherPlugins = "Övrigt"
    programPlugins = "Programkontroll"
    remotePlugins = "Mottagare"
    title = "Välj ett plugin att lägga till..."
    version = "Version:"
class OptionsDialog:
    CheckUpdate = "Sök efter senare versioner vid programstart"
    HideOnClose = "Göm huvudfönstret om stängboxen trycks."
    HideOnStartup = "Göm vid programstart"
    LanguageGroup = "Språk"
    StartGroup = "Vid programstart"
    StartWithWindows = "Starta vid Windows-uppstart"
    Tab1 = "Allmänt"
    Title = "Inställningar"
    UseAutoloadFile = "Autoladda fil"
    Warning = "Språkändring kräver omstart för att verkställas."
    confirmDelete = "Bekräfta borttagning av träd-objekt"
    limitMemory1 = "Begränsa minnesallokeringen medans minimerad till"
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "&Matcha gemener/VERSALER"
    direction = "Riktning"
    down = "&Ner"
    findButton = "&Sök Nästa"
    notFoundMesg = '"%s" kunde inte hittas.'
    searchLabel = "&Hitta:"
    searchParameters = "Sök även åtgärdsparametrar"
    title = "Sök"
    up = "&Upp"
    wholeWordsOnly = "&Matcha endast hela ord"
class AboutDialog:
    Author = "Författare: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "Om EventGhost"
    Version = "Version: %s (build %s)"
    tabAbout = "Om"
    tabLicense = "Licensavtal"
    tabSpecialThanks = "Speciellt tack"
    tabSystemInfo = "Systeminformation"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Här hittar du åtgärder som kontrollerar grundläggande funktioner i EventGhost"
        class AutoRepeat:
            name = "Repetera automatiskt aktuellt makro"
            description = "Gör det makro där detta kommando läggs till till ett automatisk repeterande makro."
            seconds = "sekunder"
            text1 = "Starta första repetitionen efter"
            text2 = "med en repetition varje"
            text3 = "Öka repetitionen nästa"
            text4 = "till en repetition varje"
        class Comment:
            name = "Kommentar"
            description = "En action som inte gör någonting, som kan användas för att kommentera din konfiguration"
        class DisableItem:
            name = "Avaktiverar en post"
            description = "Avaktiverar en post"
            label = "Avaktivera: %s"
            text1 = "Välj den post som ska avaktiveras:"
        class EnableExclusive:
            name = "Exklusivt aktivera en katalog/ett makro"
            description = "Aktivera specificerad katalog eller makro i din konfiguration, men avaktivera alla andra kataloger och makron som är syskon på samma nivå i denna del-gren i trädet."
            label = "Aktivera exklusivitet: %s"
            text1 = "Välj den katalog/makro som ska aktiveras:"
        class EnableItem:
            name = "Aktivera en enhet"
            description = "Aktiverar en enhet i trädet"
            label = "Aktivera: %s"
            text1 = "Välj den enhet som ska aktiveras:"
        class FlushEvents:
            name = "Töm händelser"
            description = '"Töm händelserna" tömmer alla händelser som för tillfället finns i åtgärdskön. Det är användbart om ett makro som tar lång tid på sig, och åtgärder har köats.\n\n<p><b>Exampel:</b> Du har ett uppstartsmakro som tar lång tid, låt säga 90 sekunder. Användaren ser ingenting förrän projektorn startas, vilket tar 60 sekunder. Det är hög sannolikhet att han/hon trycker på en fjärrkontroll som startar ett makro flera gånger efter varann, vilket orsakar att den långa åtgärden kör flera gånger. Om du då placerar en "Töm händelser" kommando i slutet av ditt makro, kommer alla överflödiga knapptryck att ignoreras.\n'
        class JumpIf:
            name = "Hoppa om"
            description = "Hoppar till ett annat makro, om det specificerade python-uttrycket returneras sant."
            label1 = "Om %s gå till %s"
            label2 = "Om %s gosub %s"
            mesg1 = "Välj makrot..."
            mesg2 = "Välj det makro som ska startas om villkoret är sant."
            text1 = "Om:"
            text2 = "Gå till:"
            text3 = "återvänd efter körning"
        class JumpIfLongPress:
            name = "Hoppa vid långt tryck"
            description = "Hoppar till ett annat makro, om en knapp på en fjärrkontroll trycks ner längre än den konfigurerade tiden."
            label = "Om knappen är nedtryckt %s sec, gå till: %s"
            text1 = "Om knappen är nedtryckt längre än"
            text2 = "sekunder,"
            text3 = "hoppa till:"
            text4 = "Välj makro..."
            text5 = "Välj det makro som ska triggas om när det kommer ett långt tryck."
        class NewJumpIf:
            name = "Hoppa"
            description = "Hoppar till ett annat makro, om det specificerade villkoret uppfylls."
            choices = [
                "senaste åtgärden lyckades",
                "senaste åtgärden misslyckades",
                "alltid",
            ]
            labels = [
                'Om villkoret uppfylls, hoppa till "%s"',
                'Om villkoret inte uppfylls, hoppa till "%s"',
                'Hoppa till "%s"',
                'Om villkoret uppfylls, hoppa till "%s" och återvänd',
                'Om villkoret inte uppfylls, hoppa till "%s" och återvänd',
                'Hoppa till "%s" och återvänd',
            ]
            mesg1 = "Välj makro..."
            mesg2 = "Välj det makro som ska köras, om villkoret uppfylls."
            text1 = "Om:"
            text2 = "Hoppa till:"
            text3 = "och återvänd efter körning"
        class PythonCommand:
            name = "Python-uttryck"
            description = "Kör ett enstaka Python-uttryck"
            parameterDescription = "Python-uttryck:"
        class PythonScript:
            name = "Python-skript"
            description = "Python-skript"
        class ShowOSD:
            name = "Visa OSD"
            description = "Visar en enkel på skärmen visning."
            alignment = "Placering:"
            alignmentChoices = [
                "Uppe till vänster",
                "Uppe till höger",
                "Nere till vänster",
                "Nere till höger",
                "Mitten av skärmen",
                "Nere i mitten",
                "Uppe i mitten",
                "Till vänster i mitten",
                "Till höger i mitten",
            ]
            display = "Visa på skärm:"
            editText = "Text som ska visas:"
            label = "Visa OSD: %s"
            osdColour = "Färg:"
            osdFont = "Teckensnitt"
            outlineFont = "Bakgrundsfärg"
            wait1 = "Göm efter"
            wait2 = "sekunder (0 = aldrig)"
            xOffset = "Horisontell offset X:"
            yOffset = "Vertikal offset Y:"
        class StopIf:
            name = "Stoppa om"
            description = "Stoppar körningen av det aktuella makrot, om det speciella Python-villkoret uppfylls."
            label = "Stoppa om %s"
            parameterDescription = "Python-villkor:"
        class StopProcessing:
            name = "Stoppa detta event"
            description = "Stoppa detta event"
        class TriggerEvent:
            name = "Trigga Event"
            description = "Genererar ett event"
            labelWithTime = 'Trigga event "%s" efter %.2f sekunder'
            labelWithoutTime = 'Trigga event "%s"'
            text1 = "Sträng som ska skickas:"
            text2 = "Fördröjning:"
            text3 = "sekuder. (0 = omedelbart)"
        class Wait:
            name = "Vänta ett tag"
            description = "Vänta ett tag"
            label = "Vänta: %s sek"
            seconds = "sekunder"
            wait = "Vänta"
    class System:
        name = "System"
        description = "Kontrollerar olika delar av systemet, så som ljudkortet, grafikkortet etc."
        forced = "Tvingad: %s"
        forcedCB = "Tvinga stänga alla program"
        class ChangeDisplaySettings:
            name = "Ändra skärminställningar"
            description = "Ändra skärminställningar"
        class ChangeMasterVolumeBy:
            name = "Ändra huvudvolymen"
            description = "Ändra huvudvolymen"
            text1 = "Ändra huvudvolymen med"
            text2 = "procent."
        class Execute:
            name = "Starta applikation"
            description = "Startar en körbar fil."
            FilePath = "Sökväg till filen:"
            Parameters = "kommandorads inställningar:"
            ProcessOptions = (
                "Realtid",
                "Mer än normalt",
                "Normalt",
                "Mindre än normalt",
                "Overksam",
            )
            ProcessOptionsDesc = "Processprioritet:"
            WaitCheckbox = "Vänta tills applikationen är avslutad innan fortsättning"
            WindowOptions = (
                "Normal",
                "Minimerad",
                "Maximerad",
                "Dold",
            )
            WindowOptionsDesc = "Fönsterinställningar"
            WorkingDir = "Arbetsmapp:"
            browseExecutableDialogTitle = "Välj program"
            browseWorkingDirDialogTitle = "Välj arbetsmapp"
            label = "Starta Programmet: %s"
        class Hibernate:
            name = "Sätt daton i viloläge"
            description = "Denna funktionen sätter datorn i viloläge"
        class LockWorkstation:
            name = "Lås datorn"
            description = "Denna funktionen låser datorn, samma som att trycka Ctrl+Alt+Del och trycka lås dator."
        class LogOff:
            name = "Logga ur aktuell användare"
            description = "Stänger ner alla processer och loggar ur aktuell användare"
        class MonitorGroup:
            name = "Skärm"
            description = "Dessa åtgärder kontrollerar skärmen."
        class MonitorPowerOff:
            name = "Stäng skärmen"
            description = "Sätter skärmen i strömspar-läge"
        class MonitorPowerOn:
            name = "Sätt på skärmen"
            description = "Sätter på skärmen från strömspar-läge, stänger även av skärmsläckare."
        class MonitorStandby:
            name = "Sätt skärmen i stand-by-läge"
            description = "Sätt skärmen i stand-by-läge"
        class MuteOff:
            name = "Sätt på ljudet"
            description = "Sätter på ljudet"
        class MuteOn:
            name = "Stäng av ljudet"
            description = "Stänger av ljudet"
        class OpenDriveTray:
            name = "Öppna/Stäng CD/DVD-enheter"
            description = "Öppnar eller stänger luckan på  CD/DVD-enheter."
            driveLabel = "Enhet:"
            labels = [
                "Toggla luckan på enhet: %s",
                "Öppna luckan på enhet: %s",
                "Stäng luckan på enhet: %s",
            ]
            options = [
                "Ändrar mellan öppen och stängd lucka",
                "Öppnar luckan",
                "Stänger luckan",
            ]
            optionsLabel = "Välj händelse"
        class PlaySound:
            name = "Spela ljud"
            description = "Spelar upp ett ljud"
            fileMask = "Wav-filer (*.WAV)|*.wav|Alla filer (*.*)|*.*"
            text1 = "Sökväg till ljudfilen:"
            text2 = "Vänta tills slutet"
        class PowerDown:
            name = "Stäng av datorn"
            description = "Stänger av datorn."
        class PowerGroup:
            name = "Strömhantering"
            description = "Dessa åtgärder stänger av, startar om eller försätter datorn i viloläge. Det går också att låsa datorn samt logga ut användare."
        class Reboot:
            name = "Starta om"
            description = "Starta om datorn"
        class RegistryChange:
            name = "Ändra i registret"
            description = "Ändra värden i windows-registret."
            actions = (
                "Skapa eller ändra",
                "Ändra om redan finns",
                "Ta bort",
            )
            labels = (
                'Ändra "%s" till "%s"',
                'Ändra "%s" till "%s" om det redan finns ett värde',
                'Ta bort "%s"',
            )
        class RegistryGroup:
            name = "Registret"
            description = "Frågar eller ändrar värden i windows-registret."
            actionText = "Åtgärd:"
            chooseText = "Välj registernyckel:"
            defaultText = "(Standard)"
            keyOpenError = "Fel vid öppning av registernyckel"
            keyText = "Nyckel:"
            keyText2 = "Nyckel"
            newValue = "Nytt värde:"
            noKeyError = "Ingen nyckel angiven"
            noNewValueError = "Inget värde angivet"
            noSubkeyError = "Ingen undernyckel angiven"
            noTypeError = "Ingen typ angiven "
            noValueNameError = "Inget värde angivet"
            noValueText = "Värdet hittades inte"
            oldType = "Nuvarande typ:"
            oldValue = "Nuvarande värde:"
            typeText = "Typ:"
            valueChangeError = "Fel vid ändring av värde"
            valueName = "Värdenamn:"
            valueText = "Värde:"
        class RegistryQuery:
            name = "Fråga registret"
            description = "Fråga registret och få tillbaka värdet"
            actions = (
                "kontrollera om det finns",
                "returnera resultat",
                "jämför med",
            )
            labels = (
                'Kontrollera om "%s" finns',
                'Returnera "%s"',
                'Jämför "%s" med %s',
            )
        class ResetIdleTimer:
            name = "Nollställ Idle-timern"
            description = "Nollställ Idle-timern"
        class SetClipboard:
            name = "Kopiera sträng till utklipp"
            description = "Kopierar sträng till utklipp"
            error = "Kan inte öppna utklipp"
        class SetDisplayPreset:
            name = "Ställ primär bildskärm"
            description = "Ställ primär bildskärm"
            fields = (
                "Enehet",
                "Vänster",
                "Topp",
                "Bredd",
                "Höjd",
                "Frekvens",
                "Färgdjup",
                "Bifogad",
                "Primär",
                "Flaggor",
            )
            query = "Nuvarande bildskärmsinställningar"
        class SetIdleTime:
            name = "Ställ Idle-tid"
            description = "Ställ Idle-tid"
            label1 = "Vänta"
            label2 = "sekunder innan idle triggas"
        class SetMasterVolume:
            name = "Ställ huvudvolymen"
            description = "Ställ huvudvolymen"
            text1 = "Ställ huvudvolymen till"
            text2 = "procent."
        class SetSystemIdleTimer:
            name = "Ställ systemets Idle-timer"
            description = "Ställ systemets Idle-timer"
            choices = [
                "Avaktivera systemets Idle-timer",
                "Avaktivera systemets Idle-timer",
            ]
            text = "Välj alternativ:"
        class SetWallpaper:
            name = "Ändra bakgrundsbild"
            description = "Ändra bakgrundsbild"
            choices = (
                "Centrerad",
                "Sida vid sida",
                "Anpassad",
            )
            fileMask = "Alla bild-filer|*.jpg;*.bmp;*.gif|All Files (*.*)|*.*"
            text1 = "Sökväg till bilden:"
            text2 = "Placering:"
        class ShowPicture:
            name = "Visa bild"
            description = "Visar en bild"
            allFiles = "Alla filer"
            allImageFiles = "Alla bild-filer"
            display = "Skärm"
            path = "Sökväg till bilden"
        class SoundGroup:
            name = "Ljudkort"
            description = "Kontrollera inställningarna för ljudkortet"
        class Standby:
            name = "Sätt datorn i stand-by"
            description = "Sätt datorn i stand-by"
        class StartScreenSaver:
            name = "Starta skärmsläckaren"
            description = "Startar skärmsläckaren."
        class ToggleMute:
            name = "Ändra Mute"
            description = "Ändra Mute"
        class WakeOnLan:
            name = "Wake on LAN"
            description = "Starta en dator genom Wake on LAN (WOL)"
            parameterDescription = "MAC-adress som ska väckas:"
    class Window:
        name = "Fönster"
        description = "Åtgärder som kan kontrollera fönster, så som att hitta ett specifikt fönster, flytta, ändra storlek och skicka knapptryckningar."
        class BringToFront:
            name = "Visa överst"
            description = "Lägger det specificeraade fönstret överst"
        class Close:
            name = "Stäng"
            description = "Stänger ett fönster"
        class FindWindow:
            name = "Hitta ett fönster"
            description = 'Letar efter ett fönster, som senare kan användas för andra fönsteråtgärder i makrot.\n\n<p>Om ett makro inte har "Hitta ett fönster" åtgärder, kommer alla fönsteråtgärder påverka det fönster som har fokus.'
            drag1 = "Drag mig till\nett fönster."
            drag2 = "Flytta mig nu\ntill ett fönster."
            hide_box = "Göm EventGhost under dragning"
            invisible_box = "Leta även efter osynliga fönster"
            label = "Hitta fönster: %s"
            label2 = "Hitta det främsta fönstret"
            matchNum1 = "Skicka endast tillbaka"
            matchNum2 = ":e träff"
            onlyFrontmost = "Matcha endast det främsta fönstret"
            options = (
                "Program:",
                "Fönsternamn:",
                "Fönsterklass:",
                "Namn på underfönster:",
                "Underklass:",
            )
            refresh_btn = "&Uppdatera"
            stopMacro = [
                "Stoppa makro om målet inte hittas",
                "Stoppa makro om målet hittas",
                "Stoppa aldrig makrot",
            ]
            testButton = "Testa"
            wait1 = "Vänta upp till"
            wait2 = "sekunder för att fönstret visas"
        class Maximize:
            name = "Maximera"
            description = "Maximera"
        class Minimize:
            name = "Minimera"
            description = "Minimera"
        class MoveTo:
            name = "Absolut flyttning"
            description = "Absolut flyttning"
            label = "Flytta fönster till %s"
            text1 = "Ställ horisontell position X till"
            text2 = "pixlar"
            text3 = "Ställ vertikal position Y till"
            text4 = "pixlar"
        class Resize:
            name = "Ändra storlek"
            description = "Ändrar ett fönsters storlek till specificerad storlek."
            label = "Ändra storlek till %s, %s"
            text1 = "Sätt bredd till"
            text2 = "pixlar"
            text3 = "Sätt höjd till"
            text4 = "pixlar"
        class Restore:
            name = "Återskapa"
            description = "Återskapa"
        class SendKeys:
            name = "Emulera knapptryck"
            description = 'Denna åtgärd emulerar knapptryckningar för att kontrollera andra program.\nSkriv bara in den text du vill i textrutan\n\n<p>\nFör att emulera specialknappar, måste du innesluta ett nyckelord inom måsvingar "{ }"\nTill exempel om du vill knappkombinationen Ctrl och V skriver du <b>{Ctrl+V}</b>\nDet går att komibnera fler knapptryckningar så som: <b>{Shift+Ctrl+F1}</b>\n<p>\nVissa tangenter skiljer mellan vänster och höger sida av tangentbordet, så kan dom börja\nmed ett "L" eller ett "R", så som Windows-tangenten:\n<b>{Win}</b> or <b>{LWin}</b> or <b>{RWin}</b>\n<p>\nHär följer en lista på andra nyckelord som EventGhost kan hantera:\n<br>\n<b>{Ctrl}</b> eller <b>{Control}<br>\n{Shift}<br>\n{Alt}<br>\n{Return}</b> eller <b>{Enter}<br>\n{Back}</b> eller <b>{Backspace}<br>\n{Tab}</b> eller <b>{Tabulator}<br>\n{Esc}</b> eller <b>{Escape}<br>\n{Spc}</b> eller <b>{Space}<br>\n{Up}<br>\n{Down}<br>\n{Left}<br>\n{Right}<br>\n{PgUp}</b> eller <b>{PageUp}<br>\n{PgDown}</b> eller <b>{PageDown}<br>\n{Home}<br>\n{End}<br>\n{Ins}</b> eller <b>{Insert}<br>\n{Del}</b> eller <b>{Delete}<br>\n{Pause}<br>\n{Capslock}<br>\n{Numlock}<br>\n{Scrolllock}<br>\n{F1}, {F2}, ... , {F24}<br>\n{Apps}</b> (Detta är menyknappen som sitter brevid den högra windows-tangenten)<b><br>\n<br>\n</b>Detta är knapparna på det numeriska tangentbordet:<b><br>\n{Divide}<br>\n{Multiply}<br>\n{Subtract}<br>\n{Add}<br>\n{Decimal}<br>\n{Numpad0}, {Numpad1}, ... , {Numpad9}</b>\n'
            insertButton = "&Lägg in"
            specialKeyTool = "Specialknapps verktyg"
            textToType = "Text som ska skickas:"
            useAlternativeMethod = "Använd alternativ metod för att emulera knapptryck"
            class Keys:
                backspace = "Sudda"
                context = "Menyknapp"
                delete = "Delete"
                down = "Ner"
                end = "End"
                enter = "Enter"
                escape = "Escape"
                home = "Home"
                insert = "Insert"
                left = "Vänster"
                num0 = "Numeriskt tangentbord 0"
                num1 = "Numeriskt tangentbord 1"
                num2 = "Numeriskt tangentbord 2"
                num3 = "Numeriskt tangentbord 3"
                num4 = "Numeriskt tangentbord 4"
                num5 = "Numeriskt tangentbord 5"
                num6 = "Numeriskt tangentbord 6"
                num7 = "Numeriskt tangentbord 7"
                num8 = "Numeriskt tangentbord 8"
                num9 = "Numeriskt tangentbord 9"
                numAdd = "Numeriskt tangentbord +"
                numDecimal = "Numeriskt tangentbord ,"
                numDivide = "Numeriskt tangentbord /"
                numMultiply = "Numeriskt tangentbord *"
                numSubtract = "Numeriskt tangentbord -"
                pageDown = "Ner"
                pageUp = "Upp"
                returnKey = "Return"
                right = "Höger"
                space = "Mellanslag"
                tabulator = "Tab"
                up = "Upp"
                win = "Windows-tangenten"
        class SendMessage:
            name = "Skicka meddelande"
            description = "Använder Windows-api:et SendMessage för att skicka ett specifikt meddelande till ett fönster. Det går också att använda PostMessage om så önskas."
            text1 = "Använd PostMessage istället för SendMessage"
        class SetAlwaysOnTop:
            name = "Sätt alltid överst"
            description = "Sätt alltid överst"
            actions = (
                "Ta bort alltid överst",
                "Sätt alltid överst",
                "Toggla alltid överst",
            )
            radioBox = "Välj händelse:"
    class Mouse:
        name = "Mus"
        description = "Åtgärder som kontrollerar muspekaren."
        class GoDirection:
            name = "Flytta musen åt ett håll"
            description = "Flytta musen åt ett håll"
            label = "Flytta musen åt %.2f°"
            text1 = "Riktning som muspekaren ska flyttas "
            text2 = "(0-360)"
        class LeftButton:
            name = "Vänster musknapp"
            description = "Vänster musknapp"
        class LeftDoubleClick:
            name = "Vänster musknapp dubbelklick"
            description = "Vänster musknapp dubbelklick"
        class MiddleButton:
            name = "Mitten musknapp"
            description = "Mitten musknapp"
        class MouseWheel:
            name = "Snurra scrollhjulet"
            description = "Snurra scrollhjulet"
            label = "Snurra scrollhjulet %d steg"
            text1 = "Snurra scrollhjulet med"
            text2 = "steg. (Negativt värde snurrar neråt)"
        class MoveAbsolute:
            name = "Absolut flyttning"
            description = "Absolut flyttning"
            label = "Flytta muspekaren till x:%s, y:%s"
            text1 = "Sätt horisontell position X till"
            text2 = "pixlar"
            text3 = "Sätt vertikal position Y till"
            text4 = "pixlar"
        class RightButton:
            name = "Höger musknapp"
            description = "Höger musknapp"
        class RightDoubleClick:
            name = "Höger musknapp dubbelklick"
            description = "Höger musknapp dubbelklick"
        class ToggleLeftButton:
            name = "Toggla vänster musknapp"
            description = "Toggla vänster musknapp"
    class Joystick:
        name = "Joystick"
        description = "Använd joystick eller gamepad som in-enhet till EventGhost."
    class Keyboard:
        name = "Tangentbord"
        description = "Detta plugin genererar händelser vid knapptryckningar (Hotkeys)"
    class MediaPlayerClassic:
        name = "Media Player Classic"
        description = 'Kontrollera <a href="http://sourceforge.net/projects/guliverkli/">Media Player Classic</a>.\n\n<p>Endast för version <b>6.4.8.9</b> eller senare. Pluginet fungerar inte med äldre versioner!>/p>\n<p><a href=http://www.eventghost.net/forum/viewtopic.php?t=17>Bugrapporter</a></p>\n<p><a href="http://sourceforge.net/projects/guliverkli/">Media Player Classic SourceForge Projekt</a></p>'
        class AlwaysOnTop:
            name = "Alltid överst"
            description = "Alltid överst"
        class AudioDelayAdd10ms:
            name = "Fördröj ljudet +10ms"
            description = "Fördröj ljudet +10ms"
        class AudioDelaySub10ms:
            name = "Fördröj ljudet -10ms"
            description = "Fördröj ljudet -10ms"
        class Close:
            name = "Stäng fil"
            description = "Stäng fil"
        class DVDAngleMenu:
            name = "DVD vinkelmeny"
            description = "DVD vinkelmeny"
        class DVDAudioMenu:
            name = "DVD Ljudmeny"
            description = "DVD Ljudmeny"
        class DVDChapterMenu:
            name = "DVD kapitelmeny"
            description = "DVD kapitelmeny"
        class DVDMenuActivate:
            name = "DVD meny aktivera"
            description = "DVD meny aktivera"
        class DVDMenuBack:
            name = "DVD meny tillbaka"
            description = "DVD meny tillbaka"
        class DVDMenuDown:
            name = "DVD meny ner"
            description = "DVD meny ner"
        class DVDMenuLeave:
            name = "DVD meny lämna"
            description = "DVD meny lämna"
        class DVDMenuLeft:
            name = "DVD meny vänster"
            description = "DVD meny vänster"
        class DVDMenuRight:
            name = "DVD meny höger"
            description = "DVD meny höger"
        class DVDMenuUp:
            name = "DVD meny upp"
            description = "DVD meny upp"
        class DVDNextAngle:
            name = "DVD nästa vinkel"
            description = "DVD nästa vinkel"
        class DVDNextAudio:
            name = "DVD nästa ljud"
            description = "DVD nästa ljud"
        class DVDNextSubtitle:
            name = "DVD nästa undertext"
            description = "DVD nästa undertext"
        class DVDOnOffSubtitle:
            name = "DVD av/på undertext"
            description = "DVD av/på undertext"
        class DVDPrevAngle:
            name = "DVD föregående vinkel"
            description = "DVD föregående vinkel"
        class DVDPrevAudio:
            name = "DVD föregående ljud"
            description = "DVD föregående ljud"
        class DVDPrevSubtitle:
            name = "DVD föregående undertext"
            description = "DVD föregående undertext"
        class DVDRootMenu:
            name = "DVD rotmeny"
            description = "DVD rotmeny"
        class DVDSubtitleMenu:
            name = "DVD undertextmeny"
            description = "DVD undertextmeny"
        class DVDTitleMenu:
            name = "DVD titelmeny"
            description = "DVD titelmeny"
        class DecreaseRate:
            name = "Minska hastighet"
            description = "Minska hastighet"
        class Exit:
            name = "Avsluta"
            description = "Avsluta applikation"
        class FiltersMenu:
            name = "Filtermeny"
            description = "Filtermeny"
        class FrameStep:
            name = "Stega bild"
            description = "Stega bild"
        class FrameStepBack:
            name = "Stega bild bakåt"
            description = "Stega bild bakåt"
        class Fullscreen:
            name = "Fullskärm"
            description = "Fullskärm"
        class FullscreenWOR:
            name = "Fullskärm utan att ändra upplösning"
            description = "Fullskärm utan att ändra upplösning"
        class GoTo:
            name = "Gå till "
            description = "Gå till"
        class IncreaseRate:
            name = "Öka hastighet"
            description = "Öka hastighet"
        class JumpBackwardKeyframe:
            name = "Hoppa bakåt nyckelruta"
            description = "Hoppa bakåt nyckelruta"
        class JumpBackwardLarge:
            name = "Hoppa långt bakåt"
            description = "Hoppa långt bakåt"
        class JumpBackwardMedium:
            name = "Hoppa bakåt medium"
            description = "Hoppa bakåt medium"
        class JumpBackwardSmall:
            name = "Hoppa lite bakåt"
            description = "Hoppa lite bakåt"
        class JumpForwardKeyframe:
            name = "Hoppa framåt nyckelruta"
            description = "Hoppa framåt nyckelruta"
        class JumpForwardLarge:
            name = "Hoppa långt framåt"
            description = "Hoppa långt framåt"
        class JumpForwardMedium:
            name = "Hoppa framåt medium"
            description = "Hoppa framåt medium"
        class JumpForwardSmall:
            name = "Hoppa lite framåt"
            description = "Hoppa lite framåt"
        class LoadSubTitle:
            name = "Ladda undertext"
            description = "Ladda undertext"
        class Next:
            name = "Nästa"
            description = "Nästa"
        class NextAudio:
            name = "Nästa ljud"
            description = "Nästa ljud"
        class NextAudioOGM:
            name = "Nästa OGM ljud"
            description = "Nästa OGM ljud"
        class NextPlaylistItem:
            name = "Nästa i playlisten"
            description = "Nästa i playlisten"
        class NextSubtitle:
            name = "Nästa undertext"
            description = "Nästa undertext"
        class NextSubtitleOGM:
            name = "Nästa OGM undertext"
            description = "Nästa OGM undertext"
        class OnOffSubtitle:
            name = "Av/på undertext"
            description = "Av/på undertext"
        class OpenDVD:
            name = "Öppna DVD"
            description = "Öppna DVD"
        class OpenDevice:
            name = "Öppna enhet"
            description = "Öppna enhet"
        class OpenFile:
            name = "Öppna fil"
            description = "Öppna fil"
        class Options:
            name = "Inställningar"
            description = "Inställningar"
        class Pause:
            name = "Pausa"
            description = "Pausa"
        class Play:
            name = "Play"
            description = "Play"
        class PlayPause:
            name = "Play/Paus"
            description = "Play/Paus"
        class PrevAudio:
            name = "Föregående ljud"
            description = "Föregående ljud"
        class PrevAudioOGM:
            name = "Föregående OGM ljud"
            description = "Föregående OGM ljud"
        class PrevSubtitle:
            name = "Föregående undertext"
            description = "Föregående undertext"
        class PrevSubtitleOGM:
            name = "Föregående OGM undertext"
            description = "Föregående OGM undertext"
        class Previous:
            name = "Föregående"
            description = "Föregående"
        class PreviousPlaylistItem:
            name = "Föregående i playlisten"
            description = "Föregående i playlisten"
        class Properties:
            name = "Egenskaper"
            description = "Egenskaper"
        class QuickOpen:
            name = "Snabbt öppna fil"
            description = "Snabbt öppna fil"
        class ReloadSubtitles:
            name = "Ladda om undertexter"
            description = "Ladda om undertexter"
        class ResetRate:
            name = "Återställ hastighet"
            description = "Återställ hastighet"
        class SaveAs:
            name = "Spara som"
            description = "Spara som"
        class SaveImage:
            name = "Spara bild"
            description = "Spara bild"
        class SaveImageAuto:
            name = "Spara bild automatiskt"
            description = "Spara bild automatiskt"
        class SaveSubtitle:
            name = "Spara undertext"
            description = "Spara undertext"
        class Stop:
            name = "Stopp"
            description = "Stopp"
        class ToggleControls:
            name = "Toggla kontroller"
            description = "Toggla kontroller"
        class ToggleInformation:
            name = "Toggla information"
            description = "Toggla information"
        class TogglePlaylistBar:
            name = "Toggla playlistrutan"
            description = "Toggla playlistrutan"
        class ToggleSeeker:
            name = "Toggla sökaren"
            description = "Toggla sökaren"
        class ToggleStatistics:
            name = "Toggla statistik"
            description = "Toggla statistik"
        class ToggleStatus:
            name = "Toggla status"
            description = "Toggla status"
        class ViewCompact:
            name = "Visa kompakt"
            description = "Visa kompakt"
        class ViewMinimal:
            name = "Visa minimal"
            description = "Visa minimal"
        class ViewNormal:
            name = "Visa normal"
            description = "Visa normal"
        class VolumeDown:
            name = "Sänk volymen"
            description = "Sänk volymen"
        class VolumeMute:
            name = "Tyst"
            description = "Tyst"
        class VolumeUp:
            name = "Öka volymen"
            description = "Öka volymen"
        class Zoom100:
            name = "Zooma 100%"
            description = "Zooma 100%"
        class Zoom200:
            name = "Zooma 200%"
            description = "Zooma 200%"
        class Zoom50:
            name = "Zooma 50%"
            description = "Zooma 50%"
    class Serial:
        name = "Serieport"
        description = "Kommunicera via serieporten"
        baudrate = "Hastighet:"
        bytesize = "Antal bitar:"
        eventPrefix = "Händelseprefix:"
        flowcontrol = "Flödesreglering:"
        generateEvents = "Generera händelse vid inkommande data"
        handshakes = [
            "Ingen",
            "Xon / Xoff",
            "Hårdvara",
        ]
        parities = [
            "Ingen paritet",
            "Udda",
            "Jämn",
        ]
        parity = "Paritet:"
        port = "Port:"
        stopbits = "Stopbitar:"
        terminator = "Terminator:"
        class Read:
            name = "Läs data"
            description = "Läs data"
            read_all = "Läs så många byte som finns tillgängliga"
            read_some = "Läs exakt såhär många bytes:"
            read_time = "och vänta maximalt såhär många millisekunder på dom:"
        class Write:
            name = "Skicka data"
            description = "Skicka data via serieporten\n\n\n<p>Du kan använda Pythonsträngar för att skicka icke skrivbara tecken.\n\n\nNågra exempel:\n<p>\n will skickar en linefeed (LF)<br>\r skickar en carriage return (CR)<br>\t skickar en tab<br>\x0B skickar ascii-tecknet för 0B (hexadecimalt)<br>\\ skickar en enstaka backslash."
    class SysTrayMenu:
        name = "Meny i meddelandefältet (SysTray)"
        description = "Tillåter dig att lägga till ett eget menyinnehåll i EventGhosts meny i meddelandefältet (SysTray)"
        addBox = "Lägg till:"
        addItemButton = "Menyinnehåll"
        addSeparatorButton = "Separator"
        deleteButton = "Ta bort"
        editEvent = "Händelse:"
        editLabel = "Etikett:"
        eventHeader = "Händelse"
        labelHeader = "Etikett"
        unnamedEvent = "Händelse%s"
        unnamedLabel = "Nytt menyinnehåll %s"
    class TellStick:
        name = "TellStick"
        description = '<p>Plugin för att kontrollera TellStick-kompatibla enheter.</p>\n\n<p><a href="http://www.telldus.se">Telldus Hemsida</a></p><center><img src="tellstick.png" /></center>'
        class TurnOff:
            name = "Släck"
            description = "Släcker en TellStick-enhet"
        class TurnOn:
            name = "Tänd"
            description = "Tänder en TellStick-enhet"
    class Timer:
        name = "Timer"
        description = "Triggar en händelse efter en inställd tid och repeterar efter ett intervall om du så önskar"
        colLabels = (
            "Namn",
            "Start tid",
            "Nästa händelse",
            "Namn på händelse",
            "Loop-räknare",
            "Loopar",
            "Intervall",
        )
        listhl = "Nuvarande aktiva timrar:"
        stopped = "Plugin stoppat"
        timerFinished = "Timern är klar"
        class TimerAction:
            name = "Starta ny eller kontrollera befintlig timer"
            description = " "
            actions = (
                "Starta om timer med nuvarande inställningar",
                "Starta om timer (endast när den kör)",
                "Återställ loop-räknaren",
                "Avbryt",
            )
            addCounterToName = "lägg till loop-räknaren till händelsens namn"
            eventName = "Händelsens namn:"
            interval1 = "Intervall:"
            interval2 = "sekunder"
            labelStart = 'Starta timer "%s" (%s loopar, %.2f sekunders intervall)'
            labelStartOneTime = 'Starta timer "%s"'
            labelStartUnlimited = 'Starta timer "%s" (oändligt antal loopar, %.2f sekunders intervall)'
            labels = (
                'Starta om timer "%s"',
                'Starta om timer "%s" om den fortfarande kör',
                'Återställ räknaren för timer "%s"',
                'Avbryt timer "%s"',
            )
            loop1 = "Loopar:"
            loop2 = "(0 = obegränsat)"
            showRemaingLoopsText = "loop-räknare visar antal återstående loopar"
            start = "Starta ny timer (nuvarande timer med samma namn avbryts)"
            startTime = "Starta:"
            startTimeTypes = (
                "omgående",
                "Efter intervall-tiden",
                "vid angiven tid (TT:MM:SS)",
                "efter angiven varatighet (TT:MM:SS)",
                "nästa hel minut",
                "nästa hela fem minuter",
                "nästa hela kvart",
                "nästa hela halvtimme",
                "nästa hel timme",
            )
            timerName = "Timerns namn:"
    class Webserver:
        name = "Webserver"
        description = "Implementerar en enkel webserver, som du kan använda för att generera händelser genom HTML-sidor"
        documentRoot = "Dokument root:"
        eventPrefix = "Händelseprefix:"
        port = "Port:"
    class Winamp:
        name = "Winamp"
        description = 'Kontrollera <a href="http://www.winamp.com/">Winamp</a>.'
        class ChangeRepeatStatus:
            name = "Ändra status på repetera"
            description = "Ändra status på repetera"
            radioBoxLabel = "Egenskaper"
            radioBoxOptions = [
                "Ta bort repetera",
                "Sätt repetera",
                "Ändra repetera",
            ]
        class ChangeShuffleStatus:
            name = "Ändra slump status"
            description = "Ändra slump status"
            radioBoxLabel = "Egenskaper"
            radioBoxOptions = [
                "Ta bort slump",
                "Sätt slump",
                "Ändra slump",
            ]
        class ChooseFile:
            name = "Välj fil"
            description = "Välj fil"
        class DiscretePause:
            name = "Pausa"
            description = "Pausar Winamp om den spelar, men gör ingenting om den redan är pausad"
        class ExVis:
            name = "Starta Visualisation"
            description = "Starta Visualisation"
        class Exit:
            name = "Avsluta"
            description = "Avslutar Winamp"
        class Fadeout:
            name = "Fada ut"
            description = "Fadar ut och stoppar"
        class FastForward:
            name = "Hoppa framåt"
            description = "Hoppa 5 sekunder framåt"
        class FastRewind:
            name = "Hoppa bakåt"
            description = "Hoppar 5 sekunder bakåt"
        class NextTrack:
            name = "Nästa låt"
            description = "Hoppar till nästa låt i playlisten"
        class Pause:
            name = "Pausa"
            description = "Pausar"
        class Play:
            name = "Play"
            description = "Play"
        class PreviousTrack:
            name = "Föregående låt"
            description = "Hoppar till föregående låt i playlisten"
        class SetVolume:
            name = "Ställ volymen"
            description = "Ställ volymen"
        class ShowFileinfo:
            name = "Visa filinformation"
            description = "Visa filinformation"
        class Stop:
            name = "Stoppa"
            description = "Stoppar"
        class TogglePlay:
            name = "Toggla play"
            description = "Togglar mellan play och pause"
        class ToggleRepeat:
            name = "Toggla repetera"
            description = "Toggla repetera"
        class ToggleShuffle:
            name = "Toggla slump"
            description = "Toggla slump"
        class VolumeDown:
            name = "Volym ner"
            description = "Sänker volymen med 1%"
        class VolumeUp:
            name = "Volym upp"
            description = "Höjer volymen med 1%"
