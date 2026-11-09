class General:
    apply = "適用"
    autostartItem = "自動実行"
    browse = "閲覧..."
    cancel = "キャンセル"
    choose = "選択"
    configTree = "ツリー設定"
    deleteLinkedItems = "選択したアイテムを参照している他のアイテムが少なくとも１つ以上あります。もしそれを削除すると、参照しているアイテムが正常に動作しない場合があります。\n\n本当に選択したアイテムを削除しますか？"
    deleteManyQuestion = "このエレメントには%s個のサブエレメントがあります。\n本当にすべてのエレメントを削除しますか？"
    deletePlugin = "このプラグインは、設定でアクションとして使われています。\nこのプラグインが使われているすべてのアクションを削除しないと、このプラグインを削除できません。"
    deleteQuestion = "本当にこのアイテムを削除しますか？"
    help = "ヘルプ"
    moreTag = "詳しくは..."
    noOptionsAction = "このアクションはオプション設定がありません"
    noOptionsPlugin = "このプラグインはオプション設定がありません"
    ok = "OK"
    pluginLabel = "プラグイン: %s"
    test = "テスト"
    unnamedEvent = "<名称未設定のイベント>"
    unnamedFile = "<名称未設定のファイル>"
    unnamedFolder = "<名称未設定のフォルダ>"
    unnamedMacro = "<名称未設定のマクロ>"
class MainFrame:
    onlyLogAssigned = "割り当てられたイベントで起動されたものだけログ表示する"
    class Logger:
        caption = "ログ"
        descriptionHeader = "説明"
        timeHeader = "時間"
        welcomeText = "--> ようこそEventGhostへ <--"
    class Menu:
        About = "EventGhostについて..."
        AddAction = "アクションを追加"
        AddEvent = "イベントを追加"
        AddFolder = "フォルダを追加"
        AddMacro = "マクロを追加"
        AddPlugin = "プラグインを追加"
        Apply = "適用"
        CheckUpdate = "ソフトウェアの更新を確認..."
        ClearLog = "ログをクリア"
        Close = "閉じる"
        CollapseAll = "すべて折りたたむ"
        ConfigurationMenu = "設定"
        Configure = "アイテムを設定"
        Copy = "コピー"
        Cut = "切り取り"
        Delete = "削除"
        Disabled = "アイテムを無効"
        EditMenu = "編集"
        Execute = "アイテムを実行"
        Exit = "終了"
        ExpandAll = "すべて展開する"
        ExpandOnEvents = "イベントが発生したら、自動的に展開しハイライト表示する"
        ExpandTillMacro = "マクロだけ自動的にハイライト表示する"
        Export = "エクスポート..."
        FileMenu = "ファイル"
        Find = "検索"
        FindNext = "次を検索"
        HelpMenu = "ヘルプ"
        HideShowToolbar = "ツールバー"
        Import = "インポート..."
        LogActions = "アクションをログ表示"
        LogMacros = "マクロをログ表示"
        LogTime = "時間をログ表示"
        New = "新規作成"
        Open = "開く..."
        Options = "オプション..."
        Paste = "貼り付け"
        Redo = "やり直し"
        Rename = "アイテムを名称変更"
        Reset = "リセット"
        Save = "保存する"
        SaveAs = "名前を付けて保存..."
        SelectAll = "すべて選択"
        Undo = "元に戻す"
        ViewMenu = "表示"
        WebForum = "サポート掲示板"
        WebHomepage = "ホームページ"
        WebWiki = "Wiki"
    class SaveChanges:
        mesg = "ファイルの内容が変更されています。\n\n変更を保存しますか？"
        title = "変更を保存しますか？"
    class TaskBarMenu:
        Exit = "終了"
        Hide = "最小化"
        Show = "EventGhostを開く"
    class Tree:
        caption = "設定"
class Error:
    FileNotFound = 'ファイル"%s"が見つかりません。'
    InAction = 'アクション・エラー: "%s"'
    configureError = "設定エラー: %s"
    pluginLoadError = "プラグイン・ファイル%sのローディング・エラー"
    pluginNotActivated = 'プラグイン"%s"が有効ではありません。'
    pluginStartError = "プラグイン開始エラー: %s"
class Exceptions:
    DeviceInitFailed = "デバイスを初期化できません！"
    DeviceNotFound = "デバイスが見つかりません！"
    DeviceNotReady = "デバイスが準備できていません！"
    DriverNotFound = "デバイスが見つかりません！"
    DriverNotOpen = "ドライバを開けません！"
    InitFailed = "初期化失敗！"
    PluginNotFound = "プラグインが見つかりません！"
    ProgramNotFound = "アプリケーションが見つかりません！"
    ProgramNotRunning = "アプリケーションが実行されていません！"
    SerialOpenFailed = "シリアル・ポートを開けません！"
class CheckUpdate:
    ManErrorMesg = "EventGhostのホームページから情報を取得できませんでした。\n\n後でまた実行してください。"
    ManErrorTitle = "更新確認中にエラーが発生しました"
    ManOkMesg = "このEventGhostは最新バージョンです。"
    ManOkTitle = "最新バージョンが利用できません"
    downloadButton = "ダウンロード・ページを訪問する"
    newVersionMesg = "新しいバージョンのEventGhostがリリースされました。\n\n　　　　現在のバージョン:    %s\n　　　　最新のバージョン:    %s\n\nいまダウンロード・ページを訪問しますか？"
    title = "新しいバージョンのEventGhostを利用できます..."
    waitMesg = "EventGhostが更新情報を検索している間お待ちください。"
class AddActionDialog:
    descriptionLabel = "説明"
    title = "追加するアクションを選択..."
class AddPluginDialog:
    author = "作者:"
    descriptionBox = "説明"
    externalPlugins = "外部デバイス"
    noInfo = "情報がありません。"
    noMultiload = "このプラグインはマルチ・ローディングをサポートしていません。既に設定でこのプラグインのインスタンスがあります。"
    noMultiloadTitle = "マルチ・ローディングができません。"
    otherPlugins = "その他"
    programPlugins = "プログラム制御"
    remotePlugins = "リモコン"
    title = "追加するプラグインを追加..."
    version = "バージョン:"
class AddActionGroupDialog:
    caption = "アクションを追加？"
    message = "EventGhostはツリー設定で、このプラグインのすべてのアクションを一つのフォルダに追加できます。\nもしそうしたいなら、追加したい場所を選択して、OKボタンを押してください。\n\nそうでなければキャンセル・ボタンを押してください。"
class OptionsDialog:
    CheckUpdate = "起動時に新しいバージョンをチェックする"
    HideOnClose = "閉じた時、システム・トレイに転送する"
    HideOnStartup = "起動時、最小化する"
    LanguageGroup = "言語"
    StartGroup = "開始"
    StartWithWindows = "Windows起動時に実行する"
    Tab1 = "一般"
    Title = "オプション"
    UseAutoloadFile = "自動的に設定ファイルをロードする"
    Warning = "言語の変更はアプリケーションを再起動した後に反映されます。"
    confirmDelete = "ツリーアイテムの削除を確認する"
    limitMemory1 = "最小化時、メモリ消費を制限する容量"
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "大文字と小文字を区別する"
    direction = "方向"
    down = "下へ"
    findButton = "次を検索"
    notFoundMesg = '"%s"が見つかりません。'
    searchLabel = "検索する文字列:"
    searchParameters = "アクション変数を検索に含める"
    title = "検索"
    up = "上へ"
    wholeWordsOnly = "完全一致のみ"
class AboutDialog:
    Author = "作者: %s"
    CreationDate = "%Y/%b/%d(%a) %H:%M:%S"
    Title = "EventGhostについて"
    Version = "バージョン: %s (ビルド %s)"
    tabAbout = "EventGhostについて"
    tabChangelog = "変更履歴"
    tabLicense = "使用許諾契約"
    tabSpecialThanks = "謝辞"
    tabSystemInfo = "システム情報"
class Plugin:
    class EventGhost:
        name = "EventGhost(JA)"
        description = "EventGhostのコアとなる機能を制御するアクションです。"
        class AutoRepeat:
            name = "マクロを自動繰り返し"
            description = "マクロを自動繰り返しする。"
            seconds = "秒"
            text1 = "最初の繰り返しを始めるまでの時間"
            text2 = "１回の繰り返し間隔"
            text3 = "次の繰り返しを始めるまでの時間"
            text4 = "１回の繰り返し間隔"
        class Comment:
            name = "コメント"
            description = "設定にコメントを付ける為のアクションで何もしない。"
        class DisableItem:
            name = "アイテムを無効"
            description = "アイテムを無効にする。"
            label = "無効: %s"
            text1 = "無効にしたいアイテムを選択してください:"
        class EnableExclusive:
            name = "フォルダ／マクロを単独有効"
            description = "設定で指定したフォルダ／マクロを有効にする。しかし同じ階層にある他のフォルダ／マクロは無効になります。"
            label = "単独有効: %s"
            text1 = "有効にしたいフォルダ／マクロを選択してください。"
        class EnableItem:
            name = "アイテムを有効"
            description = "アイテムを有効にする。"
            label = "有効: %s"
            text1 = "有効にしたいアイテムを選択してください:"
        class FlushEvents:
            name = "保留イベントを破棄"
            description = 'キューイングされているイベントで、保留中のものを破棄します。\n\n<p><b>例:</b>\nリモコン・ボタンで制御する処理時間が長いマクロがある。そのイベント処理中、何度も続けてボタンを押してキューイングされた分について、マクロの最後に"保留イベントを破棄"を置くことで、すべての待ち処理を破棄することができる。'
        class JumpIf:
            name = "条件ジャンプ"
            description = "もしPython評価が真なら、他のマクロにジャンプする。"
            label1 = "もし%sなら、%sにジャンプする"
            label2 = "もし%sなら、関数%sにジャンプする"
            mesg1 = "マクロを選択する..."
            mesg2 = "条件が真のとき、実行するマクロを選択してください。"
            text1 = "条件:"
            text2 = "ジャンプ先:"
            text3 = "実行した後に戻る"
        class JumpIfLongPress:
            name = "ボタン長押しジャンプ"
            description = "リモコン・ボタンを押している時間が設定時間より長ければ、他のマクロにジャンプする。"
            label = "ボタンを%s秒押し続けたら、%sにジャンプする"
            text1 = "ボタンを押している時間が"
            text2 = "秒より長い場合の"
            text3 = "ジャンプ先:"
            text4 = "マクロを選択..."
            text5 = "トリガとなるマクロを選択してください。"
        class NewJumpIf:
            name = "ジャンプ"
            description = "指定条件を満たせば、他のマクロにジャンプする。"
            choices = [
                "最後のアクションが成功",
                "最後のアクションが不成功",
                "常時",
            ]
            labels = [
                'もし成功なら、"%s"にジャンプする',
                'もし不成功なら、"%s"にジャンプする',
                '"%s"にジャンプする',
                'もし成功なら、"%s"にジャンプして戻る',
                'もし不成功なら、"%s"にジャンプして戻る',
                '"%s"にジャンプして戻る',
            ]
            mesg1 = "マクロを選択する..."
            mesg2 = "条件を満たしたとき、実行するマクロを選択してください。"
            text1 = "条件:"
            text2 = "ジャンプ先:"
            text3 = "実行した後に戻る"
        class PythonCommand:
            name = "Pythonコマンド"
            description = "Pythonの１行コードを実行する。"
            parameterDescription = "Pythonコード:"
        class PythonScript:
            name = "Pythonスクリプト"
            description = "Pythonスクリプトを実行する。"
        class ShowOSD:
            name = "オン・スクリーン・ディスプレイを表示"
            description = "オン・スクリーン・ディスプレイを表示する。"
            alignment = "配置:"
            alignmentChoices = [
                "左上",
                "右上",
                "左下",
                "右下",
                "画面中央",
                "下中央",
                "上中央",
                "左中央",
                "右中央",
            ]
            display = "ディスプレイ:"
            editText = "表示する文字:"
            label = "オン・スクリーン・ディスプレイを表示: %s"
            osdColour = "文字色:"
            osdFont = "文字フォント:"
            outlineFont = "アウトライン・フォントを使う"
            skin = "スキンを使う"
            wait1 = " "
            wait2 = "秒後(0 = 隠さない)にオン・スクリーン・ディスプレイを自動的に隠す"
            xOffset = "X軸オフセット:"
            yOffset = "Y軸オフセット:"
        class StopIf:
            name = "条件停止"
            description = "指定したPython評価が真なら、実行中のマクロを停止する。"
            label = "もし%sなら、停止する"
            parameterDescription = "Python条件:"
        class StopProcessing:
            name = "イベント処理を停止"
            description = "イベント処理を停止する。"
        class TriggerEvent:
            name = "トリガ・イベント"
            description = "イベントを発生させる原因(オプションで時間指定できる)"
            labelWithTime = '%.2f秒後のトリガ・イベント"%s"'
            labelWithoutTime = 'トリガ・イベント"%s"'
            text1 = "トリガになるイベント文字列:"
            text2 = "トリガになるイベントの遅延時間:"
            text3 = "秒(0=すぐトリガになる)"
        class Wait:
            name = "待ち時間"
            description = "一定時間待つ"
            label = "待ち時間: %s秒"
            seconds = "秒"
            wait = "待ち時間"
    class System:
        name = "System(JA)"
        description = "サウンド・カード、グラフィック・カード、電源管理等のシステム・デバイスを制御する。"
        forced = "強制終了: %s"
        forcedCB = "すべてのプログラムを強制終了する"
        class ChangeDisplaySettings:
            name = "ディスプレイ設定を変更"
            description = "ディスプレイ設定を変更"
            colourDepth = "色の深さ:"
            display = "ディスプレイ:"
            frequency = "周波数:"
            includeAll = "モニタがサポートしていないモードを含む。"
            label = "ディスプレイ%dをモード%dx%d@%d Hzに設定する"
            resolution = "解像度:"
            storeInRegistry = "レジストリにモードを保存する。"
        class ChangeMasterVolumeBy:
            name = "マスタ音量を変更"
            description = "現在の音量に対して、相対的にマスタ音量を変更する。"
            text1 = "マスタ音量を"
            text2 = "パーセント変更する。"
        class Execute:
            name = "アプリケーション開始"
            description = "実行ファイルを開始する。"
            FilePath = "実行ファイル・パス:"
            Parameters = "コマンド・ライン・オプション:"
            ProcessOptions = (
                "リアルタイム",
                "普通より上",
                "普通",
                "普通より下",
                "アイドル",
            )
            ProcessOptionsDesc = "プロセスの優先度:"
            WaitCheckbox = "アプリケーションが終了するまで待つ。"
            WindowOptions = (
                "普通",
                "最小化",
                "最大化",
                "隠す",
            )
            WindowOptionsDesc = "Windowsオプション:"
            WorkingDir = "作業ディレクトリ:"
            browseExecutableDialogTitle = "実行ファイルを選択する"
            browseWorkingDirDialogTitle = "作業ディレクトリを選択する"
            label = "プログラムを実行: %s"
        class Hibernate:
            name = "パソコンを休止"
            description = "ハードディスク上に現在の状態を記録し、電源供給を休止します。"
        class LockWorkstation:
            name = "パソコンをロック"
            description = "パソコンのディスプレイをロックします。パソコンをロックすることで不正利用を防ぐことができます。"
        class LogOff:
            name = "ユーザをログオフ"
            description = "現在のログオン・セッションで実行しているすべてのプロセスを終了し、ログオフします。"
        class MonitorGroup:
            name = "ディスプレイ"
            description = "ディスプレイの電源状態を制御します。"
        class MonitorPowerOff:
            name = "モニタを電源オフ"
            description = "モニタを電源オフの状態にします。消費電力を一番節約できるモードです。"
        class MonitorPowerOn:
            name = "モニタを電源オン"
            description = "省電力モードまたは電源オフの時、モニタの電源を投入します。またスクリーン・セーバを停止します。"
        class MonitorStandby:
            name = "モニタをスタンバイ・モード"
            description = "モニタを省電力モードの状態にします。"
        class MuteOff:
            name = "ミュート・オフ"
            description = "ミュートをオフする"
        class MuteOn:
            name = "ミュート・オン"
            description = "ミュートをオンする"
        class OpenDriveTray:
            name = "ドライブ・トレイを開閉"
            description = "CD/DVD-ROMドライブのトレイを制御する。"
            driveLabel = "ドライブ:"
            labels = [
                "ドライブ・トレイを切り替える: %s",
                "ドライブ・トレイを取り出す: %s",
                "ドライブ・トレイを閉じる: %s",
            ]
            options = [
                "ドライブ・トレイの開閉を切り替える",
                "ドライブ・トレイを開くだけ",
                "ドライブ・トレイを閉じるだけ",
            ]
            optionsLabel = "動作を選択"
        class PlaySound:
            name = "音声を再生"
            description = "音声を再生する"
            fileMask = "Wavファイル (*.WAV)|*.wav|すべてのファイル (*.*)|*.*"
            text1 = "音声ファイルのパス:"
            text2 = "終了するまで待つ"
        class PowerDown:
            name = "パソコンを電源切断"
            description = "システムをシャット・ダウンし電源切断をします。システムで電源オフ仕様をサポートしていなければいけません。"
        class PowerGroup:
            name = "電源管理"
            description = "パソコンの停止・休止・再起動・電源切断をします。またパソコンをロックしたり、現在のユーザからログオフすることもできます。"
        class Reboot:
            name = "パソコンを再起動"
            description = "システムを終了し、再立ち上げします。"
        class RegistryChange:
            name = "レジストリ値を変更"
            description = "Windowsのレジストリ値を変更する"
            actions = (
                "新規作成または変更",
                "存在する場合のみ変更",
                "削除",
            )
            labels = (
                '"%s"を%sに変更',
                '存在する場合のみ、"%s"を%sに変更',
                '"%s"を削除',
            )
        class RegistryGroup:
            name = "レジストリ"
            description = "Windowsレジストリの値を問い合わせまたは変更する。"
            actionText = "操作:"
            chooseText = "レジストリ・キーを選択:"
            defaultText = "(デフォルト)"
            keyOpenError = "レジストリ・キーのオープン・エラー"
            keyText = "キー:"
            keyText2 = "キー"
            newValue = "新しい値:"
            noKeyError = "キーが指定されていません"
            noNewValueError = "新しい値が指定されていません"
            noSubkeyError = "サブ・キーが指定されていません"
            noTypeError = "データ型が指定されていません"
            noValueNameError = "キー名が指定されていません"
            noValueText = "値が見つかりません"
            oldType = "現在のデータ型:"
            oldValue = "現在の値:"
            typeText = "データ型:"
            valueChangeError = "値を変更中にエラー"
            valueName = "キー名:"
            valueText = "値:"
        class RegistryQuery:
            name = "レジストリの問い合わせ"
            description = "Windowsのレジストリを検索し、値を返すか比較する。"
            actions = (
                "存在するか確認する",
                "結果を返す",
                "比較する",
            )
            labels = (
                '"%s"が存在するか確認する',
                '結果として"%s"を返す',
                '"%s"と%sを比較する',
            )
        class ResetIdleTimer:
            name = "アイドル・タイマをリセット"
            description = "アイドル・タイマをリセット"
        class SetClipboard:
            name = "クリップボードにコピー"
            description = "文字をシステムのクリップ・ボードにコピーする。"
            error = "クリップ・ボードを開けません"
        class SetDisplayPreset:
            name = "ディスプレイ・プリセットを設定"
            description = "ディスプレイ・プリセットを設定"
            fields = (
                "デバイス",
                "左",
                "上",
                "幅",
                "高さ",
                "周波数",
                "色の深さ",
                "付属",
                "最初",
                "フラグ",
            )
            query = "現在のディスプレイ設定を問い合わせする"
        class SetIdleTime:
            name = "アイドル・タイムを設定"
            description = "アイドル・タイムを設定"
            label1 = "アイドル・イベントが切り替わる前に"
            label2 = "秒待つ"
        class SetMasterVolume:
            name = "マスタ音量を設定"
            description = "マスタ音量を絶対値に設定する"
            text1 = "マスタ音量を"
            text2 = "パーセントに設定する。"
        class SetSystemIdleTimer:
            name = "アイドル・タイマを設定"
            description = "システムのアイドル・タイマを設定"
            choices = [
                "システムのアイドル・タイマを無効",
                "システムのアイドル・タイマを有効",
            ]
            text = "オプション選択:"
        class SetWallpaper:
            name = "壁紙を変更"
            description = "壁紙を変更"
            choices = (
                "中央に表示",
                "並べて表示",
                "拡大して表示",
            )
            fileMask = "すべての画像ファイル|*.jpg;*.bmp;*.gif;*.png|すべてのファイル (*.*)|*.*"
            text1 = "画像ファイル・パス:"
            text2 = "整列:"
        class ShowPicture:
            name = "画像を表示"
            description = "画面に画像を表示します。"
            allFiles = "すべてのファイル"
            allImageFiles = "すべてのイメージ・ファイル"
            display = "モニタ"
            path = "画像のファイル・パス(クリアする場合は空にする):"
        class SoundGroup:
            name = "サウンド・カード"
            description = "サウンド・カードを制御するアクションです。"
        class Standby:
            name = "パソコンを停止"
            description = "メモリー上に現在の状態を保存し、電源供給を停止します。"
        class StartScreenSaver:
            name = "スクリーン・セーバを開始"
            description = "現在Windowsで選択されているスクリーン・セーバを開始する。"
        class ToggleMute:
            name = "ミュートを切り替え"
            description = "ミュートを切り替え"
        class WakeOnLan:
            name = "Wake on LAN"
            description = "特別なネットワーク・パケットを送り、他のパソコンを立ち上げる。"
            parameterDescription = "立ち上げるパソコンのMACアドレス:"
    class Window:
        name = "Window(JA)"
        description = "特定のウィンドウを検索、移動、サイズ変更、キー入力といった、デスクトップ上のウィンドウ制御に関連したアクション。"
        class BringToFront:
            name = "前面"
            description = "特定のウィンドウを前面に出す。"
        class Close:
            name = "閉じる"
            description = "アプリケーション・ウィンドウを閉じる"
        class FindWindow:
            name = "ウィンドウ検索"
            description = 'マクロでウィンドウのアクションを行う際に、その対象となるウィンドウを検索します。\n\n<p>マクロで"ウィンドウ検索"のアクションがなければ、すべてのウィンドウのアクションは、最前面のウィンドウが対象になります。\n<p>編集ボックスではワイルド・カードを使えます。{*}は任意の文字列、{?}は任意の一文字を意味します。'
            drag1 = "私をウィンドウにドラックしてください。"
            drag2 = "今から私をウィンドウに移動してください。"
            hide_box = "ドラッグ中EventGhostを隠す"
            invisible_box = "目に見えないウィンドウも検索"
            label = "ウィンドウを検索: %s"
            label2 = "最前面のウィンドウを検索"
            matchNum1 = "値を返すのみ"
            matchNum2 = "番目に一致"
            onlyFrontmost = "最前面のウィンドウのみ一致"
            options = (
                "プログラム:",
                "ウィンドウ名:",
                "ウィンドウ・クラス:",
                "子ウィンドウ名:",
                "子ウィンドウ・クラス:",
            )
            refresh_btn = "更新"
            stopMacro = [
                "ターゲットが見つからなければマクロを停止",
                "ターゲットが見つかればマクロを停止",
                "マクロを停止しない",
            ]
            testButton = "テスト"
            wait1 = "ウィンドウが表示されるまでの最大待ち時間"
            wait2 = "秒"
        class Maximize:
            name = "最大化"
            description = "最大化"
        class Minimize:
            name = "最小化"
            description = "最小化"
        class MoveTo:
            name = "絶対移動"
            description = "絶対移動"
            label = "ウィンドウを%sに移動"
            text1 = "X座標を"
            text2 = "ピクセルに設定する"
            text3 = "Y座標を"
            text4 = "ピクセルに設定する"
        class Resize:
            name = "サイズ変更"
            description = "ウィンドウをサイズ変更する"
            label = "ウィンドウを%s, %sにサイズ変更する"
            text1 = "幅を"
            text2 = "ピクセルに設定する"
            text3 = "高さを"
            text4 = "ピクセルに設定する"
        class Restore:
            name = "元に戻す"
            description = "元に戻す"
        class SendKeys:
            name = "キー入力をエミュレーション"
            description = 'このアクションは他のプログラムを制御するためのキー入力をエミュレーションします。\n編集ボックスにキー入力させたい文字をタイプするだけです。\n\n<p>\n特殊キーをエミュレーションするには、{}でキーワードを囲む必要があります。\n例えば、カーソルの↑の場合、<b>{Up}</b>と記入します。\n複数のキーを組み合わせて入力する場合は、+で連結させます。\n例えば<b>{Shift+Ctrl+F1}</b>や<b>{Ctrl+V}</b>のようになります。\nキーワードは大文字小文字の区別はないので、{SHIFT+ctrl+F1}と書くことも\nできます。\n<p>\nキーボードの左側と右側に配置されている同じキーは、"L"か"R"を先頭につけて\n区別することができます。<br><br>\n\nWindowsキー:<br>\n<b>{Win}</b> または <b>{LWin}</b> または <b>{RWin}</b>\n<p>\n他にEventGhostが理解できるキーワード一覧は下記です。<br>\n<b>{Ctrl}</b> または <b>{Control}<br>\n{Shift}<br>\n{Alt}<br>\n{Return}</b> または <b>{Enter}<br>\n{Back}</b> または <b>{Backspace}<br>\n{Tab}</b> または <b>{Tabulator}<br>\n{Esc}</b> または <b>{Escape}<br>\n{Spc}</b> または <b>{Space}<br>\n{Up}<br>\n{Down}<br>\n{Left}<br>\n{Right}<br>\n{PgUp}</b> または <b>{PageUp}<br>\n{PgDown}</b> または <b>{PageDown}<br>\n{Home}<br>\n{End}<br>\n{Ins}</b> または <b>{Insert}<br>\n{Del}</b> または <b>{Delete}<br>\n{Pause}<br>{Capslock}<br>\n{Numlock}<br>\n{Scrolllock}<br>\n{F1}, {F2}, ... , {F24}<br>\n{Apps}</b> (コンテキスト・メニュ・キー)<b><br>\n<br>\n</b>テンキーのエミュレーションは下記です:<b><br>\n{Divide}<br>\n{Multiply}<br>\n{Subtract}<br>\n{Add}<br>\n{Decimal}<br>\n{Numpad0}, {Numpad1}, ... , {Numpad9}</b>\n\n'
            insertButton = "挿入"
            specialKeyTool = "キー・ツール"
            textToType = "入力文字:"
            useAlternativeMethod = "代替方法でキー入力のエミュレーションをする"
            class Keys:
                backspace = "Backspace"
                context = "コンテキスト・メニュ・キー"
                delete = "Delete"
                down = "↓"
                end = "End"
                enter = "Enter"
                escape = "Esc"
                home = "Home"
                insert = "Insert"
                left = "←"
                num0 = "Num 0"
                num1 = "Num 1"
                num2 = "Num 2"
                num3 = "Num 3"
                num4 = "Num 4"
                num5 = "Num 5"
                num6 = "Num 6"
                num7 = "Num 7"
                num8 = "Num 8"
                num9 = "Num 9"
                numAdd = "Num +"
                numDecimal = "Num ."
                numDivide = "Num /"
                numMultiply = "Num *"
                numSubtract = "Num -"
                pageDown = "Page Down"
                pageUp = "Page Up"
                returnKey = "Enter"
                right = "→"
                space = "Space"
                tabulator = "Tab"
                up = "↑"
                win = "Windowキー"
        class SendMessage:
            name = "メッセージ送信"
            description = "Windows-API SendMessage関数を使って、ウィンドウに特定のメッセージを送信します。もし望めばPostMessage関数も使えます。"
            text1 = "SendMessage関数の代わりにPostMessage関数を使う"
        class SetAlwaysOnTop:
            name = "最前面"
            description = "最前面に置く"
            actions = (
                "「常に最前面」をクリアする",
                "「常に最前面」をセットする",
                "「常に最前面」を切り替える",
            )
            radioBox = "動作を選択:"
    class Mouse:
        name = "Mouse(JA)"
        description = "マウスを制御するアクションを提供する。"
        class GoDirection:
            name = "マウスの方向移動開始"
            description = "マウスの方向移動開始"
            label = "マウスを%.2f°の方向に移動開始する"
            text1 = "マウスを"
            text2 = "の方向(0-360)に移動開始する"
        class LeftButton:
            name = "マウス左ボタン"
            description = "マウス左ボタン"
        class LeftDoubleClick:
            name = "マウス左ボタンをダブル・クリック"
            description = "マウス左ボタンをダブル・クリック"
        class MiddleButton:
            name = "マウス中ボタン"
            description = "マウス中ボタン"
        class MouseWheel:
            name = "マウス・ホイールを回す"
            description = "マウス・ホイールを回す"
            label = "マウス・ホイールを%dクリック回す"
            text1 = "マウス・ホイールを"
            text2 = "クリック回す。(マイナスなら下方向に回す)"
        class MoveAbsolute:
            name = "絶対移動"
            description = "絶対移動"
            label = "マウス座標をx:%s, y:%sに移動"
            text1 = "X座標を"
            text2 = "ピクセルに設定"
            text3 = "Y座標を"
            text4 = "ピクセルに設定"
        class MoveRelative:
            name = "相対移動"
            description = "相対移動"
            label = "マウス座標をx:%s, y:% sに変更"
            text1 = "X座標を"
            text2 = "ピクセル変更"
            text3 = "Y座標を"
            text4 = "ピクセル変更"
        class RightButton:
            name = "マウス右ボタン"
            description = "マウス右ボタン"
        class RightDoubleClick:
            name = "マウス右ボタンをダブル・クリック"
            description = "マウス右ボタンをダブル・クリック"
        class ToggleLeftButton:
            name = "マウス左ボタンを切り替え"
            description = "マウス左ボタンを切り替え"
    class Joystick:
        name = "Joystick"
    class Speech:
        name = "Speech(JA)"
        description = "Microsoft Speech API (SAPI)のText-To-Speechサービスを利用する。"
        class TextToSpeech:
            name = "Text to speech"
            description = "Microsoft Speech API (SAPI) を使い、文章をしゃべる。"
            buttonInsertDate = "日付挿入"
            buttonInsertTime = "時間挿入"
            errorCreate = "ボイス・オブジェクトを生成できません"
            errorNoVoice = "音声ファイル%sが利用できません"
            fast = "速い"
            label = "話す: %s"
            labelRate = "速度:"
            labelVoice = "音声:"
            labelVolume = "音量:"
            loud = "大声"
            normal = "普通"
            silent = "小声"
            slow = "遅い"
            textBoxLabel = "文字"
            voiceProperties = "声の特性"
    class USB_UIRT:
        name = "USB-UIRT(JA)"
        description = '<a href="http://www.usbuirt.com/">USB-UIRT</a> トランシーバのハードウェア・プラグイン。\n\n<p><a href="http://www.usbuirt.com/"><p><center><img src="picture.jpg" alt="USB-UIRT" /></a></center>'
        blinkRx = "IRを受信した時に点滅する"
        blinkTx = "IRを送信した時に点滅する"
        irReception = "IRの受付"
        legacyCodes = "レガシUIRT2互換イベントを生成する"
        notFound = "<見つかりません>"
        redIndicator = "赤色LEDの動作"
        stopCodes = "同じコードが続く場合、そのコードを一度だけ送信し、その後「繰り返し」を表す特殊コードを送信する"
        uuFirmDate = "ファームウェアの日付:"
        uuFirmVersion = "ファームウェアのバージョン:"
        uuInfo = "USB-UIRT情報"
        uuProtocol = "プロトコル・バージョン:"
        class TransmitIR:
            name = "IR送信"
            description = "USB-UIRTハードウェアを介してIRコードを送信する。"
            infinite = "無限"
            irCode = "IRコード:"
            learnButton = "IRコードを学習する..."
            repeatCount = "繰り返し数:"
            wait1 = "待機時間:"
            wait2 = "ms (IR送信前の待ち時間)"
            zone = "ゾーン:"
            zoneChoices = (
                "すべて",
                "外付け右ピンジャック",
                "外付け左ピンジャック",
                "内蔵エミッタ",
            )
            class LearnDialog:
                acceptBurstButton = "バーストを受け入れる"
                forceRaw = "RAWモードで学習する"
                frequency = "周波数"
                helpText = "1. リモコンをUSB-UIRT正面に照準を定める。約15cm距離を置く。\n\n2. 学習が終わるまで、リモコンの学習させたいボタンを押し続ける..."
                progress = "学習の進捗状況"
                signalQuality = "信号"
                title = "IRコードを学習する"
    class Webserver:
        name = "Webserver(JA)"
        description = "小さなWebサーバを実行します。HTMLページを介し、イベントを発生させて使います。"
        authBox = "ベーシック認証"
        authPassword = "パスワード:"
        authRealm = "レルム:"
        authUsername = "ユーザ名:"
        documentRoot = "HTMLドキュメント・ルート:"
        eventPrefix = "イベント・プレフィックス"
        generalBox = "一般設定"
        port = "TCP/IP ポート:"
    class Winamp:
        name = "WinAmp(JA)"
        description = '<a href="http://www.winamp.com/">Winamp</a> を制御するアクションを追加する。'
        infoGroupDescription = "Winampの様々な情報を問い合わせするためのアクションです。これを用いると、例えば小さなLCD/VFDにWinampの情報を表示させることができます。"
        infoGroupName = "情報検索"
        class ChangeRepeatStatus:
            name = "繰り返しの状態を変更"
            description = "プレイ・リストの繰り返しの状態を変更する。"
            radioBoxLabel = "オプション"
            radioBoxOptions = [
                "繰り返ししない",
                "繰り返しする",
                "繰り返しを切り替える",
            ]
        class ChangeShuffleStatus:
            name = "シャッフルの状態を変更"
            description = "シャッフルの状態を変更する。"
            radioBoxLabel = "オプション"
            radioBoxOptions = [
                "シャッフルしない",
                "シャッフルする",
                "シャッフルを切り替える",
            ]
        class ChangeVolume:
            name = "音量レベルを変更"
            description = "現在の音量に対して、相対的に音量を変更する。"
            label = "音量を%.2f %%変更する"
            text1 = "音量を"
            text2 = "パーセント変更する。"
        class ChooseFile:
            name = "ファイルを再生"
            description = "ファイル・ダイアログを開く。"
        class DiscretePause:
            name = "一時停止を区別"
            description = "Winampが再生中なら一時停止するが、既に停止しているなら何もしない。"
        class ExVis:
            name = "ビジュアライゼーションを実行"
            description = "現在のビジュアライゼーション・プラグインを実行する。"
        class Exit:
            name = "終了"
            description = "Winampを終了する。"
        class Fadeout:
            name = "フェード・アウト"
            description = "フェード・アウトして停止する。"
        class FastForward:
            name = "進む"
            description = "5秒進む。"
        class FastRewind:
            name = "戻る"
            description = "5秒戻る。"
        class GetBitRate:
            name = "ビット・レートを取得"
            description = "現在演奏している曲のビット・レート(kbps)を取得する。"
        class GetChannels:
            name = "チャンネル数を取得"
            description = "現在演奏している曲のチャンネル数(モノラル、ステレオ)を取得する。"
        class GetDuration:
            name = "演奏時間を取得"
            description = "現在演奏している曲の演奏時間(秒)を取得する。"
        class GetElapsed:
            name = "曲の経過時間を取得"
            description = "現在演奏している曲の経過時間(秒)を取得する。"
        class GetLength:
            name = "プレイ・リストの曲数を取得"
            description = "プレイ・リストの曲数を取得する。"
        class GetPlayingSongTitle:
            name = "現在演奏している曲のタイトルを取得"
            description = "現在演奏している曲のタイトルを取得する。"
        class GetPosition:
            name = "プレイ・リストの局番を取得"
            description = "プレイ・リスト中で現在演奏している曲番(位置)を取得する。"
        class GetRepeatStatus:
            name = "繰り返しの状態を取得"
            description = "プレイ・リストの繰り返しの状態(1=リピート on, 0=リピート off)を取得する。"
        class GetSampleRate:
            name = "サンプル・レートを取得"
            description = "現在演奏している曲のサンプル・レート(khz)を取得する。"
        class GetShuffleStatus:
            name = "シャッフルの状態を取得"
            description = "シャッフルの状態(1=シャッフル on, 0=シャッフル off)を取得する。"
        class GetVolume:
            name = "音量レベルを取得"
            description = "音量レベルをパーセンテージ(%)で取得する。"
        class NextTrack:
            name = "次のトラック"
            description = "[次のトラック]ボタンを押す操作をシミュレーションする。"
        class Pause:
            name = "一時停止"
            description = "[一時停止]ボタンを押す操作をシミュレーションする。"
        class Play:
            name = "再生"
            description = "[再生]ボタンを押す操作をシミュレーションする。"
        class PreviousTrack:
            name = "前のトラック"
            description = "[前のトラック]ボタンを押す操作をシミュレーションする。"
        class SetVolume:
            name = "音量レベルを設定"
            description = "音量のパーセンテージ(%)を設定する。"
            label = "音量を%.2f%%に設定する"
            text1 = "音量を"
            text2 = "パーセントに設定する。"
        class ShowFileinfo:
            name = "ファイル情報を表示"
            description = "情報ボックスを開く。"
        class Stop:
            name = "停止"
            description = "[停止]ボタンを押す操作をシミュレーションする。"
        class TogglePlay:
            name = "再生を切り替え"
            description = "Winampの再生と一時停止を切り替える。"
        class ToggleRepeat:
            name = "繰り返しを切り替え"
            description = "繰り返しを切り替える。"
        class ToggleShuffle:
            name = "シャッフルを切り替え"
            description = "シャッフルを切り替える。"
        class VolumeDown:
            name = "音量を下げる"
            description = "Winampの音量を1%小さくする。"
        class VolumeUp:
            name = "音量を上げる"
            description = "Winampの音量を1%大きくする。"
    class X10:
        name = "X10 Remote(JA)"
        description = 'X10互換RFリモコンのハードウェア・プラグイン。\n\n<p>\nサポートしているリモコン:\n<ul>\n<li><a href="http://www.ati.com/products/remotewonder/index.html">\nATI Remote Wonder™</a></li>\n<li><a href="http://www.ati.com/products/remotewonderplus/index.html">\nATI Remote Wonder™ PLUS</a></li>\n<li><a href="http://www.snapstream.com/">\nSnapStream Firefly</a></li>\n<li><a href="http://www.nvidia.com/object/feature_PC_remote.html">\nNVIDIA Personal Cinema Remote</a></li>\n<li><a href="http://www.marmitek.com/">\nMarmitek PC Control</a></li>\n<li><a href="http://www.pearl.de/product.jsp?pdid=PE4444&catid=1601">\nPearl Q-Sonic Master Remote 6in1</a></li>\n<li><a href="http://www.niveusmedia.com/support/PCremote.htm">\nNiveus PC Remote Control</a></li>\n<li>Medion RF Remote Control</li>\n</ul>\n\n\n'
        allButton = "すべて"
        errorMesg = "X10レシーバが見つかりません！"
        idBox = "アクティブIDs:"
        noneButton = "なし"
        remoteBox = "リモコンの種類:"
        usePrefix = "イベント・プレフィックス:"
    class X10_CM15A:
        name = "X10 CM15A(JA)"
        description = '<a href="http://www.x10.com/activehomepro/sneakpreview.html">CM15A</a> トランシーバのハードウェア・プラグイン\n\n<p><a href="http://www.x10.com/activehomepro/sneakpreview.html"><p><center><img src="picture.jpg" alt="CM15A" /></a></center>'
        class TransmitX10:
            name = "X10送信"
            description = "ハードウェアCM15Aを介してX10コマンドを送信する。"
            cmdType = "コマンド:"
            cmdTypeChoices = (
                "PLC",
                "RF",
            )
            houseCode = "ハウス・コード:"
            percent = "パーセント:"
            sendLabel = "送信"
            state = "状態:"
            stateChoices = (
                "Off",
                "On",
                "Bright",
                "Dim",
                "All Lights Off",
                "All Lights On",
            )
            unitCode = "ユニット・コード:"
