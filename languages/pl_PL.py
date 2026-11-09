class General:
    apply = "Zastosuj"
    autostartItem = "Autostart"
    browse = "Przeglądaj..."
    cancel = "Anuluj"
    choose = "Wybierz"
    configTree = "Drzewko konfiguracyjne elementów"
    deleteManyQuestion = "Ten element posiada %s subelementy.\nCzy jesteś pewien, że chcesz usunąć wszystkie elementy?"
    deletePlugin = "Ten plugin jest używany do akcji skonfigurowanych przez Ciebie.\nNie możesz go usunąć dopóki nie usuniesz wszelkich akcji używanych przez ten plugin."
    deleteQuestion = "Czy na pewno chcesz usunąć ten element?"
    help = "&Pomoc"
    moreTag = "więcej..."
    noOptionsAction = "Ta akcja nie ma konfigurowalnych opcji."
    noOptionsPlugin = "Ten plugin nie ma konfigurowalnych opcji."
    ok = "OK"
    pluginLabel = "Plugin: %s"
    test = "&Test"
    unnamedEvent = "<Zdarzenie bez nazwy>"
    unnamedFile = "<BezNazwy>"
    unnamedFolder = "<Nowy folder>"
    unnamedMacro = "<Makro bez nazwy>"
class MainFrame:
    onlyLogAssigned = "&Loguj tylko przypisane i aktywne zdarzenia"
    class Logger:
        caption = "Log"
        descriptionHeader = "Opis"
        timeHeader = "Czas"
        welcomeText = "---> Witaj w EventGhost <---"
    class Menu:
        About = "&O programie EventGhost"
        AddAction = "Dodaj akcje"
        AddEvent = "Dodaj zdarzenie"
        AddFolder = "Dodaj folder"
        AddMacro = "Dodaj Makro"
        AddPlugin = "Dodaj Plugin"
        Apply = "&Zastosuj zmiany"
        CheckUpdate = "Sprawdź aktualizacje...."
        ClearLog = "Wyczyść logi"
        Close = "&Zamknij"
        CollapseAll = "&Zwiń wszystko"
        ConfigurationMenu = "&Konfiguracja"
        Configure = "Konfiguruj element"
        Copy = "&Kopiuj"
        Cut = "Wy&tnij"
        Delete = "&Usuń"
        Disabled = "Wyłącz element"
        EditMenu = "&Edytuj"
        Execute = "Uruchom element"
        Exit = "&Zakończ"
        ExpandAll = "&Rozwiń wszystko"
        ExpandOnEvents = "Automatycznie wyróżnij wydarzenie"
        ExpandTillMacro = "Automatycznie rozwiń makro"
        Export = "Exportuj..."
        FileMenu = "&Plik"
        Find = "&Szukaj"
        FindNext = "Znajdź następny"
        HelpMenu = "&Pomoc"
        HideShowToolbar = "Pasek"
        Import = "Importuj..."
        LogActions = "Loguj akcje"
        LogMacros = "Loguj makra"
        LogTime = "Loguj czasy"
        New = "&Nowy"
        Open = "&Otwórz"
        Options = "&Opcje..."
        Paste = "&Wklej"
        Redo = "&Ponów"
        Rename = "Zmień nazwę elementu"
        Reset = "Resetuj"
        Save = "&Zapisz"
        SaveAs = "Zapisz jako..."
        SelectAll = "Zaznacz &wszystko"
        Undo = "&Cofnij"
        ViewMenu = "Widok"
        WebForum = "Forum wsparcia"
        WebHomepage = "Strona programu"
        WebWiki = "Wiki"
    class SaveChanges:
        mesg = "Plik został zmieniony\n\nCzy chcesz zachować wszelkie zmiany?"
        title = "Zapisać zmiany?"
    class TaskBarMenu:
        Exit = "Zakończ"
        Hide = "Ukryj EventGhost"
        Show = "Pokaż EventGhost"
    class Tree:
        caption = "Konfiguracja"
class Error:
    FileNotFound = 'Plik "%s" nie został odnaleziony.'
    InAction = 'Błąd w Akcji: %s"'
    configureError = "Błąd w trakcie konfiguracji: %s"
    pluginLoadError = "Błąd w trakcie ładowania pliku pluginu %s."
    pluginNotActivated = 'Plugin "%s" nie jest aktywny'
    pluginStartError = "Błąd w trakcie startu pluginu: %s"
class Exceptions:
    DeviceInitFailed = "Nie można uruchomić urządzenia!"
    DeviceNotFound = "Nie znaleziono urządzenia!"
    DeviceNotReady = "Urządzenie nie jest gotowe!"
    DriverNotFound = "Sterownik nie został odnaleziony!"
    DriverNotOpen = "Nie można uruchomić sterownika!"
    PluginNotFound = "Nie odnaleziono plugina!"
    ProgramNotFound = "Nie odnaleziono programu!"
    ProgramNotRunning = "Program nie jest uruchomiony!"
class CheckUpdate:
    ManErrorMesg = "Nie udało się uzyskać informacji ze strony EventGhost'a.\n\nSpróbuj poźniej."
    ManErrorTitle = "Błąd w trakcie sprawdzania aktualizacji"
    ManOkMesg = "Ta wersja EventGhost'a jest najnowsza."
    ManOkTitle = "Nie ma nowszych wersji"
    downloadButton = "Odwiedź stronę pobierania"
    newVersionMesg = "Została wydana nowsza wersja EventGhost'a.\n\n               Twoja wersja:          %s\n               Najnowsza wersja:          %s\n\nCzy chcesz odwiedzić stronę pobierania?"
    title = "Nowa wersja EventGhost'a jest dostępna..."
    waitMesg = "Czekaj, aż EventGhost uzyska informacje o aktualizacji."
class AddActionDialog:
    descriptionLabel = "Opis"
    title = "Wybierz akcję, aby dodać..."
class AddPluginDialog:
    author = "Autor:"
    descriptionBox = "Opis"
    externalPlugins = "Urządzenia zewnętrzne"
    noInfo = "Nie ma dostępnych informacji."
    otherPlugins = "Inne"
    programPlugins = "Plugin programu"
    remotePlugins = "Plugin pilota"
    title = "Wybierz wtyczkę, aby dodać..."
    version = "Wersja:"
class AddActionGroupDialog:
    caption = "Dodać akcje?"
class OptionsDialog:
    CheckUpdate = "Sprawdzaj, czy jest nowsza wersja podczas uruchamiania"
    HideOnClose = "Chowaj do tray'a przy próbie zamknięcia"
    HideOnStartup = "Ukrywaj przy starcie"
    LanguageGroup = "Język"
    StartWithWindows = "Uruchamiaj wraz z Windowsa"
    Tab1 = "Ogólne"
    Title = "Opcje"
    Warning = "Zmiana języka nastąpi dopiero po ponownym uruchomieniu aplikacji."
    confirmDelete = "Potwierdzaj kasację drzewka elementów"
    limitMemory1 = "Zmniejsz zużycie zasobów podczas minimalizacji do"
    limitMemory2 = "MB"
class FindDialog:
    direction = "Kierunek"
    down = "&W dół"
    findButton = "&Znajdź następny"
    notFoundMesg = '"%s" nie zostało znalezione.'
    searchLabel = "&Znajdź:"
    title = "Znajdowanie"
    up = "&W górę"
    wholeWordsOnly = "Uwzględnij całe wyrazy "
class AboutDialog:
    Author = "Autor: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "O programie EventGhost"
    Version = "Wersja: %s (build %s)"
    tabAbout = "O programie"
    tabChangelog = "Changelog"
    tabLicense = "Umowa licencyjna"
    tabSpecialThanks = "Specjalne podziękowania"
    tabSystemInfo = "Informacje o systemie"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Tutaj znajdują się akcje, które głównie kontrolują rdzenne funkcje EventGhost'a."
        class Comment:
            name = "Komentarz"
        class DisableItem:
            name = "Wyłącza wybrany element"
            description = "Wyłącz element"
            label = "Wyłącz: %s"
            text1 = "Proszę wybrać element, który ma być wyłączony:"
        class EnableItem:
            name = "Włącz element"
            label = "Włącz: %s"
            text1 = "Proszę wybrać element, który powinien być włączony:"
        class JumpIf:
            mesg1 = "Wybierz makro..."
        class NewJumpIf:
            name = "Skocz"
            mesg1 = "Wybierz makro..."
        class ShowOSD:
            alignmentChoices = [
                "U góry po lewo",
                "U góry po prawo",
                "Na dole po lewo",
                "Na dole po prawo",
                "Na środku",
                "Po środku na dole",
                "Po środku na górze",
                "Po środku na lewo",
                "Po środku na prawo",
            ]
    class System:
        name = "System"
        description = "Kontroluje różne aspekty systemu, jak np. karta dźwiękowa, karta graficzna, zarządzania energią, itp."
        forced = "Wymuś: %s"
        forcedCB = "Wymuś zamknięcie wszystkich programów"
        class ChangeDisplaySettings:
            name = "Zmień ustawienia wyświetlania"
            description = "Zmień ustawienia wyświetlania"
            colourDepth = "Głębia kolorów:"
            display = "Monitor:"
            frequency = "Odświeżanie"
            includeAll = "Pokaż tryby, które ten monitor może nie wyświetlić."
            label = "Ustaw monitor%d w tryb %dx%d@%d Hz"
            resolution = "Rozdzielczość:"
            storeInRegistry = "Zachowaj ustawienie w rejestrze."
        class ChangeMasterVolumeBy:
            name = "Zmiana głośności"
            description = "Zmienia głośność w odniesieniu do bieżącej wartości"
            text1 = "Zmień głośności o"
            text2 = "procent."
        class Execute:
            name = "Uruchom aplikacje"
            description = "Uruchamia plik wykonywalny (*.exe)."
            FilePath = "Ścieżka do pliku:"
            Parameters = "Opcje linii poleceń:"
            ProcessOptions = (
                "Czasu rzeczywistego",
                "Powyżej normalnego",
                "Normalny",
                "Poniżej normalnego",
                "Niski",
            )
            ProcessOptionsDesc = "Priorytet procesu:"
            WindowOptions = (
                "Normalne",
                "Zminimalizowane",
                "Zmaksymalizowane",
                "Ukryte",
            )
            WindowOptionsDesc = "Opcje okna:"
            label = "Uruchom program: %s"
        class Hibernate:
            name = "Hibernacja"
            description = "Hibernacja jest to stan, w którym komputer jest wyłączony, ale zawartość jego pamięci ulotnej zachowana jest na nośniku pamięci stałej (np. dysku twardym)."
        class LockWorkstation:
            name = "Zablokuj komputer"
            description = "Ta funkcja blokuje ekran stacji roboczej. Zabezpiecza to przed nieautoryzowanym dostępem do systemu. Jest to ta sama funkcja, którą uruchamia się poprzez wciśniecie Ctrl+Alt+Del i wybraniu opcji Zablokuj ten komputer."
        class LogOff:
            name = "Wyloguj bieżącego użytkownika"
            description = "Zamyka wszystkie aktywne procesy w bieżącej sesji, a następnie wylogowuje użytkownika."
        class MonitorGroup:
            name = "Ekran"
            description = "Te opcje służą do zarządzania ekranem komputera."
        class MonitorPowerOff:
            name = "Ustaw monitor w tryb uśpienia"
            description = "Ustawia monitor w tryb uśpienia. Jest to najlepszy tryb oszczędności energii, jaki posiada monitor."
        class MonitorPowerOn:
            name = "Wybudź monitor z trybu uśpienia"
            description = "Wybudza monitor, jeśli był w trybie uśpienia lub niskiego poboru energii. Zatrzymuje również wyświetlanie wygaszacza."
        class MonitorStandby:
            name = "Ustaw monitor w tryb Stand-by"
            description = "Ustawia stan wyświetlacza do trybu niskiego poboru mocy."
        class MuteOff:
            name = "Wyłącz wyciszenie"
            description = "Wyłącz wyciszenie"
        class MuteOn:
            name = "Włącz wyciszenie"
            description = "Włącz wyciszenie"
        class OpenDriveTray:
            name = "Wsuń/wysuń tackę napędu"
            description = "Kontroluje tackę napędu CD/DVD-ROM."
            driveLabel = "Napęd:"
            options = [
                "Przełączać pomiędzy wysunięciem a wsunięciem tacki",
                "Tylko wysuń tackę napędu",
                "Tylko wsuń tackę napędu",
            ]
            optionsLabel = "Wybierz akcję"
        class PlaySound:
            name = "Uruchom dźwięk"
            description = "Uruchom dźwięk"
            fileMask = "Pliki wav (*.WAV)|*.wav|Wszystkie pliki (*.*)|*.*"
            text1 = "Ścieżka do pliku:"
        class PowerDown:
            name = "Wyłącz komputer"
            description = "Zamyka system i wyłącza komuter. System musi obsługiwać tę funkcję."
        class PowerGroup:
            name = "Zarządzanie zasilaniem"
            description = "Działania te wstrzymują, hibernują, uruchamiają ponownie lub wyłączają komputer. Mogą również blokować stację roboczą oraz wylogowywać bieżącego użytkownika."
        class Reboot:
            name = "Uruchom ponownie komputer"
            description = "Uruchamia ponownie komputer"
        class RegistryChange:
            name = "Zmień wartość rejestru"
            description = "Zmień wartość w rejestrze Windowsa"
            actions = (
                "utwórz lub zmień",
                "zmieni, jeśli tylko istnieje",
                "skasuj",
            )
            labels = (
                'Zmiana "%s" na %s',
                'Zmiana "%s" na %s jeśli tylko istnieje',
                'Usuwanie "%s"',
            )
        class RegistryGroup:
            name = "Rejestr"
            description = "Zapytania lub zmiany wartości w Rejestrze systemu Windows."
            actionText = "Akcja:"
            chooseText = "Wybierz klucz rejestru"
            keyOpenError = "Błąd podczas otwierania klucza rejestru"
            keyText = "Klucz:"
            keyText2 = "Klucz"
            newValue = "Nowa wartość:"
            oldType = "Aktualny typ:"
            oldValue = "Aktualna wartość:"
            valueChangeError = "Błąd podczas modyfikowania wartości"
            valueName = "Nazwa wartości:"
            valueText = "Wartość:"
        class RegistryQuery:
            name = "Zapytanie rejestru"
            description = "Wysyła zapytanie do rejestru systemu Windows, a następnie zwraca lub porównuje wartość"
            actions = (
                "sprawdź, czy istnieje",
                "zwróć jako rezultat",
                "porównaj do",
            )
            labels = (
                'Sprawdzanie, czy "%s" istnieje',
                'Zwracanie "%s" jako rezultat',
                'Porównywanie "%s" z %s',
            )
        class SetClipboard:
            name = "Kopiuj ciąg do schowka"
            description = "Kopiuje ciąg parametru do systemowego schowka."
            error = "Nie można otworzyć schowka"
        class SetMasterVolume:
            name = "Ustaw głośność"
            description = "Ustawia głośność na wybraną wartość."
            text1 = "Ustaw głośność na"
            text2 = "procent."
        class SetWallpaper:
            name = "Zmiana tapety"
            description = "Zmiana tapety"
            choices = (
                "Wyśrodkowane",
                "Sąsiadująco",
                "Rozciągnięte",
            )
            fileMask = "Wszystkie typy obrazków|*.jpg;*.bmp;*.gif;*.png|All Files (*.*)|*.*"
            text1 = "Ścieżka do obrazka:"
            text2 = "Wyrównanie:"
        class ShowPicture:
            name = "Pokaż obrazek"
            description = "Pokazuje wybrany obrazek na ekranie."
            allFiles = "Wszystkie pliki"
            allImageFiles = "Wszystkie pliki obrazków"
            display = "Monitor"
            path = "Ścieżka pliku (pozostaw puste, aby wyczyścić)"
        class SoundGroup:
            name = "Karta dźwiękowa"
            description = "Działania te kontrolują kartę dźwiękową komputera."
        class Standby:
            name = "Wstrzymaj"
            description = "Ta funkcja ustawia system w stan wstrzymania."
        class StartScreenSaver:
            name = "Uruchom wygaszacz ekranu"
            description = "Uruchamia aktualnie ustawiony wygaszacz ekranu."
        class ToggleMute:
            name = "Wycisz dźwięk"
            description = "Wycisz dźwięk"
        class WakeOnLan:
            name = "Wake on LAN"
            description = "Dzięki funkcji Wake On LAN możliwe jest zdalne uruchomienie komputera za pośrednictwem sieci. "
            parameterDescription = "Adres MAC karty sieciowej, aby obudzić:"
    class Window:
        name = "Okno"
        description = "Akcje powiązane z kontrolowaniem okienek na pulpicie, np. znajdowanie wybranego okienka, przesuwanie, powiększanie i naciskanie klawiszy na nich."
        class BringToFront:
            name = "Doprowadzić na wierzch"
            description = "Doprowadza wybrane okno na wierzch."
        class Close:
            name = "Zamknij"
            description = "Zamyka okno aplikacji"
        class FindWindow:
            name = "Znajdź okno"
        class Maximize:
            name = "Maksymalizuj"
            description = "Maksymalizuje okno."
        class Minimize:
            name = "Minimalizuj"
            description = "Minimalizuje okno."
        class MoveTo:
            name = "Przenieś okno"
            description = "Przenieś okno"
            label = "Przenieś okno na %s"
            text1 = "Ustaw pozycję poziomą X na"
            text2 = "piksel"
            text3 = "Ustaw pozycję pionową Y na"
            text4 = "piksel"
        class Resize:
            name = "Zmień wielkość"
            description = "Zmienia wielkość okna do podanych parametrów."
            label = "Zmiena wielkości okna do %s, %s"
            text1 = "Ustaw szerokość na"
            text2 = "pikseli"
            text3 = "Ustaw wysokość na"
            text4 = "pikseli"
        class Restore:
            name = "Przywróć"
            description = "Przywróć"
        class SendKeys:
            name = "Emuluj naciśnięcia klawiszy"
            description = 'Ta akcja emuluje naciśnięcia klawiszy, aby kontrolować programy. Wystarczy wpisać odpowiedni tekst do pola edycji.\n\n<p>\nAby emulować klawisze specjalne, musisz zamieścić słowa kluczowe w nawiasach klamrowych.\nPrzykład: jeśli chcesz emulować klawisz strzałka w górę, wpisz <b>{Up}</b>.\nMożna połączyć kilka słów kluczowych znakiem plus, aby uzyskać kombinacje takie jak:\n<b>{Ctrl + Shift + F1}</ b> lub <b>{Ctrl + V}</ b>. Wielkość słów kluczowych nie ma znaczenia, \nwięc możesz napisać {SHIFT + ctrl + F1} jeśli chcesz.\n<p>\nNiektóre klawisze znajdują się po lewej i po prawej stronie klawiatury, aby je rozróżnić\ndodaj prefiks "L" lub "R". Przykład dla klawisza z logiem Windowsa, możesz wpisać:\n<b>{Win}</b> lub <b>{LWin}</b> lub <b>{RWin}</b>.\n<p>\nA tutaj znajduje się lista pozostałych słów kluczowych, które EventGhost rozumie:<br>\n<b>{Ctrl}</b> lub <b>{Control}<br>\n{Shift}<br>\n{Alt}<br>\n{Return}</b> lub <b>{Enter}<br>\n{Back}</b> lub <b>{Backspace}<br>\n{Tab}</b> lub <b>{Tabulatlub}<br>\n{Esc}</b> lub <b>{Escape}<br>\n{Spc}</b> lub <b>{Space}<br>\n{Up}<br>\n{Down}<br>\n{Left}<br>\n{Right}<br>\n{PgUp}</b> lub <b>{PageUp}<br>\n{PgDown}</b> lub <b>{PageDown}<br>\n{Home}<br>\n{End}<br>\n{Ins}</b> lub <b>{Insert}<br>\n{Del}</b> lub <b>{Delete}<br>\n{Pause}<br>{Capslock}<br>\n{Numlock}<br>\n{Scrolllock}<br>\n{F1}, {F2}, ... , {F24}<br>\n{Apps}</b> (To jest klucz menu kontekstowego)<b><br>\n<br>\n</b>Te słowa emulują klawisze na klawiaturze numerycznej:<b><br>\n{Divide}<br>\n{Multiply}<br>\n{Subtract}<br>\n{Add}<br>\n{Decimal}<br>\n{Numpad0}, {Numpad1}, ... , {Numpad9}</b>\n'
            insertButton = "&Wstaw"
            specialKeyTool = "Narzędzie klawiszy specjalnych"
            textToType = "Tekst do wpisania:"
            useAlternativeMethod = "Użyj alternatywnej metody do emulowania naciśnięć klawiszy"
            class Keys:
                backspace = "Backspace"
                context = "Klawisz menu kontekstowego"
                delete = "Delete"
                down = "Strzałka w dół"
                end = "End"
                enter = "Enter"
                escape = "Esc"
                home = "Home"
                insert = "Insert"
                left = "Strzałka w lewo"
                num0 = "KN 0"
                num1 = "KN 1"
                num2 = "KN 2"
                num3 = "KN 3"
                num4 = "KN 4"
                num5 = "KN 5"
                num6 = "KN 6"
                num7 = "KN 7"
                num8 = "KN 8"
                num9 = "KN 9"
                numAdd = "KN Plus (+)"
                numDecimal = "KN dziesiętny (,)"
                numDivide = "KN Podziel (/)"
                numMultiply = "KN Pomnóż (*)"
                numSubtract = "KN Odejmij (-)"
                pageDown = "Page Down"
                pageUp = "Page Up"
                returnKey = "Return"
                right = "Strzałka w prawo"
                space = "Spacja"
                tabulator = "Tab"
                up = "Strzałka w górę"
                win = "Logo Windows"
        class SendMessage:
            name = "Wyślij wiadomość"
        class SetAlwaysOnTop:
            name = "Ustaw zawsze na wierzchu"
            description = "Ustaw zawsze na wierzchu"
            radioBox = "Wybierz akcje:"
    class Mouse:
        name = "Mysz"
        description = "Daje Ci możliwość kontroli wkaźnika myszy i emulowania zdarzeń myszy."
        class GoDirection:
            name = "Ruch myszy w kierunku"
            description = "Ruch myszy w kierunku"
            label = "Ruch myszy w kierunku %.2f°"
            text1 = "Zacznij poruszaj wskaźnikiem myszy w kierunku"
            text2 = "stopni. (0-360)"
        class LeftButton:
            name = "Lewy klawisz myszy"
            description = "Lewy klawisz myszy"
        class LeftDoubleClick:
            name = "Podwójne kliknięcie lewego klawisza myszy"
            description = "Podwójne kliknięcie lewego klawisza myszy"
        class MiddleButton:
            name = "Środkowy klawisz myszy"
            description = "Środkowy klawisz myszy"
        class MouseWheel:
            name = "Obrót rolką myszy"
            description = "Obrót rolką myszy"
            label = "Obrót rolką myszy %d kliknięć"
            text1 = "Obrót rolką myszy o"
            text2 = "kliknięć. (Minusowe wartości skutkują obrotem w dół)"
        class MoveAbsolute:
            name = "Przenieś wskaźnik"
            description = "Przenieś wskaźnik do punktu"
            label = "Ustaw wskaźnik myszy na pozycji x:%s, y:%s"
            text1 = "Ustaw pozycję poziomą X na"
            text2 = "piksel"
            text3 = "Ustaw pozycję pionową Y na"
            text4 = "piksel"
        class MoveRelative:
            name = "Przesuń wskaźnik"
            description = "Przesuń wskaźnik"
            label = "Przesuń wskaźnik myszy o x:%s, y:%s"
            text1 = "Zmień pozycję pionową X o"
            text2 = "pikseli"
            text3 = "Zmień pozycję poziomą X o"
            text4 = "pikseli"
        class RightButton:
            name = "Prawy klawisz myszy"
            description = "Prawy klawisz myszy"
        class RightDoubleClick:
            name = "Podwójne kliknięcie prawego klawisza myszy"
            description = "Podwójne kliknięcie prawego klawisza myszy"
