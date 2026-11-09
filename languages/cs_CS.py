class General:
    apply = "Použít"
    autostartItem = "Automatický start"
    browse = "Procházet..."
    cancel = "Storno"
    choose = "Volba"
    configTree = "Konfigurační strom"
    deleteLinkedItems = "Alespoň jedna položka mimo váš výběr odkazuje na položku uvnitř vašeho výběru. Jestliže přesto budete v odstranění výběru pokračovat, odkazující položka nebude moci dále správně pracovat.\n\nJste si jistý, že chcete výběr odstranit?"
    deleteManyQuestion = "Tento element má %s subelement(y,ů).\nJsi si jistý, že chcete odstranit všechny ?"
    deletePlugin = "Tento plugin je použit některou akcí ve vaší konfiguraci.\nNemůžete ho odstranit, dokud neodstraníte všechny akce, které ho používají."
    deleteQuestion = "Jste si jistý, že chcete odstranit tuto položku?"
    help = "&Pomoc"
    moreTag = "více..."
    noOptionsAction = "Tato akce nemá žádné možnosti nastavení."
    noOptionsPlugin = "Tento plugin nemá žádné možnosti nastavení."
    ok = "OK"
    pluginLabel = "Plugin: %s"
    unnamedEvent = "<nepojmenovaná událost>"
    unnamedFile = "<nepojmenovaný soubor>"
    unnamedFolder = "<nepojmenovaná složka>"
    unnamedMacro = "<nepojmenované makro>"
class MainFrame:
    onlyLogAssigned = "Zaznamenávat pouze přiřazené a aktivní události"
    class Logger:
        caption = "Zapisovač událostí (Logger)"
        descriptionHeader = "Záznam"
        timeHeader = "Čas"
        welcomeText = "-->Vítám vás v aplikaci EventGhost<--"
    class Menu:
        About = "&O aplikaci EventGhost..."
        AddAction = "Vložit akci..."
        AddEvent = "Vložit událost"
        AddFolder = "Vložit složku"
        AddMacro = "Vložit makro"
        AddPlugin = "Vložit Plugin..."
        Apply = "Použít"
        CheckUpdate = "Vyhledat novější verzi..."
        ClearLog = "Vyčistit"
        Close = "&Zavřít"
        CollapseAll = "&Sbalit vše"
        ConfigurationMenu = "&Konfigurace"
        Configure = "Konfigurovat položku..."
        Copy = "&Kopírovat"
        Cut = "&Vyjmout"
        Delete = "O&dstranit"
        Disabled = "Zakázat položku"
        EditMenu = "&Editovat"
        Execute = "&Spustit položku"
        Exit = "&Konec"
        ExpandAll = "&Rozbalit vše"
        ExpandOnEvents = "Rozbalit při &události"
        ExpandTillMacro = "Rozbalit pouze do úrovně &makra"
        Export = "Export..."
        FileMenu = "&Soubor"
        Find = "&Najít..."
        FindNext = "Na&jít další"
        HelpMenu = "&Pomoc"
        HideShowToolbar = "Panel nástrojů"
        Import = "Import..."
        LogActions = "Logovat &akce"
        LogMacros = "Logovat &makra"
        LogTime = "&Logovat čas"
        New = "&Nový"
        Open = "&Otevřít..."
        Options = "&Možnosti..."
        Paste = "V&ložit"
        Redo = "&Odvolat zpět (Redo)"
        Rename = "Přejmenovat položku"
        Reset = "Reset"
        Save = "&Uložit"
        SaveAs = "Uložit &jako..."
        SelectAll = "&Vybrat vše"
        Undo = "&Zpět (Undo)"
        ViewMenu = "&Zobrazit"
        WebForum = "Internetová diskuse"
        WebHomepage = "Domovská stránka aplikace EventGhost"
        WebWiki = "Wikipedie"
    class SaveChanges:
        mesg = "Konfigurační soubor byl změněn.\n\nChcete změny uložit ?"
        title = "Uložit změny ?"
    class TaskBarMenu:
        Exit = "Ukončit EventGhost"
        Hide = "Skrýt okno aplikace EventGhost"
        Show = "Otevřít okno aplikace EventGhost"
    class Tree:
        caption = "Konfigurace"
class Error:
    FileNotFound = 'Soubor "%s" nebyl nalezen.'
    InAction = 'Chyba v akci: "%s"'
    pluginLoadError = "Chyba při zavádění pluginu %s."
    pluginNotActivated = 'Plugin "%s" nebyl aktivován'
    pluginStartError = "Chyba při spuštění pluginu: %s"
class CheckUpdate:
    ManErrorMesg = "Nebylo možné získat informace z webové stránky EventGhost.\n\nProsím, zkuste to znovu později."
    ManErrorTitle = "Chyba při pokusu o update"
    ManOkMesg = "Tato verze aplikace EventGhost je nejnovější."
    ManOkTitle = "Žádná novější verze není k dispozici"
    downloadButton = "Navštívit stránku stahování"
    newVersionMesg = "Byla vydána novější verze aplikace EventGhost.\n\n	Vaše verze:	%s\n	Poslední verze:	%s\n\nChcete navštívit stránku stahování hned?"
    title = "Nová verze aplikace EventGhost je k dispozici..."
    waitMesg = "Prosím čekejte, dokud EventGhost nezíská potřebné informace."
class AddActionDialog:
    descriptionLabel = "Popis"
    title = "Výběr akce ke vložení..."
class AddPluginDialog:
    author = "Autor:"
    descriptionBox = "Popis"
    externalPlugins = "Ovládání externího HW"
    noInfo = "Žádná informace není k dispozici."
    noMultiload = "Tento plugin nepodporuje více současných instancí a vy už máte jednu instanci tohoto pluginu ve své konfiguraci."
    noMultiloadTitle = "Není možný souběh více instancí"
    otherPlugins = "Ostatní"
    programPlugins = "Ovládané programy"
    remotePlugins = "Přijímače dálkových povelů"
    title = "Výběr pluginu ke vložení..."
    version = "Verze:"
class AddActionGroupDialog:
    caption = "Vložit akce ?"
    message = "EventGhost může vložit složku se všemi akcemi tohoto pluginu do konfiguračního stromu. Jestliže si to přejete, zvolte místo pro vkládanou složku a stiskněte tlačítko OK.\n\nJinak stiskněte tlačítko Storno."
class OptionsDialog:
    CheckUpdate = "Kontrolovat existenci novější verze při spuštění"
    HideOnClose = "Skrýt hlavní okno aplikace při stisknutí zavíracího tlačítka"
    HideOnStartup = "Skrýt při spuštění"
    LanguageGroup = "Jazyk"
    StartGroup = "Při spuštění"
    StartWithWindows = "Spustit při startu Windows"
    Tab1 = "Všeobecné"
    Title = "Možnosti"
    UseAutoloadFile = "Automatické spuštění souboru"
    Warning = "Změna jazyka se projeví až po novém spuštění aplikace."
    confirmDelete = "Potvrdit odstranění položky stromu"
    limitMemory1 = "Limit spotřeby paměti při minimalizaci"
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "&Rozlišovat velikost"
    direction = "Směr"
    down = "&Dolů"
    findButton = "Na&jít další"
    notFoundMesg = '"%s" nenalezeno.'
    searchLabel = "&Najít:"
    searchParameters = "&Hledat i v parametrech akcí"
    title = "Hledání"
    up = "Nahor&u"
    wholeWordsOnly = "&Pouze celá slova"
class AboutDialog:
    Author = "Autor: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "O aplikaci EventGhost"
    Version = "Verze: %s (build %s)"
    tabAbout = "O aplikaci"
    tabLicense = "Licenční ujednání"
    tabSpecialThanks = "Zvláštní poděkování"
    tabSystemInfo = "Systémové informace"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Zde jsou akce, které slouží převážně k řízení funkce jádra aplikace EventGhost."
        class AutoRepeat:
            name = "Automaticky opakovat makro"
            description = 'Makro, ve kterém je tento element použit, bude automaticky opakovaně spouštěno.\n\n<p><b>POZOR:</b> Tato funkce je použitelná pouze pro makra, jejichž délka provádění je dána nějakým externím podnětem (například dlouhým držením tlačítka dálkového ovladače). Element "Automatické opakování makra" by měl být umístěn na konci makra.'
            seconds = "sec."
            text1 = "První opakování začít po"
            text2 = "a opakovat každých"
            text3 = "Modifikovat četnost opakování po"
            text4 = "s opakováním každých"
        class Comment:
            name = "Komentář"
            description = "Akce bez účinku. Může být použita pro komentování vaší konfigurace."
        class DisableItem:
            name = "Zakázat položku"
            description = "Zakáže položku"
            label = "Zakázat: %s"
            text1 = "Prosím vyberte položku, která má být zakázána:"
        class EnableExclusive:
            name = "Výhradně povolit složku/makro"
            description = "Povolí určitou složku nebo makro ve vaší konfiguraci. Zároveň ale zakáže všechny ostatní složky nebo makra, které mají stejnou úroveň (složka nebo makro) a jsou na stejné větvi konfiguračního stromu."
            label = "Výhradně povolit: %s"
            text1 = "Prosím vyberte složku/makro, která/-é má být povolena/-o:"
        class EnableItem:
            name = "Povolit položku"
            description = "Povolí položku ve stromu."
            label = "Povolit: %s"
            text1 = "Prosím vyberte položku, která má být povolena:"
        class FlushEvents:
            name = "Zahodit události"
            description = 'Akce "Zahodit události" má za následek vyprázdnění pracovní fronty. To je užitečné v případě, že nějaké makro se zpracovává určitou dobu a události, které se nahromadí během jeho zpracování, by neměly být zpracovány.\n\n<p><b>Příklad:</b> Máte zdlouhavé makro "start systému", jehož zpracování trvá okolo 90 sekund. Koncový uživatel nebude nic vidět, dokud se nerozsvítí projektor. To trvá asi 60 sekund. Je velmi pravděpodobné, že uživatel bude opakovaně mačkat tlačítko dálkového ovladače, které startuje makro (v domnění, že se nic neděje). Pokud na konec makra umístíte příkaz "Zahodit události", všechna nadbytečná stisknutí tlačítka budou z fronty vymazána.'
        class JumpIfLongPress:
            name = "Skočit při dlouhém stisku"
            description = "Skočí na jiné makro, pokud tlačítko na dálkovém ovladači je stisknuté déle, než je nastavený čas."
            label = "Je-li tlačítko stisknuté %s sec, skočit na: %s"
            text1 = "Je-li tlačítko stisknuté déle než"
            text2 = "sekund,"
            text3 = "skočit na:"
            text4 = "Vyberte makro, na které se má skočit..."
            text5 = "Prosím vyberte makro, které by mělo být spuštěno,\npokud je dosaženo nastavené délky stisknutí tlačítka."
        class NewJumpIf:
            name = "Skočit"
            description = "Skočí na jiné makro, pokud výsledek určité akce odpovídá podmínce."
            choices = [
                "poslední akce byla úspěšná",
                "poslední akce byla neúspěšná",
                "vždy",
            ]
            labels = [
                'Při úspěchu skočit na "%s"',
                'Při neúspěchu skočit na "%s"',
                'Skočit na "%s"',
                'Při úspěchu skočit na "%s" a vrátit se',
                'Při neúspěchu skočit na "%s" a vrátit se',
                'Skočit na "%s" a vrátit se',
            ]
            mesg1 = "Výběr makra..."
            mesg2 = "Prosím vyberte makro, které by mělo být spuštěno,\npokud výsledek určité akce odpovídá podmínce."
            text1 = "Jestliže:"
            text2 = "Skočit na:"
            text3 = "a vrátit se po vykonání"
        class PythonCommand:
            name = "Příkaz jazyka Python"
            description = "Provede zadaný jednoduchý příkaz jazyka Python."
            parameterDescription = "Příkaz jazyka Python:"
        class PythonScript:
            name = "Skript jazyka Python"
            description = "Vykoná plnohodnotný skript jazyka Python."
        class ShowOSD:
            name = "Zobrazit OSD"
            description = "Zobrazí jednoduchý OSD."
            alignment = "Umístění:"
            alignmentChoices = [
                "Nahoře vlevo",
                "Nahoře vpravo",
                "Dole vlevo",
                "Dole vpravo",
                "Uprostřed",
                "Dole uprostřed",
                "Nahoře uprostřed",
                "Vlevo uprostřed",
                "Vpravo uprostřed",
            ]
            display = "Zobrazit na:"
            editText = "Text k zobrazení:"
            label = "Zobrazit OSD: %s"
            osdColour = "Barva OSD:"
            osdFont = "OSD písmo:"
            outlineFont = "Obrys OSD"
            wait1 = "Automaticky skrýt OSD po"
            wait2 = "sekundách (0 = nikdy)"
            xOffset = "Vodorovný ofset X:"
            yOffset = "Svislý ofset Y:"
        class StopProcessing:
            name = "Zastavit zpracování této události"
            description = "Zastaví zpracování této události"
        class TriggerEvent:
            name = "Vyvolat událost"
            description = "Vyvolá požadovanou událost (volitelně po určitém čase)."
            labelWithTime = 'Vyvolat událost "%s" po %.2f sekundách'
            labelWithoutTime = 'Vyvolat událost "%s"'
            text1 = "Identifikace generované události:"
            text2 = "Prodleva před uvolněním události:"
            text3 = "sekund. (0 = uvolnit okamžitě)"
        class Wait:
            name = "Čekat danou dobu"
            description = "Čeká danou dobu"
            label = "Čekat: %s sec"
            seconds = "sekund"
            wait = "Čekat"
    class System:
        name = "Systém"
        description = "Systém"
        forced = "Nucené: %s"
        forcedCB = "Nuceně zavře všechny programy"
        class ChangeDisplaySettings:
            name = "Změnit nastavení displeje"
            description = "Změní nastavení displeje"
        class ChangeMasterVolumeBy:
            name = "Změnit hlavní hlasitost"
            description = "Změní hlavní hlasitost"
            text1 = "Změnit hlavní hlasitost o"
            text2 = "procent."
        class Execute:
            name = "Spustit aplikaci"
            description = "Spustí program."
            FilePath = "Cesta ke spustitelnému souboru:"
            Parameters = "Parametry příkazové řádky:"
            ProcessOptions = (
                "Reálný čas",
                "Nadprůměrná",
                "Normální",
                "Podprůměrná",
                "Nízká",
            )
            ProcessOptionsDesc = "Priorita procesu:"
            WaitCheckbox = "Čekat na dokončení"
            WindowOptions = (
                "Normální",
                "Minimalizované",
                "Maximalizované",
                "Neviditelné",
            )
            WindowOptionsDesc = "Velikost okna:"
            WorkingDir = "Pracovní složka:"
            browseExecutableDialogTitle = "Volba spustitelného souboru"
            browseWorkingDirDialogTitle = "Volba pracovní složky"
            label = "Spustit program: %s"
        class Hibernate:
            name = "Uspat počítač"
            description = "Tato funkce zastaví systém, vypne napájení a zavede režim spánku."
        class LockWorkstation:
            name = "Zamknout pracovní stanici"
            description = "Tato funkce požádá o zamknutí displeje pracovní stanice. Zamknutí chrání stanici před neautorizovaným použitím. Funkce má stejný výsledek jako stisknutí kombinace Ctrl+Alt+Del a klepnutí na Zamknout pracovní stanici (XP Professional)."
        class LogOff:
            name = "Odhlásit aktuálního uživatele"
            description = "Zastaví všechny procesy, běžící v účtu aktuálně přihlášeného uživatele. Pak uživatele odhlásí."
        class MonitorGroup:
            name = "Displej"
            description = "Tyto akce řídí napájení displeje počítače."
        class MonitorPowerOff:
            name = "Přepnout monitor do stavu power-off"
            description = "Přepne displej do stavu power-off. To podporuje většina režimů, šetřících energii."
        class MonitorPowerOn:
            name = "Znovu povolit monitor"
            description = "Zapne displej, pokud byl v režimu power-off nebo nízké spotřeby. Také zastaví šetřič obrazovky."
        class MonitorStandby:
            name = "Přepnout monitor do režimu stand-by"
            description = "Nastaví režim nízké spotřeby displeje."
        class MuteOff:
            name = "Zrušit režim Ztlumit vše"
            description = "Zruší režim Ztlumit vše"
        class MuteOn:
            name = "Nastavit režim Ztlumit vše"
            description = "Nastaví režim Ztlumit vše"
        class OpenDriveTray:
            name = "Vysunout/zasunout dvířka mechaniky"
            description = "Řídí dvířka CD/DVD-ROM mechaniky."
            driveLabel = "Mechanika:"
            labels = [
                "Přesunout dvířka mechaniky: %s",
                "Vysunout dvířka mechaniky: %s",
                "Zasunout dvířka mechaniky: %s",
            ]
            options = [
                "Vysunout nebo zasunout dvířka mechaniky (podle aktuálního stavu)",
                "Pouze vysunout dvířka mechaniky",
                "Pouze zasunout dvířka mechaniky",
            ]
            optionsLabel = "Volba akce"
        class PlaySound:
            name = "Přehrát zvuk"
            description = "Přehraje zvuk"
            fileMask = "Soubory wav (*.WAV)|*.wav|Všechny soubory (*.*)|*.*"
            text1 = "Cesta ke zvukovému souboru:"
            text2 = "Čekat na dokončení"
        class PowerDown:
            name = "Vypnout počítač"
            description = "Zastaví systém a vypne napájení. Systém musí podporovat funkci power-off."
        class PowerGroup:
            name = "Řízení napájení"
            description = "Tyto akce zastavují, uspávají, restartují nebo vypínají počítač. Mohou také zamknout pracovní stanici a odhlásit aktuálního uživatele."
        class Reboot:
            name = "Restartovat počítač"
            description = "Zastaví systém a restartuje počítač."
        class RegistryChange:
            name = "Změnit hodnotu v registru"
            description = "Změní hodnoty v registru windows"
            actions = (
                "vytvořit nebo změnit",
                "změnit pouze existuje-li",
                "odstranit",
            )
            labels = (
                'Změnit "%s" na %s',
                'Změnit "%s" na %s pouze existuje-li',
                'Odstranit "%s"',
            )
        class RegistryGroup:
            name = "Registry"
            description = "Vyhledává nebo mění hodnoty v registru windows."
            actionText = "Akce:"
            chooseText = "Volba registrového klíče:"
            defaultText = "(Výchozí)"
            keyOpenError = "Chyba otevření registrového klíče"
            keyText = "Klíč:"
            keyText2 = "Klíč"
            newValue = "Nová hodnota:"
            noKeyError = "Klíč neexistuje"
            noNewValueError = "Nová hodnota neexistuje"
            noSubkeyError = "Podklíč neexistuje"
            noTypeError = "Typ neexistuje"
            noValueNameError = "Název hodnoty neexistuje"
            noValueText = "hodnota nenalezena"
            oldType = "Aktuální typ:"
            oldValue = "Aktuální hodnota:"
            typeText = "Typ:"
            valueChangeError = "Chyba při změně hodnoty"
            valueName = "Název hodnoty:"
            valueText = "Hodnota:"
        class RegistryQuery:
            name = "Dotaz registru"
            description = "Vyhledá údaj v registru windows a vrátí nebo porovná hodnoty"
            actions = (
                "kontrola existuje-li",
                "vrátí výsledek",
                "porovná s",
            )
            labels = (
                'Zkontroluj, existuje-li "%s"',
                'Vrať "%s" jako výsledek',
                'Porovnej "%s" s %s',
            )
        class ResetIdleTimer:
            name = "Resetovat dobu nečinnosti"
            description = "Resetuje dobu nečinnosti"
        class SetClipboard:
            name = "Zkopírovat řetězec do schránky"
            description = "Zkopíruje řetězec znaků do systémové schránky."
            error = "Nemohu otevřít schránku"
        class SetDisplayPreset:
            name = "Nastavit předvolby displeje"
            description = "Nastaví předvolby displeje"
            fields = (
                "Zařízení",
                "Vlevo",
                "Nahoře",
                "Šířka",
                "Výška",
                "Kmitočet",
                "Kvalita barev",
                "Připojeno",
                "Primární",
                "Vlajky",
            )
            query = "Zjitit aktuální nastavení displeje"
        class SetIdleTime:
            name = "Nastavit dobu pro nečinnost"
            description = "Nastaví dobu pro generování události nečinnost"
            label1 = "Čekat"
            label2 = "sekund před generováním události nečinnost."
        class SetMasterVolume:
            name = "Nastavit hlavní hlasitost"
            description = "Nastaví hlavní hlasitost"
            text1 = "Nastavit hlavní hlasitost na"
            text2 = "procent."
        class SetSystemIdleTimer:
            name = "Nastavit systémový časovač doby nečinnosti"
            description = "Nastaví systémový časovač doby nečinnosti"
            choices = [
                "Zákaz systémového časovače doby nečinnosti",
                "Povolení systémového časovače doby nečinnosti",
            ]
            text = "Zvolte možnost:"
        class SetWallpaper:
            name = "Změnit tapetu"
            description = "Změní tapetu"
            choices = (
                "Na střed",
                "Vedle sebe",
                "Roztáhnout",
            )
            fileMask = "Všechny soubory obrázků|*.jpg;*.bmp;*.gif|Všechny soubory (*.*)|*.*"
            text1 = "Cesta k souboru s obrázkem:"
            text2 = "Pozice:"
        class ShowPicture:
            name = "Zobrazit obrázek"
            description = "Zobrazí obrázek"
            allFiles = "Všechny soubory"
            allImageFiles = "Všechny soubory typu obrázek"
            display = "Monitor"
            path = "Cesta k obrázku (pro vymazání použijte prázdnou cestu):"
        class SoundGroup:
            name = "Zvuková karta"
            description = "Tyto akce ovládají zvukovou kartu vašeho počítače."
        class Standby:
            name = "Uvést počítač do režimu standby"
            description = "Tato funkce uspí systém vypnutím napájení a uvedením do stavu spánku."
        class StartScreenSaver:
            name = "Spustit šetřič obrazovky"
            description = "Spustí šetřič obrazovky, vybraný v nastavení windows."
        class ToggleMute:
            name = "Nastavit/zrušit režim Ztlumit vše"
            description = "Nastaví/zruší režim Ztlumit vše"
        class WakeOnLan:
            name = "Probudit počítač po síti"
            description = "Probudí počítač vysláním speciálního síťového paketu. \n\nJe třeba uvést MAC adresu počítače ve tvaru:<p><i>00-13-D4-9A-2F-04</i> nebo<br><i>00:13:D4:9A:2F:04</i> "
            parameterDescription = "MAC adresa počítače, který má být probuzen:"
    class Window:
        name = "Okno"
        description = "Akce spojené s řízením okna na obrazovce, jako nalezení určitého okna, přesun, změna velikosti a odeslání stisků kláves k určitému oknu."
        class BringToFront:
            name = "Přenést do popředí"
            description = "Přenese určené okno do popředí."
        class Close:
            name = "Zavřít"
            description = "Zavře okno aplikace"
        class FindWindow:
            name = "Najít okno"
            description = "Najde uvedené okno."
            drag1 = "Přetáhněte mě\ndo okna."
            drag2 = "Teď mě přesuňte\ndo okna."
            hide_box = "Skrýt EventGhost během přesouvání"
            invisible_box = "Hledat také neviditelné položky"
            label = "Najít okno: %s"
            label2 = "Najít okno, které je nejvíce v popředí"
            matchNum1 = "Vrátit pouze"
            matchNum2 = ". nalezené okno"
            options = (
                "Aplikace:",
                "Jméno okna:",
                "Třída okna:",
                "Jméno potomka:",
                "Třída potomka:",
            )
            refresh_btn = "&Aktualizovat"
            stopMacro = [
                "Zastavit makro, jestliže cíl není nalezen",
                "Zastavit makro, jestliže cíl je nalezen",
                "Nikdy nezastavovat makro",
            ]
            testButton = "Test"
            wait1 = "Čekat až"
            wait2 = "sekund na objevení se okna."
        class Maximize:
            name = "Maximalizovat"
            description = "Maximalizuje okno"
        class Minimize:
            name = "Minimalizovat"
            description = "Minimalizuje okno"
        class MoveTo:
            name = "Přesunout absolutně"
            description = "Přesune okno na dané místo"
            label = "Přesunout okno na %s"
            text1 = "Nastavit horizontální pozici X na"
            text2 = "pixelů"
            text3 = "Nastavit vertikální pozici Y na"
            text4 = "pixelů"
        class Resize:
            name = "Změnit velikost"
            description = "Změní velikost okna."
            label = "Změnit velikost okna na %s, %s"
            text1 = "Nastavit šířku na"
            text2 = "pixelů"
            text3 = "Nastavit výšku na"
            text4 = "pixelů"
        class Restore:
            name = "Obnovit"
            description = "Obnoví okno"
        class SendKeys:
            name = "Emulovat stisk kláves"
            description = 'Tato akce emuluje stisk kláves pro ovládání ostatních programů.\nZnaky, které jsou k ovládání potřeba, napište do editačního pole.\n\n<p>\nPro emulování speciálních kláves je třeba použít klíčová slova a uzavřít je\ndo složených závorek. Například chcete-li použít klávesu "šipka nahoru",\nnapište <b>{Up}</b>. Pro zkombinování více kláves můžete kombinovat\nvíce klíčových slov (znaků) pomocí znaménka plus jako: <b>{Shift+Ctrl+F1}</b>\nnebo <b>{Ctrl+V}</b>. Při zápisu klíčových slov nezáleží na velikosti použitých\nznaků, takže můžete napsat také {SHIFT+ctrl+F1}, pokud se vám to líbí.\n<p>\nPokud je u některých kláves třeba rozlišovat mezi klávesou na levé a pravé straně\nklávesnice (jako třeba u klávesy s logem Windows), mohou být klíčová slova\noznačena předponou "L" nebo "R":\n<br><b>{Win}</b> nebo <b>{LWin}</b> nebo <b>{RWin}</b>\n<p>\nA tady je seznam zbytku klíčových slov, kerým EventGhost rozumí:<br>\n<b>{Ctrl}</b> nebo <b>{Control}<br>\n{Shift}<br>\n{Alt}<br>\n{Return}</b> nebo <b>{Enter}<br>\n{Back}</b> nebo <b>{Backspace}<br>\n{Tab}</b> nebo <b>{Tabulator}<br>\n{Esc}</b> nebo <b>{Escape}<br>\n{Spc}</b> nebo <b>{Space}<br>\n{Up}<br>\n{Down}<br>\n{Left}<br>\n{Right}<br>\n{PgUp}</b> nebo <b>{PageUp}<br>\n{PgDown}</b> nebo <b>{PageDown}<br>\n{Home}<br>\n{End}<br>\n{Ins}</b> nebo <b>{Insert}<br>\n{Del}</b> nebo <b>{Delete}<br>\n{Pause}<br>{Capslock}<br>\n{Numlock}<br>\n{Scrolllock}<br>\n{F1}, {F2}, ... , {F24}<br>\n{Apps}</b> (To je klávesa kontextové nabídky)<b><br>\n<br>\n</b>Toto bude emulovat klávesy numerické klávesnice:<b><br>\n{Divide}<br>\n{Multiply}<br>\n{Subtract}<br>\n{Add}<br>\n{Decimal}<br>\n{Numpad0}, {Numpad1}, ... , {Numpad9}</b>'
            insertButton = "&Vložit"
            specialKeyTool = "Nástroj pro zvláštní klávesy"
            textToType = "Text k emulování:"
            useAlternativeMethod = "Použít alternativní metodu emulování stisknutých kláves"
            class Keys:
                backspace = "Klávesa mazání (Backspace)"
                context = "Klávesa kontextové nabídky"
                delete = "Delete"
                down = "Šipka dolů"
                end = "End"
                enter = "Enter (na num. klávesnici)"
                escape = "Escape"
                home = "Home"
                insert = "Insert"
                left = "Šipka vlevo"
                num0 = "0 na numerické klávesnici"
                num1 = "1 na numerické klávesnici"
                num2 = "2 na numerické klávesnici"
                num3 = "3 na numerické klávesnici"
                num4 = "4 na numerické klávesnici"
                num5 = "5 na numerické klávesnici"
                num6 = "6 na numerické klávesnici"
                num7 = "7 na numerické klávesnici"
                num8 = "8 na numerické klávesnici"
                num9 = "9 na numerické klávesnici"
                numAdd = "+ na numerické klávesnici"
                numDecimal = "Tečka na numerické klávesnici"
                numDivide = "/ na numerické klávesnici"
                numMultiply = "* na numerické klávesnici"
                numSubtract = "- na numerické klávesnici"
                pageDown = "Page Down"
                pageUp = "Page Up"
                returnKey = "Enter"
                right = "Šipka vpravo"
                space = "Mezerník"
                tabulator = "Tabelátor"
                up = "Šipka nahoru"
                win = "Klávesa s logem Windows"
        class SendMessage:
            name = "Poslat zprávu"
            description = 'Použije Windows-API funkci "SendMessage" pro odeslání speciální zprávy oknu. Může také použít "PostMessage", je-li to požadováno.'
            text1 = "Použít PostMessage místo SendMessage"
        class SetAlwaysOnTop:
            name = 'Nastavit vlastnost "Vždy na vrchu"'
            description = 'Nastaví vlastnost "Vždy na vrchu"'
            actions = (
                'Zrušit vlastnost "Vždy na vrchu"',
                'Nastavit vlastnost "Vždy na vrchu"',
                'Nastavit/zrušit vlastnost "Vždy na vrchu"',
            )
            radioBox = "Zvolte akci:"
    class Mouse:
        name = "Myš"
        description = "Akce k řízení ukazatele myši a emulování událostí, generovaných myší."
        class GoDirection:
            name = "Spustit pohyb myši"
            description = "Spustí pohyb myši daným směrem"
            label = "Spustit pohyb myši směrem %.2f°"
            text1 = "Spustit pohyb ukazatele myši pod úhlem"
            text2 = "stupňů. (0-360)"
        class LeftButton:
            name = "Levé tlačítko myši"
            description = "Levé tlačítko myši"
        class LeftDoubleClick:
            name = "Poklepat levým tlačítkem myši"
            description = "Emuluje poklepání levým tlačítkem myši"
        class MiddleButton:
            name = "Prostřední tlačítko myši"
            description = "Prostřední tlačítko myši"
        class MouseWheel:
            name = "Emulovat pohyb kolečka myši"
            description = "Emuluje pohyb kolečka myši"
            label = "Kolečkem myši otočit o %d zoubků"
            text1 = "Otočit kolečkem myši o"
            text2 = "zoubků. (Záporná hodnota znamená směr dolů)"
        class MoveAbsolute:
            name = "Absolutně přesunout"
            description = "Přesune ukazatel myši na absolutně udané souřadnice"
            label = "Přesunout myš na x:%s, y:%s"
            text1 = "Nastavit horizontální pozici X na"
            text2 = "pixelů"
            text3 = "Nastavit vertikální pozici Y na"
            text4 = "pixelů"
        class RightButton:
            name = "Pravé tlačítko myši"
            description = "Pravé tlačítko myši"
        class RightDoubleClick:
            name = "Poklepat pravým tlačítkem myši"
            description = "Emuluje poklepání pravým tlačítkem myši"
        class ToggleLeftButton:
            name = "Změnit stav levého tlačítka myši"
            description = "Změní stav levého tlačítka myši"
    class Billy:
        name = "Billy"
        description = 'Přidává akce k řízení audio přehrávače <a href="http://www.sheepfriends.com/?page=billy">Billy</a>. \n\n<p><BR><B>POZOR !<BR>Správně pracuje pouze s beta verzí 1.04b přehrávače Billy !</B><BR>Se starší verzí bude plugin pracovat v omezeném režimu !</p>'
        text1 = "Nemohu najít okno přehrávače Billy !"
        class AddFile:
            name = "Přidat soubor(y)"
            description = "Otevře dialog pro přidání souboru(ů)."
        class AddFolder:
            name = "Přidat složku"
            description = "Otevře dialog pro přidání složky s audio soubory."
        class AddPlistToFav:
            name = "Přidat seznam k Oblíbeným"
            description = "Přidá seznam k Oblíbeným."
        class AddURL:
            name = "Přidat internetové radio"
            description = "Přidá internetové radio."
        class CheckNewFiles:
            name = "Zkontrolovat nové soubory"
            description = "Zkontroluje, zda ve složce nejsou nové soubory."
        class ClearHistory:
            name = "Vyčistit historii přehraných nebo označených souborů"
            description = "Odstraní označení přehraných a do fronty zařazených souborů."
        class ClearList:
            name = "Vyčistit seznam"
            description = "Vyčistí seznam."
        class CopyEntry:
            name = "Kopírovat položku seznamu"
            description = "Kopíruje položku seznamu do schránky."
        class CropQueued:
            name = "Odstranit neoznačené"
            description = '"Odstřihne" označené položky seznamu (neoznačené odstraní).'
        class CutEntry:
            name = "Vyjmout položku seznamu"
            description = "Vyjme položku seznamu (zkopíruje do schránky)."
        class Delete:
            name = "Hodit soubor do koše"
            description = "Odstraní soubor (do koše)."
        class EditEntry:
            name = "Editovat položku seznamu"
            description = "Otevře dialog pro editaci položky seznamu."
        class ExitBilly:
            name = "Ukončit Billy"
            description = "Ukončí běh přehrávače Billy."
        class Explore:
            name = "Otevřít složku"
            description = "Otevře složku s právě přehrávaným souborem."
        class Find:
            name = "Najít"
            description = "Otevře dialog pro hledání v aktuálním seznamu."
        class LoadFav1:
            name = "Zavést Oblíbené 1"
            description = "Zavede se seznam Oblíbené 1."
        class LoadFav2:
            name = "Zavést Oblíbené 2"
            description = "Zavede se seznam Oblíbené 2."
        class LoadFav3:
            name = "Zavést Oblíbené 3"
            description = "Zavede se seznam Oblíbené 3."
        class LoadFav4:
            name = "Zavést Oblíbené 4"
            description = "Zavede se seznam Oblíbené 4."
        class LoadFav5:
            name = "Zavést Oblíbené 5"
            description = "Zavede se seznam Oblíbené 5."
        class LoadFav6:
            name = "Zavést Oblíbené 6"
            description = "Zavede se seznam Oblíbené 6."
        class LoadFav7:
            name = "Zavést Oblíbené 7"
            description = "Zavede se seznam Oblíbené 7."
        class LoadFav8:
            name = "Zavést Oblíbené 8"
            description = "Zavede se seznam Oblíbené 8."
        class LoadFav9:
            name = "Zavést Oblíbené 9"
            description = "Zavede se seznam Oblíbené 9."
        class Minimize:
            name = "Minimalizovat do oznamovací oblasti"
            description = "Přehrávač se minimalizuje do oznamovací oblasti."
        class Next:
            name = "Další"
            description = "Přeskočí na další soubor (skladbu)."
        class OpenFolder:
            name = "Otevřít složku"
            description = "Otevře složku s audiosoubory."
        class OpenPlaylist:
            name = "Otevřít seznam"
            description = "Otevře (zavede) seznam."
        class OrganizeFav:
            name = "Organizovat Oblíbené"
            description = "Otevře dialog pro organizaci Oblíbených."
        class PasteEntry:
            name = "Vložit položku seznamu"
            description = "Vloží položku seznamu ze schránky."
        class PausePlay:
            name = "Pozastavit/Přehrát"
            description = "Pozastaví/spustí přehrávání."
        class Play:
            name = "Přehrát"
            description = "Spustí přehrávání."
        class Previous:
            name = "Předchozí"
            description = "Přeskoí na předchozí soubor (skladbu)."
        class Properties:
            name = "Vlastnosti"
            description = "Otevře dialog pro editaci nebo hromadné přejmenování (při vícenásobném výběru)."
        class Queue:
            name = "Zařadit do fronty"
            description = "Vybraný soubor zařadí do fronty."
        class Record:
            name = "Ukládat internetové radio"
            description = "Ukládat internetové radio do souboru."
        class Remove:
            name = "Odstranit soubor ze seznamu"
            description = "Odstraní soubor ze seznamu."
        class ResetMixer:
            name = "Resetovat mixer Windows"
            description = "Resetuje mixer Windows."
        class Run:
            name = "Spustit nebo obnovit"
            description = "Spouští přehrávač Billy s jeho defaultním nastavením nebo ho obnoví."
        class SavePlaylist:
            name = "Uložit seznam"
            description = "Otevře dialog pro uložení seznamu."
        class Settings:
            name = "Nastavení"
            description = "Otevře nabídku nastavení přehrávače Billy."
        class Stop:
            name = "Zastavit"
            description = "Zastaví přehrávání."
        class ToStart:
            name = "Skočit na začátek souboru"
            description = "Skočí na začátek přehrávaného souboru."
        class TogglePlayMode:
            name = "Změnit režim přehrávání"
            description = "Změní režim přehrávání."
        class ToggleViewMode:
            name = "Změnit způsob zobrazení"
            description = "Změní způsob zobrazení seznamu."
    class DesktopRemote:
        name = "Ovladač na pracovní ploše"
        description = "Na pracovní ploše vykreslí okno v podobě dálkového ovladače"
        class AddButton:
            name = "Přidat tlačítko"
            description = "Přidá tlačítko"
            event = "Událost:"
            label = "Nápis:"
        class CreateNew:
            name = "Vytvořit nový ovladač"
            description = "Vytvoří nový ovladač"
        class Show:
            name = "Zobrazit"
            description = "Zobrazí vytvořený ovladač"
        class StartNewLine:
            name = "Začít nový řádek"
            description = "Začne na novém řádku"
    class DirectoryWatcher:
        name = "Hlídač složky"
        description = "Generuje události, jestliže soubory v určené složce jsou vytvořeny, smazány\nnebo změněny."
        watchPath = "Hlídaná složka:"
        watchSubDirs = "Hlídat i podsložky"
    class E_mail:
        name = "E-mail"
        description = "Přidává akce, související s elektronickou poštou."
        accType = "Typ účtu"
        accountsList = "Seznam účtů:"
        addressLabel = "E-mailová adresa:"
        assignError = 'Účet "%s" neexistuje!'
        buttons = (
            "Přerušit",
            "Přerušit vše",
            "Obnovit",
            "Zavřít",
        )
        cancel = "Storno"
        client = "E-mailový klient"
        close = "Zavřít"
        colLabels = (
            "Jméno sledování",
            "Interval",
            "Poslední kontrola",
            "Celková událost",
            "Událost zprávy",
        )
        delete = "Odstranit"
        deleteServer = 'Server "%s" je použit ve vaší konfiguraci.\nNemůžete ho odstranit.'
        detTitle = 'Sledování "%s" : %s nových e-mailů'
        eBoxCase = (
            "POP3",
            "IMAP",
        )
        emailSent = 'E-mail "%s: %s" byl odeslán !'
        error0 = "Chyba protokolu POP3:"
        error1 = 'Není možné připojit se k POP serveru "%s:%i"'
        error2 = "Chyba protokolu IMAP:"
        error3 = 'Není možné připojit se k IMAP serveru "%s:%i"'
        error4 = 'Není možné přihlásit se k účtu "%s" na serveru "%s:%i"'
        error5 = 'Server nenalezen "%s", zkouším použít defaultní server "%s".'
        error6 = "Chyba protokolu SMTP:"
        error7 = 'Není možné připojit se k SMTP serveru "%s:%i"'
        error8 = "Vaše zpráva nemůže být odeslána !"
        groupLabel = "Jméno skupiny:"
        groupsList = "Seznam skupin:"
        groupsTitle = "Skupiny adresátů pro odchozí e-maily"
        incPort = "Port"
        incServer = "Příchozí server:"
        insert = "Přidat nový"
        label = "Jméno účtu:"
        labelsDetails = (
            "Č.",
            "Účet",
            "Předmět",
            "Od",
        )
        listhead = "Právě aktivní sledování:"
        mailAddress = "E-mailová adresa:"
        notifLabel = "čekající(ch)\nzpráv(a,y)"
        observStarts = 'Sledování "%s" spuštěno'
        ok = "OK"
        outAddress = "Seznam e-mailových adres:"
        outServer = "Odchozí (SMTP) server:"
        outServerTitle = "Nastavení odchozích (SMTP) serverů"
        outText = "Text:"
        param = "Parametry účtu"
        popup = (
            "Zobrazit",
            "Odstranit",
            "Obnovit",
            "E-mailový klient",
            "Zavřít",
        )
        refresh = "Obnovit"
        replAddress = "Adresa pro odpověď (nepovinné):"
        secureConnectChoice1 = (
            "Ne",
            ">>> TLS zatím nepodporován <<<",
            ">>> TLS zatím nepodporován <<<",
            "SSL",
        )
        secureConnectChoice2 = (
            "Ne",
            "TLS, je-li k dispozici",
            "TLS",
            "SSL",
        )
        secureConnectLabel = "Použít zabezpečené spojení:"
        servLabel = "Jméno serveru:"
        servParam = "Parametry serveru"
        serversList = "Seznam serverů:"
        show = "Zobrazit"
        textsList = "Seznam textů:"
        textsTitle = "Texty pro odchozí e-maily"
        tip0 = "Kliknutí pravým tlačítkem - skrytí okna\nDvojklik - zobrazení okna s tabulkou čekajících zpráv\nCTRL+dvojklik - otevření defaultního e-mailového klienta"
        txtLabel = "Jméno textu:"
        useName = "Použít jména a hesla:"
        useSecure = "Použít zabezpečenou autentizaci"
        userLogin = "Přihlašovací jméno uživatele:"
        userName = "Jméno uživatele (nepovinné):"
        userPassword = "Heslo:"
        viewerTitle = "Prohlížeč aktivních sledování"
        warning = "Při jakékoliv změně konfigurace budou všechna aktivní sledování přerušena !"
        class AbortAllObservations:
            name = "Přerušení všech sledování"
            description = "Přeruší všechna sledování."
        class AbortObservation:
            name = "Přerušení sledování"
            description = "Přeruší sledování."
            abortNow = "Přerušit teď !"
            nameObs = "Jméno sledování:"
            tip = "Sledování bude přerušeno teď"
        class SendEmail:
            name = "Odeslání e-mailu"
            description = "Odešle e-mail."
            copyLabel = "Kopie:"
            fromLabel = "Od:"
            outText = "Text:"
            outTexts = "Připojit:"
            sendNow = "Odeslat teď !"
            subjectLabel = "Předmět:"
            tip = "Zde může být také výraz jako {eg.event.payload} !"
            tip1 = "Jméno příjemce (není povinné)"
            tip2 = "Adresa příjemce (povinné)"
            tip3 = "E-mail bude odeslán teď !"
            toLabel = "Komu:"
        class StartObservation:
            name = "Spuštění sledování"
            description = "Spustí sledování."
            accounts = "Účty ke sledování:"
            backCol = "Barva pozadí:"
            delete = "Odstranit"
            emailEvent = "Událost zprávy"
            evtName = "Jméno události:"
            field_1 = (
                "Nic",
                "Předmět",
                "Od",
                "Tělo",
            )
            field_2 = (
                "obsahuje",
                "neobsahuje",
                "je",
                "není",
                "začíná",
                "končí",
            )
            forCol = "Barva textu:"
            interval_1 = "Interval:"
            interval_2 = "min."
            message = "Zobrazit oznamovací okno"
            nameObs = "Jméno sledování:"
            payload = "Náklad:"
            radio_buttons = (
                "Celkové sledování bez filtrace",
                "Zpráva splňuje všechny následující podmínky",
                "Zpráva splňuje některou z následujících podmínek",
            )
            startNow = "Spustit teď !"
            tip0 = "Zobrazí se oznamovací okno s počtem čekajích zpráv"
            tip1 = "Po spuštění události bude zpráva ze serveru odstraněna"
            tip2 = "Spustit sledování teď"
            tip3 = "Spustí událost pro každý e-mail"
            tip4 = "Spustí událost při každé změně počtu čekajících zpráv"
            totalEvent = "Celková událost"
            totalPayload = (
                "Nic",
                "Počet",
            )
            warning = "Nebyl nalezen ani jeden účet, odpovídající seznamu %s !"
    class FileOperations:
        name = "Souborové operace"
        description = "Práce s textovými soubory (čtení a zápis)."
        class Read:
            name = "Čtení textu ze souboru"
            description = "Přečte text z vybraného souboru."
            FilePath = "Číst soubor:"
            TreeLabel = "Číst soubor: %s"
            begin = "od začátku"
            browseFileDialogTitle = "Výběr souboru"
            defaultIn = "unicode (UTF-8)"
            end = "od konce"
            ignore = "Ignorovat (přeskočí vadné znaky)"
            inputPage = "Kódování vstupních dat:"
            lineNum = "Číst od řádku číslo:"
            listIncluding = "Řádkové řetězce včetně CR/LF"
            listNotIncluding = "Řádkové řetězce bez CR/LF"
            oneIncluding = "Řetězec včetně CR/LF"
            oneNotIncluding = "Řetězec bez CR/LF"
            oneString = "Jeden řetězec (včetně CR/LF)"
            readAhead = "Číst"
            readBehind = "řádků (0 = celý soubor)"
            replace = "Nahradit špatné znaky"
            strict = "Vyvolat výjimku"
            systemPage = "systémová kódová stránka (%s)"
            txtDecErrMode = "Ošetření chyb při dekódování:"
            txtMode = "Přečtený(é) řádek(ky) vrátit jako:"
        class Write:
            name = "Zapsat text do souboru"
            description = "Zapíše text do vybraného souboru."
            FilePath = "Výstupní soubor:"
            TreeLabel = "Zapsat %s do souboru: %s"
            append = "Připojit k souboru"
            browseFileDialogTitle = "Výběr souboru"
            defaultOut = "unicode (UTF-8)"
            hexdump = "Řetězec zapsat v HexDump formátu"
            ignore = "Ignorovat (přeskočí špatné znaky)"
            inString = "Vstupní text:"
            internal = "interní unicode"
            logTimes = "Zapsat časové razítko"
            newLine = "Připojit k souboru na nový řádek"
            outputPage = "Kódování výstupních dat:"
            overwrite = "Soubor přepsat"
            replace = "Nahradit špatné znaky"
            strict = "Vyvolat výjimku"
            systemPage = "systémová kódová stránka (%s)"
            txtEncErrMode = "Ošetření chyb při kódování:"
            txtModeMulti = "Režim zápisu"
            writeToLog = "Zapsat také  do logu EventGhostu"
    class Foobar2000:
        name = "Foobar2000"
        description = 'Přidává podporu funkcí pro řízení aplikace Foobar2000.\n\n<p><a href="http://www.foobar2000.org/">Domovská stránka aplikace Foobar2000</a>'
        class Exit:
            name = "Ukončit"
            description = "Ukončí foobar."
        class Hide:
            name = "Skrýt"
            description = "Skryje okno aplikace foobar."
        class NextTrack:
            name = "Další stopa"
            description = "Emuluje stisk tlačítka Další stopa (Next track)."
        class Pause:
            name = "Pozastavit"
            description = "Emuluje stisk tlačítka Pozastavit (Pausa)."
        class Play:
            name = "Přehrát"
            description = "Emuluje stisk tlačítka Přehrát (Play)."
        class PlayPause:
            name = "Změnit stav Přehrát/Pozastavit"
            description = "Emuluje stisk tlačítka Přehrát/Pozastavit (Play/Pausa)."
        class PreviousTrack:
            name = "Předchozí stopa"
            description = "Emuluje stisk tlačítka Předchozí stopa (Previous track)."
        class Random:
            name = "Náhodně"
            description = "Emuluje stisk tlačítka Náhodně (Random)."
        class Run:
            name = "Spustit"
            description = "Spustí foobar s aktuálními předvolbami."
        class Show:
            name = "Obnovit"
            description = "Otevře okno aplikace foobar."
        class Stop:
            name = "Zastavit"
            description = "Emuluje stisk tlačítka Zastavit (Stop)."
    class IgorPlugUSB:
        name = "IgorPlug-USB"
        description = 'Plugin pro IR přijímač od Igora Češka.\n\n<p><a href="http://www.cesko.host.sk/">Domovská stránka Igora Češka</a></center>'
    class IrfanView:
        name = "IrfanView"
        description = 'Přidává akce k ovládání <a href="http://www.irfanview.com/">IrfanView</a>.'
        err = "Nemohu najít soubor i_view32.exe !"
        filemask = "i_view32.exe|i_view32.exe|Všechny soubory (*.*)|*.*"
        grpDescription1 = "Přidává nabídku Soubor k ovládání IrfanView."
        grpDescription2 = "Přidává nabídku Úpravy k ovládání IrfanView."
        grpDescription3 = "Přidává nabídku Obrázek k ovládání IrfanView."
        grpDescription4 = "Přidává nabídku Nastavení k ovládání IrfanView."
        grpDescription5 = "Přidává nabídku Zobrazit k ovládání IrfanView."
        grpDescription6 = "Přidává ostatní akce k ovládání IrfanView."
        grpName1 = "Soubor"
        grpName2 = "Úpravy"
        grpName3 = "Obrázek"
        grpName4 = "Nastavení"
        grpName5 = "Zobrazit"
        grpName6 = "Ostatní"
        label = "Cesta k souboru i_view32.exe:"
        text1 = "Nemohu najít okno IrfanView !"
        class AboutIrfanView:
            name = 'Zobrazit dialog "O programu IrfanView"'
            description = 'Zobrazí dialog "O programu IrfanView".'
        class AcquireBatchScanning:
            name = "Skenovat/Dávkové skenování"
            description = "Zobrazí dialog Skenovat/Dávkové skenování."
        class AdobeFiltersDialog:
            name = "Filtry Adobe 8BF"
            description = "Filtry Adobe 8BF."
        class AppendToSlideshow:
            name = "Připojit k aktuální prezentaci"
            description = "Připojí aktuální soubor k aktuální prezentaci."
        class AutoColorCorrection:
            name = "Automatické přizpůsobení barev"
            description = "Automatické přizpůsobení barev."
        class BatchConversionRename:
            name = "Dávková konverze/přejmenování"
            description = "Zobrazí dialog Dávková konverze/přejmenování."
        class CaptureDialog:
            name = 'Zobrazit dialog "Sejmutí obrazovky"'
            description = 'Zobrazí dialog "Nastavení zachycení obrazovky".'
        class CloseActualWindow:
            name = "Zavřít aktuální okno"
            description = "Zavře aktuální okno (hlavní okno, prezentaci, celoobrazovkový režim, miniatury nebo dialog)."
        class ControlSwitchThumb:
            name = "Přepnout řízení v okně miniatur"
            description = "Přepne řízení v okně miniatur."
        class CopyFile:
            name = "Kopírovat soubor"
            description = "Kopíruje soubor."
        class CopyFilename:
            name = "Kopírovat název souboru do schránky"
            description = "Kopíruje název souboru do schránky."
        class CopyToClipboard:
            name = "Kopírovat obrázek do schránky"
            description = "Kopíruje obrázek do schránky."
        class CreateSelection:
            name = "Vytvořit vlastní výběr"
            description = "Vytvoří vlastní výběr."
        class CropSelectionRectangle:
            name = "Oříznout"
            description = "Ořízne vybraný obdélník."
        class CutSelectionRectangle:
            name = "Vyjmout výběr"
            description = "Vyjme vybraný obdélník."
        class DeleteFile:
            name = "Odstranit soubor"
            description = "Odstraní aktuální soubor."
        class DirectPrint:
            name = "Tisknout přímo"
            description = "Tiskne obrázek přímo - bez otevření dialogu."
        class EditDelete:
            name = "Odstranit (Vyčistit obrazovku)"
            description = "Odstraní obrázek (vyčistí obrazovku)."
        class EditMultipageTif:
            name = "Upravit vícestránkový TIF"
            description = "Úprava vícestránkového TIFu."
        class EditUndo:
            name = "Zpět (Undo)"
            description = "Zpět (Undo)."
        class EffectsSetup:
            name = "Prohlížeč efektů"
            description = "Prohlížeč efektů."
        class EnhanceColors:
            name = "Upravit barvy"
            description = "Úprava barev."
        class Exit:
            name = "Konec"
            description = "Konec."
        class FilterFactoryDialog:
            name = "Dialog Výroba filtru"
            description = "Zobrazí dialog Výroba filtru."
        class FullScreen:
            name = "Celá obrazovka"
            description = "Celá obrazovka."
        class FullScreenMode1:
            name = "Režim celá obrazovka - 1:1"
            description = "Režim celá obrazovka: Zobrazit obrázky/filmy v původní velikosti."
        class FullScreenMode2:
            name = "Režim celá obrazovka - přizpůsobit pouze velké"
            description = "Režim celá obrazovka: Přizpůsobit obrazovce pouze velké obrázky (doporučeno)."
        class FullScreenMode3:
            name = "Režim celá obrazovka - přizpůsobit všechny"
            description = "Režim celá obrazovka: Přizpůsobit obrazovce všechny obrázky/filmy."
        class FullScreenMode4:
            name = "Režim celá obrazovka - roztáhnout všechny"
            description = "Režim celá obrazovka: Roztáhnout všechny obrázky/filmy."
        class Help:
            name = "Pomoc"
            description = "Pomoc."
        class HorizontalFlip:
            name = "Horizontální překlopení"
            description = "Horizontální překlopení."
        class InsertText:
            name = "Vložit text do výběru"
            description = "Vloží text do výběru."
        class JpgLosslessOperations:
            name = "JPG bezeztrátové operace"
            description = "JPG bezeztrátové operace (PlugIn)."
        class JumpIntoToolbar:
            name = "Skočit do editačního pole nástrojové lišty"
            description = "Skočí do editačního pole nástrojové lišty."
        class LoadFirstFile:
            name = "První soubor v adresáři"
            description = "První soubor v adresáři."
        class LoadLastFile:
            name = "Poslední soubor v adresáři"
            description = "Poslední soubor v adresáři."
        class LoadNextFile:
            name = "Další soubor v adresáři"
            description = "Další soubor v adresáři."
        class LoadPrevFile:
            name = "Předchozí soubor v adresáři"
            description = "Předchozí soubor v adresáři."
        class MinimizeWindow:
            name = "Minimalizovat okno"
            description = 'Minimalizuje okno ("Boss" tlačítko).'
        class MoveFile:
            name = "Přesunout soubor"
            description = "Přesune soubor."
        class OpenBrowseDialog:
            name = 'Zobrazit dialog "Procházet-Subadresáře"'
            description = 'Zobrazí dialog "Procházet-Subadresáře".'
        class OpenDialog:
            name = 'Zobrazit dialog "Otevřít"'
            description = 'Zobrazí dialog "Otevřít".'
        class OpenInExternal:
            name = "Otevřít v externím prohlížeči"
            description = "Otevře v externím prohlížeči."
        class OpenRandomImage:
            name = "Otevřít náhodný obrázek"
            description = "Otevře náhodný obrázek."
        class OriginalSize:
            name = "Původní velikost"
            description = "Původní velikost (žádné zvětšení)."
        class PasteFromClipboard:
            name = "Vložit ze schránky"
            description = "Vloží ze schránky."
        class PreviousWallpaper:
            name = "Nastavit jako pozadí plochy - původní."
            description = "Nastaví původní pozadí plochy."
        class PrintDialog:
            name = "Zobrazit dialog Tisk"
            description = "Zobrazí dialog Tisk."
        class PropertiesDialog:
            name = "Zobrazit dialog Vlastnosti"
            description = "Zobrazí dialog Vlastnosti."
        class RedEyeReduction:
            name = "Zrdukovat červené oči (výběr)"
            description = "Provede redukci červených očí v aktuálním výběru."
        class Refresh:
            name = "Obnovit"
            description = "Aktualizuje obsah okna."
        class RenameFile:
            name = "Přejmenovat soubor"
            description = "Přejmenuje soubor."
        class ReopenFile:
            name = "Znovu otevřít"
            description = "Znovu otevře soubor."
        class ResampleDialog:
            name = "Zobrazit dialog Změnit velikost/rozlišení"
            description = "Zobrazí dialog Změnit velikost/rozlišení."
        class RotateAngle:
            name = "Uživatelská/jemná rotace"
            description = "Uživatelská/jemná rotace (podle zadaného úhlu)."
        class RotateLeft:
            name = "Otočit vlevo"
            description = "Otočí obrázek o 90° vlevo."
        class RotateRight:
            name = "Otočit vpravo"
            description = "Otočí obrázek o 90° vpravo."
        class RotationLeft:
            name = "JPG bezeztrátová rotace vlevo"
            description = "JPG bezeztrátová rotace vlevo."
        class RotationRight:
            name = "JPG bezeztrátová rotace vpravo"
            description = "JPG bezeztrátová rotace vpravo."
        class RunCommandLine:
            name = "Spustit s příkazovou řádkou"
            description = "Spustí IrfanView s příkazovou řádkou."
            cmdline = "Vložte příkazový řádek (např. /killmesoftly ):"
            err = "Nemohu najít soubor i_view32.exe !"
            help = "Pomoc"
            label = "Jmenovka této akce:"
        class RunDefault:
            name = "Spustit s přednastavenými parametry"
            description = "Spustí IrfanView s přednastavenými parametry."
            text2 = "Nemohu najít soubor i_view32.exe !"
        class RunSlideshow:
            name = "Spustit prezentaci"
            description = "Spustí IrfanView a otevře prezentaci."
            alpha = "Použít Alfa prolínání mezi obrázky"
            autoDelay = "Automaticky po nastaveném zpoždění"
            autoKeyb = "Automaticky od vstupu myši/klávesnice"
            browseTitle = "Vybraná složka:"
            close = "Zavřít IrfanView po posledním souboru"
            delay = "Zpoždění [s]:"
            dirpath = "Cesta ke složce:"
            displtext = "Zobrazit text (název souboru ...):"
            err = "Nemohu najít soubor i_view32.exe !"
            filemask = "Textové soubory (*.txt)|*.txt|Seznamy (*.lst)|*.lst|Všechny soubory (*.*)|*.*"
            filepath = "Cesta k souboru s prezentací:"
            fitAll = "Přizpůsobit všechny obrázky"
            folder = "Složka"
            help = "Pomoc"
            hideCursor = "Skrýt kurzor myši"
            high = "Výška:"
            label = "Jmenovka této prezentace:"
            lineOpt = "Příkazový řádek:"
            loop = "Smyčka"
            mask = 'Maska pro "zobrazit text":'
            mode1_1 = "Původní velikost"
            modeFull = "Celá obrazovka"
            modeWin = "Okno uprostřed obrazovky"
            monitor = "Monitor:"
            noRepeat = "Neopakovat obrázky"
            onlyBig = "Přizpůsobit pouze velké obrázky"
            radioboxfit = "Režim přizpůsobení"
            radioboxmode = "Režim prezentace"
            radioboxprogress = "Postup snímků"
            radioboxsource = "Zdroj prezentace"
            randomDelay = "Náhodně po nastaveném zpoždění"
            randomKeyb = "Náhodně od vstupu myši/klávesnice"
            resample = 'Použít funkci "Resample" (pomalejší)'
            runslideshow = "Spustit prezentaci"
            scratchAll = "Roztáhnout všechny obrázky"
            soundLoop = "Smyčka pro MP3 (hudba na pozadí)"
            suppress = "Potlačit chyby v průběhu přehrávání"
            toolTipFile = "Napište název souboru nebo kliknutím na tlačítko otevřete dialog"
            toolTipFolder = "Napište název složky nebo kliknutím na tlačítko otevřete dialog"
            txtFile = "Soubor s prezentací"
            width = "Šířka:"
            windowSize = "Velikost okna [pixely]"
        class RunWithOptions:
            name = "Spustit s možnostmi"
            description = "Spustí IrfanView s vlastními předvolbami."
            alpha = "Použít Alfa prolínání mezi obrázky"
            caption = "Záhlaví okna"
            centerImage = "Vystředit obrázek v okně"
            displtext = "Zobrazit text (název souboru ...)"
            err = "Nemohu najít soubor i_view32.exe !"
            filemask = "JPG soubory (*.jpg)|*.jpg|BMP soubory (*.bmp)|*.bmp|PNG soubory (*.png)|*.png|Všechny soubory (*.*)|*.*"
            filepath = "Cesta k souboru:"
            fitAll = "Přizpůsobit všechny obrázky"
            fsOptions = "Možnosti režimu Celá obrazovka"
            help = "Pomoc"
            hideCursor = "Skrýt kurzor myši"
            high = "Výška:"
            label = "Jmenovka této akce:"
            lineOpt = "Ostatní volby vložte do příkazového řádku:"
            mask = 'Maska pro "Zobrazit text":'
            menuBar = "Nabídková lišta"
            mode1_1 = "Původní velikost"
            modeFull = "Celá obrazovka"
            modeWin = "Okno"
            monitor = "Monitor:"
            onlyBig = "Přizpůsobit pouze velké obrázky"
            posAndSize = "Startovní pozice a velikost okna"
            radioboxmode = "Spustit v režimu"
            radioboxwinmode = "Režim přizpůsobení - Okno"
            radiofullmode = "Režim přizpůsobení - Celá obrazovka"
            resample = 'Použít funkci "Resample" (pomalejší)'
            resample2 = 'Použít funkci "Resample"'
            runwithoption = "Spustit s možnostmi"
            scratchAll = "Roztáhnout všechny obrázky"
            statusLine = "Stavový řádek"
            toolBar = "Nástrojová lišta"
            toolTipFile = "Napište název souboru nebo kliknutím na tlačítko otevřete dialog"
            width = "Šířka:"
            winMode1 = "Přizpůsobit okno obrázku"
            winMode2 = "Přizpůsobit obrázky oknu"
            winMode3 = "Přizpůsobit oknu pouze velké obrázky"
            winMode4 = "Přizpůsobit obrázky pracovní ploše"
            winMode5 = "Přizpůsobit ploše pouze velké obrázky"
            winMode6 = "Nepřizpůsobovat"
            winMode7 = "Přizpůsobit obrázky šířce prac. plochy"
            winMode8 = "Přizpůsobit obrázky výšce prac. plochy"
            windowHide = "Skrýt prvky okna (vybráno=skrýt)"
            windowOption = "Možnosti režimu Okno"
            xCoord = "X souřadnice:"
            yCoord = "Y souřadnice:"
        class SaveAs:
            name = 'Zobrazit dialog "Uložit jako"'
            description = 'Zobrazí dialog "Uložit jako".'
        class SaveDialog:
            name = 'Zobrazit dialog "Uložit"'
            description = 'Zobrazí dialog "Uložit".'
        class ScrollDownOrNext:
            name = "Dolů nebo další soubor"
            description = "Otevře další soubor ve složce anebo posune obrázek dolů."
        class ScrollImageDown:
            name = "Posunout dolů"
            description = "Posune obrázek dolů."
        class ScrollImageUp:
            name = "Posunout nahoru"
            description = "Posune obrázek nahoru."
        class ScrollLeftOrPrevious:
            name = "Vlevo nebo předchozí soubor"
            description = "Posune obrázek vlevo nebo otevře předchozí soubor."
        class ScrollRightOrNext:
            name = "Vpravo nebo další soubor"
            description = "Posune obrázek vpravo nebo otevře další soubor."
        class ScrollToBeginOrFirstFile:
            name = "Posunout na začátek nebo otevřít první soubor"
            description = "Posune na začátek (horizontálně) nebo otevře první soubor ve složce."
        class ScrollToEndOrLastFile:
            name = "Posunout na konec nebo otevřít poslední soubor"
            description = "Posune na konec (horizontálně) nebo otevře poslední soubor ve složce."
        class ScrollUpOrPrevious:
            name = "Nahoru nebo předchozí soubor"
            description = "Otevře předchozí soubor ve složce anebo posune obrázek nahoru."
        class SearchFiles:
            name = "Hledat soubory"
            description = "Hledá soubory."
        class SelectAllThumb:
            name = "Vybrat všechny miniatury"
            description = "Vybere všechny miniatury (v okně miniatur)."
        class SendByMail:
            name = "Poslat obrázek e-mailem"
            description = "Pošle obrázek e-mailem."
        class Sharpen:
            name = "Zaostřit"
            description = "Zaostří obrázek."
        class ShowCommentDialog:
            name = 'Zobrazit dialog "Komentář JPG souboru"'
            description = 'Zobrazí dialog "Komentář JPG souboru".'
        class ShowExifDialog:
            name = 'Zobrazit dialog "EXIF info"'
            description = 'Zobrazí dialog "EXIF info".'
        class ShowInHexViewer:
            name = "Zobrazit v HEX prohlížeči"
            description = "Otevře obrázek v HEX prohlížeči."
        class ShowInformation:
            name = "Zobrazit informace o obrázku"
            description = "Zobrazí informace o obrázku."
        class ShowIptcDialog:
            name = "Zobrazit dialog IPTC"
            description = "Zobrazí dialog IPTC."
        class ShowNextPgOrFile:
            name = "Další stránku nebo soubor"
            description = "Zobrazí další stránku vícestránkového obrázku nebo otevře další obrázek ve složce."
        class ShowPrevPgOrFile:
            name = "Předchozí stránku nebo soubor"
            description = "Zobrazí předchozí stránku vícestránkového obrázku nebo otevře předchozí obrázek ve složce."
        class SlideshowDialog:
            name = "Zobrazit dialog Prezentace"
            description = "Zobrazí dialog Prezentace."
        class StartDirSlideshow:
            name = "Spustit prezentaci ve složce"
            description = "Spustí prezentaci ze souborů aktuální složky."
        class StopAnimation:
            name = "Zastavit animaci"
            description = "Zastaví GIF nebo ANI animaci."
        class SwitchMainThumbnail:
            name = "Přepnout okno hlavní/miniatury"
            description = "Přepne mezi hlavním oknem a oknem miniatur (je-li viditelné)."
        class Thumbnails:
            name = "Miniatury"
            description = "Miniatury."
        class ToggleAutSlideshow1:
            name = 'Spustit/zastavit "Prezentaci v okně"'
            description = 'Spustí/zastaví  "Prezentaci v okně".'
        class ToggleAutSlideshow2:
            name = "Zastavit/spustit prezentaci"
            description = "Zastaví prezentaci. Při opětovném použití prezentace pokračuje."
        class ToggleCaption:
            name = "Zobrazit/skrýt záhlaví okna"
            description = "Zobrazí/skryje záhlaví okna."
        class ToggleFit:
            name = "Přizpůsobit ploše/přizpůsobit obrázku"
            description = 'Přepíná mezi "Přizpůsobit obrázky ploše" a "Přizpůsobit okno obrázku".'
        class ToggleLockZoom:
            name = "Zamknout/odemknout zvětšení"
            description = "Zamkne/odemkne zvětšení (také v režimu Celá obrazovka)."
        class ToggleMenuBar:
            name = "Zobrazit/skrýt nabídkovou lištu"
            description = "Zobrazí/skryje nabídkovou lištu."
        class ToggleSlideshow:
            name = "Zobrazit/skrýt text (celá obrazovka/prezentace)"
            description = "Zobrazí/skryje text (v režimech celá obrazovka/prezentace)."
        class ToggleStatusBar:
            name = "Zobrazit/skrýt stavový řádek"
            description = "Zobrazí/skryje stavový řádek."
        class ToggleToolbar:
            name = "Zobrazit/skrýt nástrojovou lištu"
            description = "Zobrazí/skryje nástrojovou lištu."
        class VerticalFlip:
            name = "Vertikální překlopení"
            description = "Vertikální překlopení."
        class WallpaperCentered:
            name = "Nastavit jako pozadí plochy - na střed"
            description = "Nastaví obrázek jako pozadí plochy - na střed."
        class WallpaperStretched:
            name = "Nastavit jako pozadí plochy - roztáhnout"
            description = "Nastaví obrázek jako pozadí plochy - roztáhnout"
        class WallpaperTiled:
            name = "Nastavit jako pozadí plochy - vedle sebe"
            description = "Nastaví obrázek jako pozadí plochy - vedle sebe"
        class ZoomIn:
            name = "Zvětšit"
            description = "Zvětší obrázek."
        class ZoomOut:
            name = "Zmenšit"
            description = "Zmenší obrázek."
    class Joystick:
        name = "Pákový ovladač"
        description = "Umožňuje použít pákové ovladače a gamepady jako vstupní zařízení pro EventGhost."
    class Keyboard:
        name = "Klávesnice"
        description = "Tento plugin generuje události stisknutím kláves (horké klávesy)."
    class MediaMonkey:
        name = "MediaMonkey"
        description = 'Přidává podporu funkcí pro řízení programu <a href="http://www.MediaMonkey.com/">MediaMonkey</a>.'
        errorConnect = "MediaMonkey není spuštěn nebo připojen"
        errorNoWindow = "Nemohu najít okno MediaMonkey"
        extrGrpDescr = "Zde je akce pro zápis některých parametrů do MediaMonkey."
        extrGrpName = "Zápis do MediaMonkey"
        infoGrpDescr = "Zde najdete akce pro získávání informací z MediaMonkey."
        infoGrpName = "Získávání informací"
        levelGrpDescr = "Zde najdete další akce pro řízení MediaMonkey (hlasitost, stereováha, posouvání)."
        levelGrpName = "Další řízení MediaMonkey"
        mainGrpDescr = "Zde najdete akce pro hlavní řízení MediaMonkey."
        mainGrpName = "Hlavní řízení MediaMonkey"
        class BalanceLeft:
            name = "Stereováha vlevo x%"
            description = "Stereováha vlevo x%."
            label_conf = "Krok stereováhy:"
            label_tree = "Stereováhu vlevo o "
        class BalanceRight:
            name = "Stereováha vpravo x%"
            description = "Stereováha vpravo x%."
            label_conf = "Krok stereováhy:"
            label_tree = "Stereováhu vpravo o "
        class DiscretePause:
            name = "Šetrně zastavit"
            description = "Hraje-li MediaPlayer, zastaví ho. Jinak nedělá nic."
        class Exit:
            name = "Ukončit MediaMonkey"
            description = "Ukončí MediaMonkey."
        class GetBalance:
            name = "Získat stereováhu"
            description = "Získá stereováhu."
        class GetBasicSongInfo:
            name = "Získat základní informace"
            description = "Získá základní informace o aktuální skladbě."
            album = "Album"
            albumartist = "Interpret alba"
            artist = "Interpret"
            comment = "Komentář"
            filename = "Název souboru"
            filepath = "Cesta"
            genre = "Žánr"
            rating = "Hodnocení"
            track = "Skladba č."
            tracktitle = "Název"
            year = "Rok"
        class GetClassificationInfo:
            name = "Získat klasifikaci"
            description = "Získá informace o klasifikaci aktuální skladby."
            custom1 = "Vlastní 1"
            custom2 = "Vlastní 2"
            custom3 = "Vlastní 3"
            mood = "Nálada"
            occasion = "Příležitost"
            quality = "Kvalita"
            tempo = "Tempo"
        class GetDetailSongInfo:
            name = "Získat detailní informace"
            description = "Získá detailní informace o aktuální skladbě."
            BPM = "BPM"
            ISRC = "ISRC"
            copyright = "Copyright"
            encoder = "Enkodér"
            involvedpeople = "Další osoby"
            lyricist = "Textař"
            originalartist = "Původní interpret"
            originallyricist = "Původní textař"
            originaltitle = "Původní název"
            publisher = "Vydavatel"
        class GetPosition:
            name = "Získat pozici v ms"
            description = "Získá pozici v ms."
        class GetRepeat:
            name = "Získat nepřetržité hraní"
            description = "Získá informaci o nastavení funkce nepřetržité hraní."
        class GetShuffle:
            name = "Získat zamíchat skladby"
            description = "Získá informaci o nastavení funkce zamíchat skladby."
        class GetStatus:
            name = "Získat stav"
            description = "Získá informaci, v jakém stavu je MediaMonkey (vrací řetězec Playing, Paused nebo Stoped)."
        class GetTechnicalSongInfo:
            name = "Získat technické informace"
            description = "Získá technické informace o aktuální skladbě."
            VBR = "VBR"
            bitrate = "Bitrate"
            counter = "Počet přehrání"
            filesize = "Velikost"
            frequency = "Vzorkovací fr."
            lastplayed = "Naposledy hráno"
            length = "Délka"
            leveling = "Vyrovnání"
            stereo = "Stereo"
        class GetUniversal:
            name = "Získat univerzální informaci"
            description = "Získá univerzální informaci"
            get = "Získat "
            label = "Výběr požadované informace:"
            class Properties:
                AlbumArtCount = "Počet obrázků alba"
                AlbumArtistName = "Jméno interpreta alba"
                AlbumLength = "Délka alba"
                AlbumLengthString = "Řetězec délka alba"
                AlbumName = "Jméno alba"
                ArtistCount = "Počet intepretů"
                ArtistName = "Jméno interpreta"
                Author = "Autor"
                BPM = "BPM"
                Band = "Skupina/Orchestr"
                Bitrate = "Bitrate"
                Channels = "Stereo"
                Comment = "Komentář"
                Conductor = "Dirigent"
                Copyright = "Copyright"
                Custom1 = "Vlastní 1"
                Custom2 = "Vlastní 2"
                Custom3 = "Vlastní 3"
                DateAdded = "Datum přidání"
                Encoder = "Ennkodér"
                FileLength = "Délka souboru"
                FileModified = "Soubor změněn"
                Genre = "Žánr"
                ISRC = "ISRC"
                InvolvedPeople = "Další osoby"
                IsntInDB = "Není v databázi"
                LastPlayed = "Naposledy hráno"
                Leveling = "Vyrovnání"
                Lyricist = "Textař"
                Lyrics = "Text"
                MediaDriveLetter = "Písmeno media (disku)"
                MediaDriveType = "Typ média"
                MediaLabel = "Pojmenování média"
                MediaSerialNumber = "Sériové číslo média"
                Mood = "Nálada"
                MusicComposer = "Skladatel"
                Occasion = "Příležitost"
                OriginalArtist = "Původní interpret"
                OriginalLyricist = "Původní textař"
                OriginalTitle = "Původní název"
                OriginalYear = "Původní rok"
                Path = "Cesta"
                PeakValue = "Vrcholová úroveň"
                PlayCounter = "Počet přehrání"
                PlaylistOrder = "Číslo seznamu"
                Preview = "Náhled"
                PreviewPath = "Cesta náhledu"
                Publisher = "Vydavatel"
                Quality = "Kvalita"
                Rating = "Hodnocení"
                RatingString = "Řetězec hodnocení"
                SampleRate = "Vzorkovací fr."
                SongLength = "Délka skladby"
                SongLengthString = "Řezězec délka skladby"
                Tempo = "Tempo"
                Title = "Název"
                TrackOrder = "Číslo stopy"
                VBR = "VBR"
                Year = "Rok"
        class GetVolume:
            name = "Získat hlasitost"
            description = "Získá hlasitost."
        class Next:
            name = "Další"
            description = "Skočí na další skladbu"
        class Play:
            name = "Hrát"
            description = "Spustí přehrávání."
        class Previous:
            name = "Předchozí"
            description = "Skočí na předchozí skladbu"
        class Seek:
            name = "Skočit vpřed nebo vzad o x%"
            description = "Skočí vpřed nebo vzad o x%."
            btnBackward = "Vzad"
            btnForward = "Vpřed"
            label = "Délka skoku (%):"
            radiobox = "Směr posouvání"
            tree_lab1 = "Skočit "
            tree_lab2 = "vzad"
            tree_lab3 = "vpřed"
        class SetBalance:
            name = "Nastavit stereováhu"
            description = "Nastaví stereováhu."
            label_conf = "Streováha (-100 ... 100):"
            label_tree = "Nastavit stereováhu na "
        class SetVolume:
            name = "Nastavit hlasitost"
            description = "Nastaví hlasitost na dané procento (%)."
            label_conf = "Úroveň hlasitosti:"
            label_tree = "Nastavit úroveň hlasitosti "
        class Start:
            name = "Spustit nebo připojit MediaMonkey"
            description = "Spustí nebo připojí MediaMonkey pomocí COM-API."
            error = "Nemohu se připojit k MediaMonkey"
        class Stop:
            name = "Stop"
            description = "Simuluje stisk tlačítka Stop."
        class ToggleMute:
            name = "Umlčet/Obnovit"
            description = "Umlčí nebo obnoví původní hlasitost."
        class TogglePlay:
            name = "Hrát/Pozastavit"
            description = "Spouští anebo pozastavuje přehrávání."
        class VolumeDown:
            name = "Snížit hlasitost"
            description = "Sníží hlasitost o x%."
            label_conf = "Krok v %:"
            label_tree = "Snížit hlasitost o "
        class VolumeUp:
            name = "Zvýšit hlasitost"
            description = "Zvýší hlasitost o x%."
            label_conf = "Krok v %:"
            label_tree = "Zvýšit hlasitost o "
        class WritingToMM:
            name = "Zapsat do databáze MM"
            description = "Zápis některých parametrů do databáze MediaMonkey."
            checkboxlabel = "Zapsat také do ID3 tagu"
            label = "Výběr požadované vlastnosti:"
            set = "Nastavit "
            class Properties:
                Comment = "Komentář"
                Custom1 = "Vlastní 1"
                Custom2 = "Vlastní 2"
                Custom3 = "Vlastní 3"
                Genre = "Žánr"
                Mood = "Nálada"
                Occasion = "Příležitost"
                Quality = "Kvalita"
                Rating = "Hodnocení"
                Tempo = "Tempo"
    class MediaPlayerClassic:
        name = "Media Player Classic"
        description = "Přidává podporu funkcí k ovládání aplikace  Media Player Classic.\n\n<p>Pouze pro verzi <b>6.4.8.9</b> nebo novější.</p>\n<p>Plugin nebude pracovat se staršími verzemi MPC !</p>\n<p>\n<a href=http://www.eventghost.net/forum/viewtopic.php?t=17>Hlášení o chybách</a></p>\n<p><a href=http://sourceforge.net/projects/guliverkli/>\nMedia Player Classic SourceForge Project</a></p>"
        class AlwaysOnTop:
            name = "Vždy na vrchu"
            description = "Vždy na vrchu"
        class AudioDelayAdd10ms:
            name = "Zpoždění zvuku +10ms"
            description = "Zpoždění zvuku +10ms"
        class AudioDelaySub10ms:
            name = "Zpoždění zvuku -10ms"
            description = "Zpoždění zvuku -10ms"
        class BossKey:
            name = 'Tlačítko "Šéf" (Boss)'
            description = 'Tlačítko "Šéf" (Boss)'
        class Close:
            name = "Zavřít soubor"
            description = "Zavře soubor"
        class DVDAngleMenu:
            name = "DVD nabídka úhlů pohledu"
            description = "DVD nabídka úhlů pohledu"
        class DVDAudioMenu:
            name = "DVD nabídka - zvuk"
            description = "DVD nabídka - zvuk"
        class DVDChapterMenu:
            name = "DVD nabídka - kapitola"
            description = "DVD nabídka - kapitola"
        class DVDMenuActivate:
            name = "DVD - aktivace nabídky"
            description = "DVD - aktivace nabídky"
        class DVDMenuBack:
            name = "DVD nabídka - zpět"
            description = "DVD nabídka - zpět"
        class DVDMenuDown:
            name = "DVD nabídka - dolů"
            description = "DVD nabídka - dolů"
        class DVDMenuLeave:
            name = "DVD nabídka - opuštění"
            description = "DVD nabídka - opuštění"
        class DVDMenuLeft:
            name = "DVD nabídka - vlevo"
            description = "DVD nabídka - vlevo"
        class DVDMenuRight:
            name = "DVD nabídka - vpravo"
            description = "DVD nabídka - vpravo"
        class DVDMenuUp:
            name = "DVD nabídka - nahoru"
            description = "DVD nabídka - nahoru"
        class DVDNextAngle:
            name = "DVD - další úhel pohledu"
            description = "DVD - další úhel pohledu"
        class DVDNextAudio:
            name = "DVD - další zvuková stopa"
            description = "DVD - další zvuková stopa"
        class DVDNextSubtitle:
            name = "DVD - další titulky"
            description = "DVD - další titulky"
        class DVDOnOffSubtitle:
            name = "DVD - zapnout/vypnout titulky"
            description = "DVD - zapne/vypne titulky"
        class DVDPrevAngle:
            name = "DVD - předchozí úhel pohledu"
            description = "DVD - předchozí úhel pohledu"
        class DVDPrevAudio:
            name = "DVD - předchozí zvuková stopa"
            description = "DVD - předchozí zvuková stopa"
        class DVDPrevSubtitle:
            name = "DVD - předchozí titulky"
            description = "DVD - předchozí titulky"
        class DVDRootMenu:
            name = "DVD - hlavní nabídka"
            description = "DVD - hlavní nabídka"
        class DVDSubtitleMenu:
            name = "DVD - nabídka titulků"
            description = "DVD - nabídka titulků"
        class DVDTitleMenu:
            name = "DVD - úvodní nabídka"
            description = "DVD - úvodní nabídka"
        class DecreaseRate:
            name = "Snížit rychlost"
            description = "Snížení rychlosti"
        class Exit:
            name = "Ukončit aplikaci"
            description = "Ukončí aplikaci"
        class FiltersMenu:
            name = "Nabídka filtrů"
            description = "Nabídka filtrů"
        class FrameStep:
            name = "O snímek vpřed"
            description = "O snímek vpřed"
        class FrameStepBack:
            name = "O snímek vzad"
            description = "O snímek vzad"
        class Fullscreen:
            name = "Na celou obrazovku"
            description = "Na celou obrazovku"
        class FullscreenWOR:
            name = "Na celou obrazovku beze změny rozlišení"
            description = "Na celou obrazovku beze změny rozlišení"
        class GoTo:
            name = "Přejít na"
            description = "Přejít na"
        class IncreaseRate:
            name = "Zvýšit rychlost"
            description = "Zvýšení rychlosti"
        class JumpBackwardKeyframe:
            name = "Skok dozadu - klíčové políčko"
            description = "Skok dozadu - klíčové políčko"
        class JumpBackwardLarge:
            name = "Skok dozadu - velký"
            description = "Skok dozadu - velký"
        class JumpBackwardMedium:
            name = "Skok dozadu - střední"
            description = "Skok dozadu - střední"
        class JumpBackwardSmall:
            name = "Skok dozadu - malý"
            description = "Skok dozadu - malý"
        class JumpForwardKeyframe:
            name = "Skok dopředu - klíčové políčko"
            description = "Skok dopředu - klíčové políčko"
        class JumpForwardLarge:
            name = "Skok dopředu - velký"
            description = "Skok dopředu - velký"
        class JumpForwardMedium:
            name = "Skok dopředu - střední"
            description = "Skok dopředu - střední"
        class JumpForwardSmall:
            name = "Skok dopředu - malý"
            description = "Skok dopředu - malý"
        class LoadSubTitle:
            name = "Načíst titulky"
            description = "Načtení titulků"
        class Next:
            name = "Další"
            description = "Další"
        class NextAudio:
            name = "Další zvuková stopa"
            description = "Další zvuková stopa"
        class NextAudioOGM:
            name = "Další zvuková stopa OGM"
            description = "Další zvuková stopa OGM"
        class NextPlaylistItem:
            name = "Další položka playlistu"
            description = "Další položka playlistu"
        class NextSubtitle:
            name = "Další titulky"
            description = "Další titulky"
        class NextSubtitleOGM:
            name = "Další tituky OGM"
            description = "Další tituky OGM"
        class OnOffSubtitle:
            name = "Zapnout/Vypnout titulky"
            description = "Zapnout/Vypnout titulky"
        class OpenDVD:
            name = "Otevřít DVD"
            description = "Otevře DVD"
        class OpenDevice:
            name = "Otevřít zařízení"
            description = "Otevře zařízení"
        class OpenFile:
            name = "Otevřít soubor"
            description = "Otevře soubor"
        class Options:
            name = "Možnosti"
            description = "Možnosti"
        class Pause:
            name = "Pozastavit"
            description = "Pozastaví přehrávání"
        class Play:
            name = "Přehrát"
            description = "Spustí přehrávání"
        class PlayPause:
            name = "Přehrát/Pozastavit"
            description = "Spustí/pozastaví přehrávání"
        class PlayerMenuLong:
            name = "Nabídka přehrávače - dlouhá"
            description = "Nabídka přehrávače - dlouhá"
        class PlayerMenuShort:
            name = "Nabídka přehrávače - krátká"
            description = "Nabídka přehrávače - krátká"
        class PnSCenter:
            name = "Pan & Scan - vycentrovat"
            description = "Pan & Scan - vycentruje"
        class PnSDecHeight:
            name = "Pan & Scan - zmenšit výšku"
            description = "Pan & Scan - zmenší výšku"
        class PnSDecSize:
            name = "Pan & Scan - zmenšit velikost"
            description = "Pan & Scan - zmenší velikost"
        class PnSDecWidth:
            name = "Pan & Scan - zmenšit šířku"
            description = "Pan & Scan - zmenší šířku"
        class PnSDown:
            name = "Pan & Scan - posunout dolů"
            description = "Pan & Scan - posune dolů"
        class PnSDownLeft:
            name = "Pan & Scan - posunout dolů/doleva"
            description = "Pan & Scan - posune dolů/doleva"
        class PnSDownRight:
            name = "Pan & Scan - posunout dolů/doprava"
            description = "Pan & Scan - posune dolů/doprava"
        class PnSIncHeight:
            name = "Pan & Scan - zvětšit výšku"
            description = "Pan & Scan - zvětší výšku"
        class PnSIncSize:
            name = "Pan & Scan - zvětšit velikost"
            description = "Pan & Scan - zvětší velikost"
        class PnSIncWidth:
            name = "Pan & Scan - zvětšit šířku"
            description = "Pan & Scan - zvětší šířku"
        class PnSLeft:
            name = "Pan & Scan - posunout doleva"
            description = "Pan & Scan - posune doleva"
        class PnSReset:
            name = "Pan & Scan - výchozí nastavení"
            description = "Pan & Scan - výchozí nastavení"
        class PnSRight:
            name = "Pan & Scan - posunout doprava"
            description = "Pan & Scan - posune doprava"
        class PnSRotateAddX:
            name = "Pan & Scan - rotovat X+"
            description = "Pan & Scan - rotuje X+"
        class PnSRotateAddY:
            name = "Pan & Scan - rotovat Y+"
            description = "Pan & Scan - rotuje Y+"
        class PnSRotateAddZ:
            name = "Pan & Scan - rotovat Z+"
            description = "Pan & Scan - rotuje Z+"
        class PnSRotateSubX:
            name = "Pan & Scan - rotovat X-"
            description = "Pan & Scan - rotuje X-"
        class PnSRotateSubZ:
            name = "Pan & Scan - rotovat Z-"
            description = "Pan & Scan - rotuje Z-"
        class PnSUp:
            name = "Pan & Scan - posunout nahoru"
            description = "Pan & Scan - posune nahoru"
        class PnSUpLeft:
            name = "Pan & Scan - posunout nahoru/doleva"
            description = "Pan & Scan - posune nahoru/doleva"
        class PnSUpRight:
            name = "Pan & Scan - posunout nahoru/doprava"
            description = "Pan & Scan - posune nahoru/doprava"
        class PnsRotateSubY:
            name = "Pan & Scan - rotovat Y-"
            description = "Pan & Scan - rotuje Y-"
        class PrevAudio:
            name = "Předchozí zvuková stopa"
            description = "Předchozí zvuková stopa"
        class PrevAudioOGM:
            name = "Předchozí zvuková stopa OGM"
            description = "Předchozí zvuková stopa OGM"
        class PrevSubtitle:
            name = "Předchozí titulky"
            description = "Předchozí titulky"
        class PrevSubtitleOGM:
            name = "Předchozí titulky OGM"
            description = "Předchozí titulky OGM"
        class Previous:
            name = "Předchozí"
            description = "Předchozí"
        class PreviousPlaylistItem:
            name = "Předchozí položka playlistu"
            description = "Předchozí položka playlistu"
        class Properties:
            name = "Vlastnosti"
            description = "Vlastnosti"
        class QuickOpen:
            name = "Rychle otevřít soubor"
            description = "Dialog pro rychlé otevření souboru"
        class ReloadSubtitles:
            name = "Znovu načíst titulky"
            description = "Nové načtení titulků"
        class ResetRate:
            name = "Výchozí rychlost"
            description = "Výchozí rychlost"
        class SaveAs:
            name = "Uložit jako"
            description = "Uložit jako"
        class SaveImage:
            name = "Uložit obrázek"
            description = "Uloží obrázek"
        class SaveImageAuto:
            name = "Uložit miniatury"
            description = "Aktivuje ukládání miniatur"
        class SaveSubtitle:
            name = "Uložit titulky"
            description = "Uloží titulky"
        class Stop:
            name = "Zastavit"
            description = "Zastaví přehrávání"
        class ToggleCaptionMenu:
            name = "Skrýt/Zobrazit záhlaví okna a hlavní nabídku"
            description = "Skryje/zobrazí záhlaví okna a hlavní nabídku"
        class ToggleCaptureBar:
            name = "Skrýt/Zobrazit panel záznamu (Record)"
            description = "Skryje/zobrazí panel záznamu (Record)"
        class ToggleControls:
            name = "Skrýt/Zobrazit lištu ovládání"
            description = "Skryje/zobrazí lištu ovládání"
        class ToggleInformation:
            name = "Skrýt/Zobrazit panel  informací"
            description = "Skryje/zobrazí panel  informací"
        class TogglePlaylistBar:
            name = "Skrýt/Zobrazit okno playlistu"
            description = "Skryje/zobrazí okno playlistu"
        class ToggleSeeker:
            name = "Skrýt/Zobrazit panel hledání (posuvník)"
            description = "Skryje/zobrazí panel hledání (posuvník)"
        class ToggleShaderEditorBar:
            name = "Skrýt/Zobrazit panel editoru stínování"
            description = "Skryje/zobrazí panel editoru stínování"
        class ToggleStatistics:
            name = "Skrýt/Zobrazit panel statistik"
            description = "Skryje/zobrazí panel statistik"
        class ToggleStatus:
            name = "Skrýt/Zobrazit stavový řádek"
            description = "Skryje/zobrazí stavový řádek"
        class ToggleSubresyncBar:
            name = "Skrýt/Zobrazit lištu subresync"
            description = "Skryje/zobrazí lištu subresync"
        class VidFrmDouble:
            name = "Výřez videa - dvojnásobná velikost"
            description = "Výřez videa - dvojnásobná velikost"
        class VidFrmHalf:
            name = "Výřez videa - poloviční velikost"
            description = "Výřez videa - poloviční velikost"
        class VidFrmInside:
            name = "Výřez videa - dotknout se okna zevnitř"
            description = "Výřez videa - dotknout se okna zevnitř"
        class VidFrmNormal:
            name = "Výřez videa - standardní velikost"
            description = "Výřez videa - standardní velikost"
        class VidFrmOutside:
            name = "Výřez videa - dotknout se okna zvenčí"
            description = "Výřez videa - dotknout se okna zvenčí"
        class VidFrmStretch:
            name = "Výřez videa - roztáhnout do okna"
            description = "Výřez videa - roztáhnout do okna"
        class ViewCompact:
            name = "Předvolby - vzhled kompaktní"
            description = "Předvolby - vzhled kompaktní"
        class ViewMinimal:
            name = "Předvolby - vzhled minimální"
            description = "Předvolby - vzhled minimální"
        class ViewNormal:
            name = "Předvolby - vzhled normální"
            description = "Předvolby - vzhled normální"
        class VolumeDown:
            name = "Hlasitost - snížit"
            description = "Hlasitost - snížit"
        class VolumeMute:
            name = "Hlasitost - ztlumit"
            description = "Hlasitost - ztlumit"
        class VolumeUp:
            name = "Hlasitost - zvýšit"
            description = "Hlasitost - zvýšit"
        class Zoom100:
            name = "Velikost - 100%"
            description = "Velikost - 100%"
        class Zoom200:
            name = "Velikost - 200%"
            description = "Velikost - 200%"
        class Zoom50:
            name = "Velikost - 50%"
            description = "Velikost - 50%"
    class Multitap:
        name = "Multitap"
        description = "Umožňuje vícenásobné použití tlačítek (jednak obdoba psaní SMS na mobilních telefonech, jednak vlastní nabídky) a zadávání vícemístných čísel."
        assignError = 'Konfigurace "%s" neexistuje!'
        delete = "Odstranit"
        evtString = "Jméno a formát události:"
        genPayload = "Generovat jako náklad"
        genSuffix = "Generovat jako sufix události"
        insert = "Přidat novou"
        label = "Jméno konfigurace:"
        labelMode = "Režim multitaperu:"
        labelTimeout1 = "Časový dohled:"
        labelTimeout2 = "(0 = bez časového dohledu)"
        menuPreview = "Seznam konfigurací:"
        numpad = "Numpad (numerický řetězec)"
        ownOSD = "Používat OSD"
        param = "Konfigurační parametry"
        singleKey = "Jednotlačítkový"
        string = "Jako SMS"
        class BackSpace:
            name = "Vymazat (backspace)"
            description = "Vymaže poslední znak (backspace)."
        class Cancel:
            name = "Storno"
            description = "Ukončí (stornuje) akci bez generování události."
        class Enter:
            name = "Enter"
            description = "Ukončí zadávání znaků a spouští generování události (bez čekání na timeout)."
        class Key:
            name = "Klávesa (tlačítko)"
            description = "Akce po stisknutí klávesy (tlačítka)."
            configLabel = "Konfigurace:"
            delete = "Odstranit"
            eventPayload = "Jméno (náklad) události:"
            eventSuffix = "Jméno (sufix) události:"
            insert = "Přidat nové"
            label_1 = "Znaky při Caps Lock OFF:"
            label_2 = "Znaky při Caps Lock ON:"
            label_3 = "Číslice:"
            listEventPayload = "Nabídka (seznam) :"
            listEventSuffix = "Nabídka (seznam) :"
            warning = "Není povoleno použít znak MEZERA\nna první nebo poslední pozici řetězce !"
        class Shift:
            name = "Caps Lock"
            description = "V režimu SMS přepíná mezi dvěma seznamy znaků."
    class NetworkReceiver:
        name = "Síťový přijímač událostí"
        description = 'Přijímá události od pluginu "Síťový vysílač událostí"'
        eventPrefix = "Prefix události:"
        password = "Heslo:"
        port = "Port:"
    class NetworkSender:
        name = "Síťový vysílač událostí"
        description = 'Prostřednictvím TCP/IP vysílá události k pluginu "Síťový přijímač událostí".'
        host = "Hostitel:"
        password = "Heslo:"
        port = "Port:"
        class Map:
            name = "Odeslat"
            description = "Odesílaná událost"
            parameterDescription = "Identifikátor odesílané události:"
    class Serial:
        name = "Sériový port"
        description = "Libovolná komunikace přes sériový port.\n<br>Volitelně může generovat události.\n\n<p><b>Terminátor</b> je řetězec znaků, podle kterého při generování události plugin identifikuje konec přijatých dat."
        baudrate = "Bitů za sekundu:"
        bytesize = "Datových bitů:"
        codecChoices = [
            "Systémová kódová stránka",
            "HEX",
            "Latin-1",
            "UTF-8",
            "UTF-16",
            "Python escape řetězec",
        ]
        encoding = "Kódování:"
        eventPrefix = "Prefix události:"
        flowcontrol = "Řízení toku:"
        generateEvents = "Generovat události z příchozích dat"
        handshakes = [
            "Žádné",
            "Xon / Xoff",
            "Hardwarové",
        ]
        parities = [
            "Žádná",
            "Lichá",
            "Sudá",
        ]
        parity = "Parita:"
        port = "Port:"
        stopbits = "Počet stop-bitů:"
        terminator = "Terminátor:"
        class Read:
            name = "Příjem dat"
            description = "Příjem dat"
            read_all = "Přijme tolik bytů, kolik jich je právě k dispozici"
            read_some = "Přijme přesně tento počet bytů:"
            read_time = "a počká na ně tento maximální počet milisekund:"
        class Write:
            name = "Vysílání dat"
            description = "Vysílání dat"
    class Speech:
        name = "Hlas"
        description = "Použije službu převod textu na řeč Microsoft Speech API (SAPI)"
        class TextToSpeech:
            name = "Převod textu na řeč"
            description = "Používá Microsoft Speech API (SAPI) k převodu textu na řeč."
            buttonInsertDate = "Vložit aktuální datum"
            buttonInsertTime = "Vložit aktuální čas"
            errorCreate = "Nemohu vytvořit hlasový objekt"
            errorNoVoice = "Hlas se jménem %s není dostupný"
            fast = "Rychle"
            label = "Vyslovit: %s"
            labelRate = "Rychlost:"
            labelVoice = "Hlas:"
            labelVolume = "Hlasitost:"
            loud = "Nahlas"
            normal = "Normálně"
            silent = "Tiše"
            slow = "Pomalu"
            textBoxLabel = "Text"
            voiceProperties = "Vlastnosti hlasu"
    class SysTrayMenu:
        name = "Nabídka v oznamovací oblasti"
        description = "Umožňuje přidat uživatelskou nabídku do systémové nabídky EventGhost (SysTrayMenu)."
        addBox = "Přidat:"
        addItemButton = "Položka nabídky"
        addSeparatorButton = "Oddělovač"
        deleteButton = "Odstranit"
        editEvent = "Editovat:"
        editLabel = "Nápis:"
        eventHeader = "Událost"
        labelHeader = "Nápis"
        unnamedEvent = "Událost_%s"
        unnamedLabel = "Nová položka %s"
        class Disable:
            name = "Zakázat položku"
            description = "Zakáže položku nabídky."
        class Enable:
            name = "Povolit položku"
            description = "Povolí položku nabídky."
    class Task:
        name = "Správce úloh"
        description = "Generuje události, související se správou úloh systému Windows."
    class Timer:
        name = "Časovač"
        description = "Generuje události po nastavitelné době a opakuje je v daném intervalu.\nOpakování může být nekonečné anebo je možné zadat počet opakování."
        colLabels = (
            "Název časovače",
            "Čas spuštění",
            "Příští událost",
            "ID události",
            "Opakováno/zbývá",
            "Opakovat",
            "Interval",
        )
        listhl = "Právě teď aktivní časovače:"
        stopped = "Plugin zastaven"
        timerFinished = "Časovač ukončen"
        class TimerAction:
            name = "Spuštění nového nebo změna běžícího časovače"
            description = "Umožňuje spustit, zastavit nebo resetovat časovače, které mohou generovat události po nastavené době"
            actions = (
                "Restartovat časovač se současným nastavením",
                "Restartovat časovač (pouze pokud běží)",
                "Vynulovat počítadlo",
                "Zrušit časovač",
            )
            addCounterToName = "připojit stav počítadla k ID události"
            eventName = "ID události:"
            interval1 = "Interval:"
            interval2 = "sekund"
            labelStart = 'Spustit časovač "%s" (%s opakování, interval %.2f sekund)'
            labelStartOneTime = 'Spustit časovač "%s"'
            labelStartUnlimited = 'Spustit časovač "%s" (nekonečné opakování, interval %.2f sekund)'
            labels = (
                'Restartovat časovač "%s"',
                'Restartovat časovač "%s" pouze pokud běží',
                'Resetovat počítadlo časovače "%s"',
                'Zrušit časovač "%s"',
            )
            loop1 = "Opakování:"
            loop2 = "(0 = nekonečné)"
            showRemaingLoopsText = "počítadlo ukazuje zbývající počet opakování"
            start = "Spustit nový časovač (právě běžící časovač se stejným názvem bude zrušen)"
            startTime = "Spustit:"
            startTimeTypes = (
                "okamžitě",
                "po uplynutí doby intervalu",
                "přesně v tento čas (HH:MM:SS)",
                "po uplynutí této doby (HH:MM:SS)",
                "v příští celé minutě",
                "v příští celé 5-minutě",
                "v příští celé čtvthodině",
                "v příští celé půlhodině",
                "v příští celé hodině",
            )
            timerName = "Název časovače:"
    class UIR:
        description = 'Hardwarový plugin pro IR přijímače <a href="http://fly.cc.fer.hr/~mozgic/UIR/">Universal Infrared Receiver V1 (UIR)</a> a <a href="http://www.evation.com/irman/index.html">Irman</a>.\n\n<p><center><img src="irman_front.jpg" alt="Irman" /></a></center>'
    class Webserver:
        name = "Webový server"
        description = "Implementuje malý webový server, který může být použit pro generování\nudálostí prostřednictvím HTML-stránek."
        documentRoot = "Kořenový adresář HTML dokumentu:"
        eventPrefix = "Prefix události:"
        port = "Port:"
