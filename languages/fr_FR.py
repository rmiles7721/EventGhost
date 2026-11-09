class General:
    apply = "Appliquer"
    autostartItem = "Démarrage automatique"
    browse = "Parcourir..."
    cancel = "Annuler"
    choose = "Sélection"
    configTree = "Arbre de configuration"
    deleteLinkedItems = "Au moins un élément en dehors de votre sélection se réfère à un élément visible dans votre sélection. Si vous continuez, le référant ne fonctionnera plus correctement.\n\nEtes-vous sûr de vouloir supprimer la sélection?"
    deleteManyQuestion = "Cet élément possède %s sous-éléments.\nÊtes-vous certain de vouloir tous les supprimer?"
    deletePlugin = "Ce greffon est utilisé dans votre configuration.\nVous ne pouvez pas l'enlever tant que des actions l'utilisant sont présentes."
    deleteQuestion = "Etes vous sûr de vouloir supprimer cet élément?"
    help = "&Aide"
    no = "&Non"
    noOptionsAction = "Cette action n'a pas d'option à configurer."
    noOptionsPlugin = "Ce plugin n'a pas d'option à configurer."
    ok = "OK"
    pluginLabel = "Greffon: %s"
    settingsActionCaption = "Paramètres d'une Action"
    settingsEventCaption = "Paramètres d'un Evènement"
    settingsPluginCaption = "Paramètres d'un Greffon"
    supportLink = "ici"
    supportSentence = "Le support pour ce greffon se trouve "
    test = "&Test"
    unnamedEvent = "<Évènement sans nom>"
    unnamedFile = "<Sans nom>"
    unnamedFolder = "<Dossier sans nom>"
    unnamedMacro = "<Macro-commande sans nom>"
    yes = "&Oui"
class MainFrame:
    onlyLogAssigned = "&Journaliser uniquement les évènements assignés et actifs"
    onlyLogAssignedToolTip = "Ne pas cocher si vous voulez utiliser de nouveaux évènements. Si coché, le journal affichera uniquement les évènements assignés dans une macro active dans la configuration actuelle."
    class Logger:
        caption = "Journal"
        welcomeText = "---> Bienvenue dans EventGhost <---"
    class Menu:
        About = "À &propos d'EventGhost..."
        AddAction = "Ajouter une action..."
        AddEvent = "Ajouter un évènement..."
        AddFolder = "Ajouter un dossier..."
        AddMacro = "Ajouter une macro-commande..."
        AddPlugin = "Ajouter un greffon..."
        Apply = "&Appliquer les modifications"
        CheckUpdate = "Recherche de &mise-à-jour..."
        ClearLog = "Effacer le journal"
        Close = "&Fermer"
        CollapseAll = "&Replier l'arbre de configuration"
        ConfigurationMenu = "&Configuration"
        Configure = "Propriétés de l'élément..."
        Copy = "Co&pier"
        Cut = "Coup&er"
        Delete = "&Supprimer"
        Disabled = "Désactivé"
        EditMenu = "&Edition"
        Execute = "Exécuter"
        Exit = "&Quitter"
        ExpandAll = "&Déplier l'arbre de configuration"
        ExpandOnEvents = "Déplier automatiquement l'arbre lors d'un évènement"
        Export = "Exporter..."
        FileMenu = "&Fichier"
        Find = "&Chercher..."
        FindNext = "Chercher &Suivant"
        HelpContents = "&Contenu de l'aide"
        HelpMenu = "&Aide"
        HideShowToolbar = "Barre d'outils"
        Import = "Importer..."
        IndentLog = "Indenter le journal"
        LogActions = "Journal : afficher les actions"
        LogMacros = "Journal : afficher les macros"
        LogTime = "Journal : afficher l'heure"
        New = "&Nouveau"
        Open = "&Ouvrir..."
        Options = "&Options..."
        Paste = "C&oller"
        PythonShell = "Shell Python (prompt)"
        Redo = "&Refaire"
        Rename = "Renommer"
        Reset = "Réinitialiser"
        Save = "&Sauver"
        SaveAs = "S&auver Sous..."
        SelectAll = "&Tout sélectionner"
        Undo = "Ann&uler"
        ViewMenu = "Affichage"
        WebForum = "&Forum d'entre-aide"
        WebHomepage = "Pa&ge d'accueil d'EventGhost"
        WebWiki = "&Wiki"
    class Messages:
        cantAddAction = "Vous ne pouvez ajouter un élément d'action ici.\n\nVeuillez choisir un élément de type 'Macro' ou un emplacement à l'intérieur d'un élément de type 'Macro'. "
        cantAddEvent = "Vous ne pouvez ajouter un évènement ici.\n\nVeuillez choisir un élément de type 'Macro' ou un emplacement à l'intérieur d'un élément de type 'Macro'. "
        cantConfigure = "Vous ne pouvez configurer cet élément.\n\nSeuls les actions, évènements et greffons se configurent."
        cantDisable = "L'élément racine et le démarrage automatique ne peuvent être désactivés."
        cantExecute = "L'élément racine et le démarrage automatique ne peuvent être exécutés"
        cantRename = "Seuls les dossiers, macros et actions peuvent être renommés."
    class SaveChanges:
        dontSaveButton = "Ne pas sauvegarder"
        mesg = "Ce fichier à été modifié.\n\nVoulez-vous sauvegarder les changements effectués ?\n"
        saveButton = "&Sauvegarder"
    class TaskBarMenu:
        Exit = "Sortie"
        Hide = "Masquer EventGhost"
        Show = "Afficher EventGhost"
    class Tree:
        caption = "Configuration"
class Error:
    FileNotFound = 'Le fichier "%s" n\'a pu être trouvé.'
    InAction = 'Erreur lors de l\'Action suivante: "%s"'
    configureError = "Erreur lors de la configuration: %s"
    pluginLoadError = "Erreur lors du chargement du greffon %s"
    pluginNotActivated = 'Le greffon "%s" n\'est pas actif'
    pluginStartError = "Erreur lors du démarrage du greffon: %s"
class Exceptions:
    DeviceInitFailed = "Impossible d'initialiser le matériel"
    DeviceNotFound = "Le matériel n'a pas été trouvé!"
    DeviceNotReady = "Le matériel n'est pas prêt!"
    DriverNotFound = "Le pilote n'a pas été trouvé!"
    DriverNotOpen = "Impossible d'ouvrir le pilote!"
    InitFailed = "L'initialisation a échoué!"
    PluginLoadError = "Erreur lors du chargement du greffon!"
    PluginNotFound = "Le greffon n'a pas été trouvé!"
    ProgramNotFound = "L'application n'a pas été trouvée"
    ProgramNotRunning = "L'application n'est pas lancée"
    SerialOpenFailed = "Impossible d'ouvrir le port série!"
class CheckUpdate:
    ManErrorMesg = "Impossible de récuperer les informations depuis le site d'EventGhost.\n\nVeuillez réessayer plus tard."
    ManOkMesg = "Cette version d'EventGhost est la plus récente."
    downloadButton = "Visiter la page de téléchargement."
    newVersionMesg = "Une nouvelle version d'EventGhost vient de sortir.\n\n	Votre version:	%s\n	Dernière version:	%s\n\nVoulez-vous accéder à la page de téléchargement?"
    waitMesg = "Veuillez patienter le temps qu'EventGhost récupère les informations de mise-à-jour."
class AddActionDialog:
    descriptionLabel = "Description"
    title = "Sélectionner une action à ajouter..."
class AddPluginDialog:
    author = "Auteur:"
    descriptionBox = "Description:"
    externalPlugins = "Equipement externe"
    noInfo = "Pas d'informations disponible."
    noMultiload = "Ce greffon ne supporte pas le multichargement et il en existe déjà une instance dans votre configuration."
    noMultiloadTitle = "Pas de multichargement possible"
    otherPlugins = "Autres greffons"
    programPlugins = "Greffons de prise en charge de programme tiers"
    remotePlugins = "Greffons de prise en charge de télécommande"
    title = "Choisissez un greffon à ajouter..."
    version = "Version:"
class AddActionGroupDialog:
    caption = "Ajouter des Actions?"
    message = "EventGhost peut ajouter dans votre configuration actuelle un dossier avec toutes les actions disponibles pour ce greffon . Si vous désirez l'ajouter, sélectionnez l'emplacement où il devrait être créé et appuyez sur 'OK'.\n\nDans le cas contraire appuyez sur le bouton \"Annuler\"."
class EventItem:
    eventItem = "Evènement"
    eventName = "Nom de l'évènement:"
    notice = "Remarque : Vous pouvez également glisser/déposer les évènements depuis le journal vers une macro."
class OptionsDialog:
    CheckUpdate = "Vérifier l'existence d'une nouvelle version"
    HideOnClose = "Fermer la fenêtre ne fait pas quitter l'application"
    HideOnStartup = "Masquer au démarrage"
    LanguageGroup = "Langues"
    StartGroup = "Démarrage"
    StartWithWindows = "Lancer au démarrage de Windows"
    Tab1 = "Général"
    Title = "Options"
    UseAutoloadFile = "Chargement automatique du fichier "
    UseFixedFont = "Utiliser une police à taille fixe dans le journal."
    confirmDelete = "Demander une confirmation lors de la suppression d'éléments."
    confirmRestart = "Le changement de langage ne prend effet qu'après un redémarrage de l'application. Voulez-vous redémarrer maintenant?"
    limitMemory1 = "Quand minimisé, limiter la consommation mémoire à"
    limitMemory2 = "Mo"
class FindDialog:
    caseSensitive = "&Sensible à la casse"
    direction = "Direction"
    down = "Bas"
    findButton = "&Chercher le suivant"
    notFoundMesg = '"%s" n\'a pas été trouvé'
    searchLabel = "&Chercher:"
    searchParameters = "Chercher également dans les paramètres d'action"
    title = "Chercher"
    up = "&Haut"
    wholeWordsOnly = "Mot &entier uniquement"
class AboutDialog:
    Author = "Auteur: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "À propos d'EventGhost"
    Version = "Version: %s (build %s)"
    tabAbout = "A propos"
    tabChangelog = "Historique (changelog)"
    tabLicense = "Accords de license"
    tabSpecialThanks = "Remerciements particuliers"
    tabSystemInfo = "Informations sur le système"
class WinUsb:
    dialogCaption = "Greffon EventGhost: %s"
    downloadFailedMsg = "Le téléchargement a échoué!\n\nVeuillez réessayer plus tard."
    downloadMsg = "EventGhost doit télécharger des fichiers supplémentaires avant de pouvoir installer le pilote pour le greffon %s.\n\nVoulez-vous commencer le téléchargement maintenant?"
    installMsg = "Vous devez installer le pilote approprié pour le matériel %s.\n\nEst-ce que EventGhost doit commencer l'installation du pilote à votre place dès maintenant?"
    restartMsg = "EventGhost doit redémarrer avant de pouvoir utiliser le nouveau pilote. \n\nVoulez-vous redémarrer EventGhost maintenant?"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Vous trouverez ici les principales actions d'EventGhost."
        class AutoRepeat:
            name = "Répétition automatique de la macro-commande courante"
            description = "Transforme la macro-commande à laquelle cette action est ajoutée en une macro-commande qui se répète toute seule."
            seconds = "secondes"
            text1 = "Première répétition après"
            text2 = "avec une répétition toutes les"
            text3 = "Modifier les repetitions au bout de"
            text4 = "pour avoir une répétition toutes les"
        class Comment:
            name = "Commentaire"
            description = "Utilisez cette commande sans effet pour commenter votre configuration."
        class DisableItem:
            name = "Désactivation d'un élément"
            description = "Désactive d'un élément"
            cantSelect = "L'élément sélectionné ne peut changer son état d'activation.\n\nVeuillez sélectionnez un autre élément."
            label = "Désactivation: %s"
            text1 = "Veuillez sélectionner l'élément à désactiver:"
        class EnableExclusive:
            name = "Activation exclusive d'un dossier/d'une macro-commande"
            description = "\nActive un dossier ou macro-commande, en désactivant tous les autres\ndossiers/macro-commandes situés au même niveau dans l'arbre de\nconfiguration."
            cantSelect = "L'élément sélectionné ne peut changer son état d'activation.\n\nVeuillez sélectionnez un autre élément."
            label = "Activation exclusive: %s"
            text1 = "Veuillez sélectioner le dossier ou la macro-commande qui doit être activée de manière exclusive:"
        class EnableItem:
            name = "Activation d'un élément"
            description = "Active un élément"
            cantSelect = "L'élément sélectionné ne peut changer son état d'activation.\n\nVeuillez sélectionnez un autre élément."
            label = "Activation: %s"
            text1 = "Veuillez sélectionner l'élément à activer:"
        class FlushEvents:
            name = "Effacer les évènements en attente"
            description = "<rst>\n        \"Effacer les évènements en attente\" efface tous les évènements qui n'ont pas été traités et qui sont dans la file d'attente.\n\nC'est pratique dans le cas où une macro possède des traitements longs, et que des évènements empilés pendant cette attente ne devraient pas être exécutés.\n\n**Exemple:** Vous avez une macro \"Démarrage du projecteur\" qui met environ 90s à s'exécuter. L'utilisateur final ne verra rien jusqu'à ce que le projecteur s'allume, ce qui prend 60s. Il est très probable qu'il appuie sur le bouton de lancement de cette même macro à plusieurs reprises durant cette attente, à tort. Si vous placez un \"Effacer les évènements en attente\" à la fin de la macro, ces inconvénients seront évités."
        class JumpIfDoubleEvent:
            name = "Sauter si l'évènement est doublé"
            description = "Saute à une autre macro, si le même évènement qui a déclenché cette macro est à nouveau déclenché dans un délai donné."
            label = "Si l'évènement est déclenché deux fois, aller à: %s"
            text1 = "Si l'élément est déclenché deux fois en"
            text2 = "secondes,"
            text3 = "aller à:"
            text4 = "Sélectionnez la macro qui devrait être exécutée si l'évènement est déclenché deux fois..."
            text5 = "Veuillez sélectionner la macro qui devrait être exécutée si l'évènement est déclenché deux fois."
        class JumpIfLongPress:
            name = "Sauter si pression longue"
            description = "Saute à une autre macro si le bouton de la télécommande est maintenu appuyé plus longtemps que ce qui est prévu."
            label = "Si le bouton est appuyé %s secondes, aller à: %s"
            text1 = "Si le bouton est appuyé plus longtemps que"
            text2 = "secondes, "
            text3 = "aller à:"
            text4 = "Sélectionner la macro de pression longue..."
            text5 = "Veuillez sélectionner la macro de pression longue..."
        class NewJumpIf:
            name = "Saut"
            description = "Effectue un saut vers une autre macro-commande,\nsi la condition spécifiée est remplie."
            choices = [
                "la dernière action a réussi",
                "la dernière action a échoué",
                "Tout le temps",
            ]
            labels = [
                'En cas de succès, saute vers "%s"',
                'En cas d\'échec, saute vers "%s"',
                'Saute vers "%s"',
                'En cas de succès, saute vers "%s" et revient',
                'En cas d\'échec, saute vers "%s" et revient',
                'Saute vers "%s" et revient',
            ]
            mesg1 = "Sélectionnez une macro-commande..."
            mesg2 = "Veuillez sélectionner la macro-commande à exécuter si la condition est remplie:"
            text1 = "Si:"
            text2 = "Saut vers:"
            text3 = "et retour ici à la fin du saut"
        class PythonCommand:
            name = "Commande Python"
            description = 'Exécute l\'argument comme une commande python unique.<p> <i>Exemple :</i><br><br>print "Bonjour"<br><br><i>ou encore</i><br><br> iMaVariable = 3'
            parameterDescription = "Commande Python:"
        class PythonScript:
            name = "Script Python"
            description = "Véritable script Python."
        class ShowOSD:
            name = "Afficher un message à l'écran"
            description = "Affiche un message à l'écran."
            alignment = "Alignement:"
            alignmentChoices = [
                "Haut gauche",
                "Haut droit",
                "Bas gauche",
                "Bas droit",
                "Centre de l'écran",
                "Bas centre",
                "Haut centre",
                "Gauche centre",
                "Droit centre",
            ]
            display = "Afficher à l'écran:"
            editText = "Texte à afficher:"
            label = "Afficher un message à l'écran: %s"
            osdColour = "Couleur du texte:"
            osdFont = "Police:"
            outlineFont = "Surligner le message"
            skin = "Aspect visuel amélioré"
            wait1 = "Masquer le message après"
            wait2 = "secondes (0 = jamais)"
            xOffset = "Décalage horizontal X:"
            yOffset = "Décalage vertical Y:"
        class StopProcessing:
            name = "Stoppe l'exécution de cet évènement."
            description = "Stoppe l'exécution de cet évènement."
        class TriggerEvent:
            name = "Déclencher l'évènement"
            description = "Déclenche un évènement (éventuellement après un délai)."
            labelWithTime = 'Déclenche un évènement "%s" après %.2f secondes'
            labelWithoutTime = 'Déclenche un évènement "%s"'
            text1 = "Evènement à déclencher:"
            text2 = "Retarder le déclenchement de l'évènement:"
            text3 = "secondes. (0 = immédiat)"
        class Wait:
            name = "Temporisation"
            description = "Attend un nombre prédéfini de secondes"
            label = "Attente: %s secondes"
            seconds = "secondes"
            wait = "Attente"
    class System:
        name = "Système"
        description = "Contrôle différents aspect de votre système, tel que la carte son, la carte graphique, l'alimentation, etc."
        forced = "Forcé: %s"
        forcedCB = "Force la fermeture de tous les programmes"
        class ChangeDisplaySettings:
            name = "Modifier les paramètres d'affichage"
            display = "Ecran:"
            storeInRegistry = "Enregistrer dans la base de registre"
        class ChangeMasterVolumeBy:
            name = "Modifier le volume principal"
            text1 = "Modifier le volume de "
            text2 = "pourcent."
        class Execute:
            name = "Démarrer une application"
            Parameters = "Arguments de ligne de commande supplémentaires:"
            WaitCheckbox = "Attendre que l'application soit fermée avant de continuer"
            WorkingDir = "Dossier :"
            browseExecutableDialogTitle = "Choisir l'exécutable"
            browseWorkingDirDialogTitle = "Choisir le dossier"
            eventCheckbox = "Déclencher un évènement lorsque l'application est fermée"
            eventSuffix = "Application.Fermée"
            label = "Démarrer l'application: %s"
        class GetMute:
            name = "Muet :Obtenir le statut"
        class Hibernate:
            name = "Veille prolongée"
        class LockWorkstation:
            name = "Verrouiller le poste"
        class LogOff:
            name = "Fermer la session"
        class MonitorGroup:
            name = "Affichage"
        class MonitorPowerOff:
            name = "Eteindre le moniteur"
        class MonitorPowerOn:
            name = "Allumer le moniteur"
        class MonitorStandby:
            name = "Mettre le moniteur en veille"
        class MuteOff:
            name = "Muet (désactivé)"
        class MuteOn:
            name = "Muet (actif)"
        class OpenDriveTray:
            name = "Ouvrir/Fermer le lecteur"
        class PlaySound:
            name = "Jouer un son"
            eventSuffix = "Joué"
            text1 = "Chemin vers le fichier de son:"
            text2 = "Attendre que la lecture soit terminée"
            text3 = "Déclencher un évènement une fois terminé:"
        class PowerDown:
            name = "Eteindre l'ordinateur"
        class PowerGroup:
            name = "Gestion de l'alimentation"
        class Reboot:
            name = "Redémarrer l'ordinateur"
        class RegistryChange:
            name = "Modifier une valeur de la base de registre"
        class RegistryGroup:
            name = "Base de Registre"
        class RegistryQuery:
            name = "Consulter la base de registre"
        class ResetIdleTimer:
            name = "Réinitialiser le compteur d'inactivité"
        class SetClipboard:
            name = "Copier un texte dans le presse papier"
        class SetDisplayPreset:
            name = "Définir un préréglage d'affichage"
        class SetMasterVolume:
            name = "Définir le volume principal"
        class SetSystemIdleTimer:
            name = "Définir le délai avant la veille du système"
        class SetWallpaper:
            name = "Changer le papier peint"
        class ShowPicture:
            name = "Afficher une image"
        class SoundGroup:
            name = "Carte son"
        class Standby:
            name = "Veille"
        class StartScreenSaver:
            name = "Economiseur d'écran"
        class ToggleMute:
            name = "Mute (basculer)"
            description = "Si Mute est activé, alors le désactive. Sinon, active."
    class Window:
        name = "Fenêtre Windows"
        description = "Actions relative au contrôle de la fenêtre d'une application."
        class BringToFront:
            name = "Amener au premier plan"
        class Close:
            name = "Fermer"
        class FindWindow:
            name = "Trouver une fenêtre"
            description = "Recherche une fenêtre, qui est utilisée par la suite par les autres actions de la macro en cours.\n\n<p> Si une macro n'a pas d'action \"Rechercher une fenêtre\", toutes les actions vont utiliser l'application au premier plan. <p> Dans les zones de saisie vous pouvez utiliser les jokers {*} pour une chaîne de caractère et {?} pour un seul caractère."
            drag1 = "Glissez moi sur une fenêtre"
            drag2 = "Maintenant déplacez moi sur une fenêtre"
            hide_box = "Masquer EventGhost pendant le glisser/déposer"
            invisible_box = "Recherche également les éléments invisibles"
            label = "Trouver la fenêtre: %s"
            label2 = "Trouver la fenêtre au premier plan"
            matchNum1 = "Retourner seulement le"
            matchNum2 = "ième résultat"
            onlyFrontmost = "Retourner seulement la fenêtre la plus avancée"
            options = (
                "Programme",
                "Nom de la fenêtre:",
                "Classe de la fenêtre:",
                "Nom de l'enfant:",
                "Classe de l'enfant:",
            )
            refresh_btn = "&Rafraîchir"
            stopMacro = [
                "Arrêter la macro si la cible n'est pas trouvée",
                "Arrêter la macro si la cible est trouvée",
                "Ne jamais arrêter la macro",
            ]
            testButton = "Test"
            wait1 = "Attendre"
            wait2 = "secondes que la fenêtre apparaisse."
        class GrabText:
            name = "Récupérer le texte"
        class Maximize:
            name = "Maximiser"
        class Minimize:
            name = "Minimiser"
        class MoveTo:
            name = "Déplacement asbolu"
        class Resize:
            name = "Redimensionner"
        class Restore:
            name = "Restaurer"
        class SendKeys:
            name = "Simuler une touche de clavier"
            insertButton = "&Insérer"
            specialKeyTool = "Touches spéciales"
            textToType = "Texte à frapper:"
            useAlternativeMethod = "Utiliser une méthode alternative pour émuler l'appui des touches"
        class SendMessage:
            name = "Send Message"
            description = "\nUtilise la fonction SendMessage de la Windows-API pour envoyer à une fenêtre\nun message. Vous pouvez également utilisez PostMessage si vous le désirez.<p>\nPour les experts seulements."
            text1 = "Utilisez PostMessage en lieu et place de SendMessage"
        class SetAlwaysOnTop:
            name = 'Activer/Désactiver "Toujours au premier plan"'
            description = 'Définit la propriété "Toujours au premier plan"'
            radioBox = "Choisir l'action:"
    class Mouse:
        name = "Souris"
    class Webserver:
        name = "Webserver (Serveur Web)"
        description = "Met en place un petit serveur Web, qui peut être utilisé pour générer des évènements via des pages HTML."
    class X10:
        allButton = "&Tous"
        idBox = "Sélectionnez un ID"
        noneButton = "Aucu&n"
        remoteBox = "Sélectionnez un type de télécommande"
        usePrefix = "Utiliser le préfixe"
