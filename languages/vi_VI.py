class General:
    apply = "Cập nhật"
    autostartItem = "Khởi động tự động"
    browse = "Chọn"
    cancel = "Hủy"
    choose = "Chọn"
    configTree = "Cây thiết lập"
    deleteLinkedItems = "Có ít nhất 1 mục ngoài lựa chọn của bạn tham chiếu tới 1 mục trong lựa chọn của bạn. Nếu bạn tiếp tục xóa mục đã lựa chọn này, mục tham chiếu kia sẽ không hoạt động đúng.\n\nBạn có chắc xóa mục lựa chọn này? "
    deleteManyQuestion = "Mục này có %s mục con.\nBạn có chắc là xóa tất cả?"
    deletePlugin = "Plugin này được sử dụng bởi 1 action trong thiết lập của bạn.\nBạn không thể gỡ bỏ nó trước khi mọi action sử dụng plugin này được gỡ bỏ."
    deleteQuestion = "Bạn có chắc xóa mục này"
    help = "&Trợ Giúp"
    moreTag = "Tiếp..."
    no = "&Không"
    noOptionsAction = "Action này không có thiết lập nào."
    noOptionsPlugin = "Plugin này không có thiết lập nào."
    ok = "OK"
    pluginLabel = "Plugin: %s"
    settingsActionCaption = "Các thiết lập Action"
    settingsEventCaption = "Cấu hình Event"
    settingsPluginCaption = "Cấu hình Plugin"
    test = "&Thử trước"
    unnamedEvent = "<event chưa có tên>"
    unnamedFile = "<File chưa có tên>"
    unnamedFolder = "<Folder chưa có tên>"
    unnamedMacro = "<Macro chưa có tên>"
    yes = "&Đúng"
class MainFrame:
    onlyLogAssigned = "&Log chỉ sử dụng với các event được gán và kích hoạt ở cây thiết lập"
    onlyLogAssignedToolTip = "Nếu chọn, khu vực log sẽ chỉ hiện lên những Event đang được thực hiện trong thiết lập hiện tại. Vì vậy bạn *không * nên chọn vào ô này trong khi bạn muốn gán 1 Event mới "
    class Logger:
        caption = "Vùng Log các thao tác sự kiện"
        welcomeText = "---> Chào mừng bạn đã vào chương trình Eventghost<---"
    class Menu:
        About = "Thông tin về Eventghost"
        AddAction = "Tạo thêm Action..."
        AddEvent = "Tạo thêm Event..."
        AddFolder = "Tạo thêm Folder..."
        AddMacro = "Tạo thêm Macro..."
        AddPlugin = "Tạo thêm Plugin..."
        Apply = "Cập nhậy thay đổi"
        CheckUpdate = "Cập nhật nâng cấp"
        ClearLog = "Xóa Log"
        Close = "&Đóng"
        CollapseAll = "&Co lại tất cả"
        ConfigurationMenu = "&Thiết lập"
        Configure = "Thiết lập"
        Copy = "&Copy"
        Cut = "Cu&t"
        Delete = "&Xóa"
        Disabled = "Tắt"
        EditMenu = "&Thao tác"
        Execute = "Thực hiện"
        Exit = "&Thoát"
        ExpandAll = "&Mở ra tất cả"
        ExpandOnEvents = "Chọn mục để thực hiện"
        Export = "Xuất..."
        FileMenu = "&File"
        Find = "&Tìm..."
        FindNext = "Tìm &Tiếp"
        HelpContents = "&Nội dung trợ giúp"
        HelpMenu = "&Trợ giúp"
        HideShowToolbar = "Thanh công cụ"
        Import = "Nhập từ nguồn khác..."
        IndentLog = "Lùi dòng Log để dễ nhìn"
        LogActions = "Log Actions"
        LogMacros = "Log Macros"
        LogTime = "Log Thời gian"
        New = "&Mới"
        Open = "&Mở..."
        Options = "&Lựa chọn..."
        Paste = "&Paste"
        PythonShell = "Python Shell"
        Redo = "&Redo"
        Rename = "Đổi tên"
        Reset = "Reset"
        Save = "&Lưu"
        SaveAs = "Lưu lại file &khác..."
        SelectAll = "Chọn tất cả"
        Undo = "&Undo"
        ViewMenu = "Hiển thị"
        WebForum = "&Forum trợ giúp"
        WebHomepage = "Home &Page"
        WebWiki = "&Wiki"
    class Messages:
        cantAddAction = "Bạn không thể tạo thêm 1 Action tại đây.\nXin hãy chọn 1 Macro hoặc 1 vị trí trong 1 Macro mà bạn muốn Event được thêm vào"
        cantAddEvent = "Bạn không thể tạo thêm 1 Event tại đây.\n\nHãy chọn 1 Macro  mà bạn muốn Event được thêm vào."
        cantConfigure = "Bạn không thể thiết lập mục này\n\nChỉ có Action, Event và Plugin mới thay đổi được thiết lập."
        cantDisable = "Mục gốc và mục Khởi động tự động không thể bị vô hiệu."
        cantExecute = "Mục gốc, các mục Folder và Event không thể thực hiện gì."
        cantRename = "Chỉ có Folder, Macro và Action có thể đổi tên"
    class SaveChanges:
        dontSaveButton = "&Không Lưu"
        mesg = "File đã bị thay đổi.\n\nBạn có muốn lưu lại những thay đổi này?"
        saveButton = "&Lưu"
    class TaskBarMenu:
        Exit = "Thoát"
        Hide = "Ẩn EventGhost"
        Show = "Hiện EventGhost"
    class Tree:
        caption = "Vùng thiết lập"
class Error:
    FileNotFound = 'Không tìm thấy file "%s"'
    InAction = 'Lỗi trong Action: "%s"'
    configureError = "Lỗi khi thiết lập : %s"
    pluginLoadError = "Lỗi khi nạp file plugin %s"
    pluginNotActivated = 'Plugin "%s" chưa được kích hoạt'
    pluginStartError = "Lỗi khởi động plugin: %s"
class Exceptions:
    DeviceInitFailed = "Không thể khởi động thiết bị!"
    DeviceNotFound = "Không tìm thấy thiết bị!"
    DeviceNotReady = "Thiết bị chưa sẵn sàng!"
    DriverNotFound = "Không tìm thấy driver!"
    DriverNotOpen = "Không thể mở driver!"
    InitFailed = "Quá trình khởi động bị lỗi!"
    PluginLoadError = "Nạp plugin lỗi!"
    PluginNotFound = "Không tìm thấy plugin!"
    ProgramNotFound = "Không tìm thấy chương trình!"
    ProgramNotRunning = "Chương trình chưa chạy!"
    SerialOpenFailed = "Không thể mở cổng Serial!"
class CheckUpdate:
    ManErrorMesg = "Không thể lấy được thông tin trên website của EventGhost\n\nXin vui lòng thử lại."
    ManOkMesg = "Hiện tại chưa có phiên bản Eventghost nào mới hơn"
    downloadButton = "Truy cập trang Download"
    newVersionMesg = "Eventghost vừa nâng cấp phiên bản mới!\n\n                Phiên bản hiện tại: %s\n                Phiên bản mới nhất: %s\n\nBạn có muốn truy cập web để tải về?"
    waitMesg = "Xin vui lòng đợi trong lúc Eventghost thu thập các thông tin để nâng cấp."
class AddActionDialog:
    descriptionLabel = "Mô tả"
    title = "Chọn 1 Action để thêm vào..."
class AddPluginDialog:
    author = "Tác giả:"
    descriptionBox = "Mô tả"
    externalPlugins = "Liên kết ngoài"
    noInfo = "Không có thông tin nào tồn tại."
    noMultiload = "Plugin này không hỗ trợ chạy đồng thời và bạn đã có sẵn plugin này đang chạy trong thiết lập của bạn."
    noMultiloadTitle = "Không thể chạy đồng thời"
    otherPlugins = "Khác"
    programPlugins = "Điều khiển chương trình"
    remotePlugins = "Bộ thu tín hiệu remote"
    title = "Chọn một plugin để thêm vào..."
    version = "Phiên bản:"
class AddActionGroupDialog:
    caption = "Thêm Actions?"
    message = "EventGhost có thể thêm một folder với tất cả action của plugin này vào cây thiết lập. Nếu bạn muốn làm vậy, chọn 1 vị trí để thêm vào và ấn OK.\n\nTrong trường hợp ngược lại bạn ấn nút Hủy."
class EventItem:
    eventItem = "Event"
    eventName = "Tên Event:"
    notice = "Chú ý: Bạn có thể kéo và thả các Event từ khu vực Log vào một Macro"
class OptionsDialog:
    CheckUpdate = "Kiểm tra cập nhật phiên bản mới lúc khởi động"
    HideOnClose = "Thu nhỏ xuống khay hệ thống khi đóng cửa sổ"
    HideOnStartup = "Ẩn khi khởi động"
    LanguageGroup = "Ngôn ngữ"
    StartGroup = "Lúc khởi động"
    StartWithWindows = "Tự động khởi động Eventghost cùng hệ thống"
    Tab1 = "Tổng quát"
    Title = "Các lựa chọn"
    UseAutoloadFile = "Tự động nạp file"
    Warning = "Ngôn ngữ sẽ thay đổi sau khi bạn khởi động lại chương trình"
    confirmDelete = "Xác nhận xóa nhánh cây thiết lập"
    limitMemory1 = "Giới hạn sử dụng bộ nhớ khi ở trạng thái thu nhỏ về"
    limitMemory2 = "MB"
class FindDialog:
    caseSensitive = "&Tìm chính xác"
    direction = "Hướng tìm"
    down = "$Xuống"
    findButton = "&Tìm tiếp"
    notFoundMesg = 'Không tìm thấy "%s".'
    searchLabel = "Tìm &kiếm:"
    searchParameters = "Tìm với những thông số sau"
    title = "Tìm"
    up = "&Lên"
    wholeWordsOnly = "Tìm toàn &bộ từ"
class AboutDialog:
    Author = "Tác giả: %s"
    CreationDate = "%a, %d %b %Y %H:%M:%S"
    Title = "Thông tin về EventGhost"
    Version = "Phiên bản: %s (build %s)"
    tabAbout = "Thông tin"
    tabChangelog = "Cập nhật"
    tabLicense = "Thỏa thuận bản quyền"
    tabSpecialThanks = "Chân thành cảm ơn "
    tabSystemInfo = "Thông tin hệ thống"
class Plugin:
    class EventGhost:
        name = "EventGhost"
        description = "Tại đây bạn có thể tìm thấy các action điều khiển các chức năng của EventGhost"
        class AutoRepeat:
            name = "Tự động lặp lại macro hiện tại"
            description = "Tạo macro để những lệnh này được thêm vào một macro tự động lặp lại."
            seconds = "thứ hai"
            text1 = "Bắt đầu lặp lại lần thứ nhất sau"
            text2 = "với  1 lặp lại mỗi"
            text3 = "Tăng thêm sự lặp lại sau"
            text4 = "đến 1 lặp lại mỗi"
        class Comment:
            name = "Chú thích"
            description = "Đây là chú thích cho các lệnh của bạn - không có tác dụng thực hiện lệnh gì cả."
        class DisableItem:
            name = "Tắt"
            description = "Vô hiệu hóa 1 mục"
            cantSelect = "Mục bạn chọn không thể thay đổi trạng thái đang kích hoạt của nó.\n\nXin hãy chọn mục khác."
            label = "Tắt: %s"
            text1 = "Vui lòng chọn mục sẽ được vô hiệu hóa:"
        class EnableExclusive:
            name = "Loại trừ kích hoạt một Folder/Macro"
            description = "Mục này có tác dụng kích hoạt 1 Folder hoặc 1 Macro nào đó trong thiết lập của bạn, nhưng đồng thời tắt tất cả những Folder hoặc Macro khác mà nằm chung 1 nhánh trên cây thiết lập với Folder(Macro) cần kích hoạt."
            cantSelect = "Mục bạn chọn không thể thay đổi trạng thái đang kích hoạt của nó.\n\nXin hãy chọn mục khác."
            label = "Kích hoạt loạt trừ : %s"
            text1 = "Vui lòng chọn folder/macro sẽ được kích hoạt:"
        class EnableItem:
            name = "Kích hoạt 1 mục"
            description = "Kích hoạt 1 mục trên cây thiết lập"
            cantSelect = "Mục bạn chọn không thể thay đổi trạng thái đang kích hoạt của nó.\n\nXin hãy chọn mục khác."
            label = "Kích hoạt: %s"
            text1 = "Vui lòng chọn mục sẽ được kích hoạt:"
        class FlushEvents:
            name = "Xóa những Event đang chờ lệnh"
            description = '<rst>\n        Mục này sẽ xóa tất cả những Event đang chờ thực hiện.\n        \n        Sử dụng hữu dụng trong trường hợp 1 macro có quá trình thực hiện lệnh quá lâu\n        và các event phải chờ thực hiện quá lâu thì nên dừng luôn\n        \n        **Ví dụ:** Bạn có 1 macro "Khởi động hệ thống" cần thực hiện tới 90 giây. Người dùng\n        cuối sẽ không nhìn thấy gì khi máy chiếu bật sáng mà quá trình này mất 60 giây. Rất có \n        khả năng anh ta sẽ dùng remote ấn thêm vài lần và như vật macro này sẽ được kích hoạt\n        vài lần, khiến cho quá trình thực hiện lệnh dài ra do liên tục bắt đầu khởi động. Nếu bạn\n        cho một lệnh "Xóa các event đang chờ thực hiện" vào cuối macro của bạn, tất cả những\n        thao tác ấn nút remote thừa sẽ bị bỏ qua.\n    '
        class JumpIfLongPress:
            name = "Nhảy đến 1 vị trí nếu ấn giữ trong thời gian dài"
            description = "Nhảy đến 1 macro khác, nếu nút trên remote được ấn giữ lâu hơn thời gian đã được thiết lập"
            label = "Nếu nút được ấn giữ trong vòng %s giây, nhảy đến %s"
            text1 = "Nếu nút được ấn giữ lâu hơn"
            text2 = "giây,"
            text3 = "nhảy đến:"
            text4 = "Chọn macro ấn giữ lâu..."
            text5 = "Vui lòng chọn macro sẽ được kích hoạt nếu event là 1 event dài."
        class NewJumpIf:
            name = "Nhảy"
            description = "Nhảy đến 1 macro khác nếu thỏa mãn điều kiện"
            choices = [
                "Action cuối thực hiện thành công",
                "Action cuối thực hiện không thành công",
                "luôn luôn",
            ]
            labels = [
                'Nếu thành công nhảy tới "%s"',
                'Nếu không thành công nhảy tới "%s"',
                'Nhảy tới "%s"',
                'Nếu thành công nhảy tới "%s" và quay lại',
                'Nếu không thành công nhảy tới "%s"',
                'Nhảy tới "%s" và quay lại',
            ]
            mesg1 = "Chọn macro..."
            mesg2 = "Vui lòng chọn macro sẽ thực thi khi thỏa mãn điều kiện"
            text1 = "Nếu:"
            text2 = "Nhảy tới:"
            text3 = "và quay lại sau khi thực hiện"
        class PythonCommand:
            name = "Lệnh Python"
            description = "Thực hiện một lệnh Python đơn."
            parameterDescription = "Câu lệnh Python:"
        class PythonScript:
            name = "Python Script"
            description = "Full featured Python script."
        class ShowOSD:
            name = "Hiện OSD"
            description = "Hiện lên 1 vùng (dòng) hiển thị lên màn hình( On Screen Display)."
            alignment = "Căn chỉnh vị trí"
            alignmentChoices = [
                "Phía trên bên trái",
                "Phía trên bên phải",
                "Phía dưới bên trái",
                "Phía dưới bên phải",
                "Trung tâm màn hình",
                "Phía dưới vùng trung tâm",
                "Phía trên vùng trung tâm",
                "Phía trái vùng trung tâm",
                "Phía phải vùng trung tâm",
            ]
            display = "Hiển thị trên màn hình:"
            editText = "Chữ hiển thị:"
            label = "Hiện OSD: %s"
            osdColour = "Màu chữ:"
            osdFont = "Font chữ:"
            outlineFont = "Đường bao ngoài OSD"
            skin = "Sử dụng skin"
            wait1 = "Tự động ẩn OSD sau"
            wait2 = "giây (0 = never)"
            xOffset = "Horizontal offset X:"
            yOffset = "Vertical offset Y:"
        class StopProcessing:
            name = "Dừng thực hiện event này"
            description = "Sau action này, Eventghost sẽ không thực hiện các macro của event đã được xử lý"
        class TriggerEvent:
            name = "Kích hoạt Event"
            description = "khiến 1 event được tạo ra(sau 1 khoảng thời gian)"
            labelWithTime = 'Kích hoạt event "%s" sau %.2f giây'
            labelWithoutTime = 'Kích hoạt event "%s"'
            text1 = "Chuỗi Event kích hoạt:"
            text2 = "Độ trễ kích hoạt event:"
            text3 = "giây. (0= ngay lập tức)"
        class Wait:
            name = "Đợi 1 khoảng thời gian"
            description = "Đợi 1 khoảng thời gian"
            label = "Đợi : %s giây"
            seconds = "giây"
            wait = "Đợi"
    class System:
        name = "Hệ thống"
        description = "Điều khiển mọi chức năng hệ thống của bạn như card sound, đồ họa, quản lý điện..."
        forced = "Cưỡng buộc: %s"
        forcedCB = "Cưỡng buộc đóng mọi chương trình"
        class ChangeDisplaySettings:
            name = "Thay đổi thiết lập màn hình"
            description = "Thay đổi thiết lập màn hình"
            colourDepth = "Độ sâu màu:"
            display = "Hiển thị:"
            frequency = "Tần số:"
            includeAll = "Bao gồm cả những chế độ màn hình không hỗ trợ."
            label = "Thay đổi màn hình%d sang chế độ %dx%d@%d Hz"
            resolution = "Độ phân giải:"
            storeInRegistry = "Lưu chế độ vào registry."
        class ChangeMasterVolumeBy:
            name = "Thay đổi Master Volume"
            description = "Thay đổi âm lượng tổng từ thông số hiện tại."
            text1 = "Thay đổi âm lượng tổng"
            text2 = "phần trăm(%)"
        class Execute:
            name = "Chạy ứng dụng"
            description = "Chạy 1 file exe"
            FilePath = "Chạy file:"
            Parameters = "Thông số kèm theo nếu có(command line):"
            ProcessOptions = (
                "Thời gian thực",
                "Hơn mức bình thường",
                "Bình thường",
                "dưới mức bình thường",
                "Nghỉ",
            )
            ProcessOptionsDesc = "Mức ưu tiên"
            WaitCheckbox = "Đợi đến khi ứng dụng được đóng trước khi thực hiện"
            WindowOptions = (
                "Cửa sổ bình thường",
                "Thu nhỏ",
                "Phóng to",
                "Ẩn",
            )
            WindowOptionsDesc = "Lựa chọn trạng thái cửa sổ:"
            WorkingDir = "Thư mục:"
            browseExecutableDialogTitle = "Chọn file exe"
            browseWorkingDirDialogTitle = "Chọn thư mục"
            label = "Khởi động chương trình: %s"
        class Hibernate:
            name = "Ngủ đông PC"
            description = "Chức năng này sẽ làm hệ thống nghỉ bằng cách tắt máy vào trạng thái hibernation (S4)"
        class LockWorkstation:
            name = "Khóa máy"
            description = "Chức năng khóa màn hình máy tính bảo vệ xâm nhập trái phép."
        class LogOff:
            name = "Log-off tài khoản người dùng hiện tại"
            description = "Đóng tất cả các chương trình đang thực hiện và đăng xuất."
        class MonitorGroup:
            name = "Màn hình"
            description = "Action này điều khiển trạng thái điện của màn hình PC."
        class MonitorPowerOff:
            name = "Tắt màn hình"
            description = "Tắt màn hình vào chế độ tiết kiệm điện"
        class MonitorPowerOn:
            name = "Bật màn hình"
            description = "Bật lại màn hình nếu ở trạng thái tắt hoặc dừng trình bảo vệ màn hình."
        class MonitorStandby:
            name = "Thiết lập màn hình vào chế độ nghỉ(stand-by mode)"
            description = "Đặt màn hình vào chế độ tiêu thụ năng lượng thấp."
        class MuteOff:
            name = "Tắt chế độ câm lặng"
            description = "Tắt chế độ câm lặng"
        class MuteOn:
            name = "Bật chế độ câm lặng"
            description = "Bật chế độ câm lặng"
        class OpenDriveTray:
            name = "Đóng/Mở khay ổ đĩa"
            description = "Điều khiển khay đĩa của ổ CD/DVD"
            driveLabel = "Ổ chỉ định:"
            labels = [
                "Đảo trạng thái khay ổ đĩa: %s",
                "Mở khay ổ đĩa: %s",
                "Đóng khay ổ đĩa: %s",
            ]
            options = [
                "Đảo trạng thái đóng và mở của khay ổ đĩa",
                "Chỉ mở khay ổ đĩa",
                "Chỉ đóng khay ổ đĩa",
            ]
            optionsLabel = "Chọn action"
        class PlaySound:
            name = "Chơi file âm thanh"
            description = "Chơi file âm thanh"
            fileMask = "Wav-Files (*.WAV)|*.wav|All-Files (*.*)|*.*"
            text1 = "Đường dẫn file:"
            text2 = "Đợi để thực hiện xong"
        class PowerDown:
            name = "Tắt PC"
            description = "Shutdow hệ thống và tắt máy."
        class PowerGroup:
            name = "Quản lý điện năng"
            description = "Những action này sẽ làm tạm nghỉ, ngủ đông, khởi động lại, tắt máy. Cũng có thể khóa máy hoặc đăng xuất tài khoản người dùng hiện tại."
        class Reboot:
            name = "Khởi động lại máy tính"
            description = "Shutdown hệ thống và khởi động lại."
        class RegistryChange:
            name = "Thay đổi giá trị Registry"
            description = "Thay đổi giá trị của registry trong windows"
            actions = (
                "tạo mới hoặc thay đổi",
                "thay đổi nếu chỉ tồn tại",
                "xóa",
            )
            labels = (
                'Thay đổi "%s"  đến %s',
                'Thay đổi "%s"  đến %s nếu chỉ tồn tại',
                'Xóa "%s"',
            )
        class RegistryGroup:
            name = "Registry"
            description = "Truy vấn hoặc thay đổi giá trị trong Registry"
            actionText = "Action:"
            chooseText = "Chọn Registry Key: "
            defaultText = "(Mặc định)"
            keyOpenError = "Lỗi mở registry key"
            keyText = "Key:"
            keyText2 = "Key"
            newValue = "Giá trị mới:"
            noKeyError = "Không có key xác định"
            noNewValueError = "Không có giá trị xác định"
            noSubkeyError = "Không có subkey xác định"
            noTypeError = "Không có loại xác định"
            noValueNameError = "Không giá trị tên xác định"
            noValueText = "Không tìm thấy giá trị"
            oldType = "Kiểu hiện tại:"
            oldValue = "Giá trị hiện tại:"
            typeText = "Kiểu:"
            valueChangeError = "Lỗi khi thay đổi giá trị"
            valueName = "Tên giá trị:"
            valueText = "Giá trị:"
        class RegistryQuery:
            name = "Truy vấn Registry"
            description = "Truy vấn Registry và trả về giá trị hoặc so sánh với giá trị"
            actions = (
                "kiểm tra nếu tồn tại",
                "trả về kết quả",
                "so sánh với",
            )
            labels = (
                'Kiểm tra nếu "%s" tồn tại',
                'Trả về "%s" như kết quả',
                'So sánh "%s" với %s',
            )
        class ResetIdleTimer:
            name = "Thiết lập lại bộ đếm trạng thái nghỉ"
            description = "Thiết lập lại bộ đếm trạng thái nghỉ"
        class SetClipboard:
            name = "Copy chuỗi vào clipboard"
            description = "Copy chuỗi thông số vào clipboard hệ thống"
            error = "Không thể mở clipboard"
        class SetDisplayPreset:
            name = "Thiết lập sẵn màn hình"
            description = "Các thiết lập sẵn cho màn hình"
            fields = (
                "Thiết bị",
                "Trái",
                "Trên",
                "Chiều rộng",
                "Chiều cao",
                "Tần sô",
                "Độ sâu màu",
                "Gắn vào",
                "Chính",
                "Flags",
            )
            query = "Truy vấn các thiết lập màn hình"
        class SetIdleTime:
            name = "Thiết lập bộ đếm trạng thái nghỉ"
            description = "Thiết lập bộ đếm trạng thái nghỉ"
            label1 = "Đợi"
            label2 = "giây trước khi kích hoạt event trạng thái nghỉ."
        class SetMasterVolume:
            name = "Thiết lập Master Volume"
            description = "Thiết lập âm lượng tổng từ đến 1 giá trị cố định."
            text1 = "Thiết lập Master Volume đến"
            text2 = "phần trăm(%)."
        class SetSystemIdleTimer:
            name = "Thiết lập bộ đếm trạng thái nghỉ hệ thống"
            description = "Thiết lập bộ đếm trạng thái nghỉ hệ thống"
            choices = [
                "Tắt bộ đếm trạng thái nghỉ hệ thống",
                "Kích hoạt bộ đếm trạng thái nghỉ hệ thống",
            ]
            text = "Lựa chọn:"
        class SetWallpaper:
            name = "Đổi ảnh nền Wallpaper"
            description = "Đổi ảnh nền Wallpaper"
            choices = (
                "Trung tâm",
                "Xếp lớp",
                "Giãn cho vừa màn hình",
            )
            fileMask = "All Image Files|*.jpg;*.bmp;*.gif;*.png|All Files (*.*)|*.*"
            text1 = "Đường dẫn đến file ảnh:"
            text2 = "Căn chỉnh"
        class ShowPicture:
            name = "Hiển thị 1 bức ảnh"
            description = "Hiển thị 1 bức ảnh lên màn hình"
            allFiles = "Tất cả các file"
            allImageFiles = "Tất cả các file ảnh"
            display = "Màn hình"
            path = "Đường dẫn đến ảnh (để trống nếu xóa):"
        class SoundGroup:
            name = "Card âm thanh"
            description = "Những action điều khiển Card âm thanh của PC"
        class Standby:
            name = "Stand By( Nghỉ PC)"
            description = "Chức năng này sẽ tắt máy vào trạng thái nghỉ."
        class StartScreenSaver:
            name = "Bật trình bảo vệ màn hình của windows"
            description = "Bật trình bảo vệ màn hình đã được chọn sẵn"
        class ToggleMute:
            name = "Đảo trạng thái của chế độ câm lặng"
            description = "Đảo chế độ câm lặng từ không sang có hoặc ngược lại"
        class WakeOnLan:
            name = "Wake on LAN"
            description = "Đánh thức 1 PC khác thông qua 1 gói tin gửi qua mạng LAN"
            parameterDescription = "Địa chỉ MAC của máy cần đánh thức:"
    class Window:
        name = "Cửa sổ"
        description = "Những action liên quan đến điều khiển các của sổ trên desktop như tìm 1 cửa sổ xác định, di chuyển, thay đổi kích cỡ và gửi 1 phím bấm đến cửa sổ đó."
        class BringToFront:
            name = "Cho lên trên cùng"
            description = "Cho 1 cửa sổ xác định lên trên cùng các cửa sổ khác."
        class Close:
            name = "Đóng"
            description = "Đóng cửa sổ chương trình ứng dụng"
        class FindWindow:
            name = "Tìm 1 cửa sổ"
            description = 'Tìm 1 cửa sổ để về sau có thể sử dụng như một đối tượng của action nào đó trong macro.\n<p> Nếu 1 macro không có action "Tìm 1 cửa sổ", tất cả các action trong đó sẽ lấy đối tượng là cửa sổ trên cùng.<p>Trong hộp sửa đổi bạn có thể sử dụng dấu {*} để chọn bất kì từ nào và {?} để chọn 1 từ đơn lẻ.'
            drag1 = "Kéo cái này\nvào 1 cửa sổ."
            drag2 = "Di chuyển cái này\nvào 1 cửa sổ."
            hide_box = "Ẩn EventGhost khi kéo"
            invisible_box = "Tìm cả các mục ẩn"
            label = "Tìm cửa sổ: %s"
            label2 = "Tìm cửa sổ trên cùng"
            matchNum1 = "Chỉ trả về \nkết quả thứ"
            matchNum2 = "(Only return ?? 'th match)\n"
            onlyFrontmost = "Chỉ khớp với cửa sổ trên cùng"
            options = (
                "Chương trình:",
                "Tên cửa sổ:\n",
                "Window Class:",
                "Child Name:",
                "Child Class:",
            )
            refresh_btn = "&Refresh"
            stopMacro = [
                "Dừng macro nếu đối tượng không tìm thấy",
                "Dừng macro nếu đối tượng được tìm thấy",
                "Không bao giờ dừng macro",
            ]
            testButton = "Kiểm tra"
            wait1 = "Đợi đến"
            wait2 = "giây để cửa sổ xuất hiện"
        class Maximize:
            name = "Phóng to"
            description = "Phóng to"
        class Minimize:
            name = "Thu nhỏ"
            description = "Thu nhỏ"
        class MoveTo:
            name = "Di chuyển đến điểm xác định"
            description = "Di chuyển đến điểm xác định"
            label = "Di chuyển cửa sổ đến %s"
            text1 = "Điểm X trên trục nằm ngang"
            text2 = "pixels"
            text3 = "Điểm Y trên trục thẳng đứng"
            text4 = "pixels"
        class Resize:
            name = "Đổi lại kích cỡ"
            description = "Đổi lại kích cỡ của cửa sổ về 1 kích cỡ xác định"
            label = "Đổi kích cỡ cửa sổ về %s, %s"
            text1 = "Đổi chiều rộng về"
            text2 = "pixels"
            text3 = "Đổi chiều cao về"
            text4 = "pixels"
        class Restore:
            name = "Phục hồi cửa sổ"
            description = "Phục hồi cửa sổ"
        class SendKeys:
            name = "Giả lập gõ phím"
            description = "<rst>\nAction này giả lập gõ phím để điều khiển các chương trình khác. Chỉ cần gõ kí tự bạn muốn vào ô sửa đổi.\n\nĐể giả lập phím đặc biệt, bạn phải để từ khóa của phím đó trong {}. Ví dụ nếu bạn muốn phím mũi tên lên, điền **{Up}**. Bạn có thể kết hợp nhiều phím bằng cách sử dụng kí tự + để gõ liền 1 lúc, ví dụ: **{Shift+Ctrl+F1}** or **{Ctrl+V}**."
            insertButton = "&Thêm"
            specialKeyTool = "Công cụ phím đặc biệt"
            textToType = "Phím gõ:"
            useAlternativeMethod = "Sửa dụng phương pháp khác để giả lập ấn phím"
            class Keys:
                backspace = "Backspace"
                context = "Context menu key"
                delete = "Delete"
                down = "Down"
                end = "End"
                enter = "Enter"
                escape = "Escape"
                home = "Home"
                insert = "Insert"
                left = "Left"
                num0 = "Numpad 0"
                num1 = "Numpad 1"
                num2 = "Numpad 2"
                num3 = "Numpad 3"
                num4 = "Numpad 4"
                num5 = "Numpad 5"
                num6 = "Numpad 6"
                num7 = "Numpad 7"
                num8 = "Numpad 8"
                num9 = "Numpad 9"
                numAdd = "Numpad +"
                numDecimal = "Numpad ."
                numDivide = "Numpad /"
                numMultiply = "Numpad *"
                numSubtract = "Numpad -"
                pageDown = "Page Down"
                pageUp = "Page Up"
                returnKey = "Return (Enter)"
                right = "Right"
                space = "Space"
                tabulator = "Tab"
                up = "Up"
                win = "Phím Windows "
        class SendMessage:
            name = "Gửi Message"
            description = "Sử dụng hàm Windows-API SendMessage để gửi message đến 1 cửa sổ. Có thể sử dụng PostMessage nếu muốn."
            text1 = "Sử dụng PostMessage thay thế SendMessage"
        class SetAlwaysOnTop:
            name = "Luôn hiện ở trên cùng (always on top)"
            description = "Thiết lập đặc tính Luôn hiện ở trên cùng (always on top) cho cửa sổ"
            actions = (
                "Xóa đặc tính Luôn hiện ở trên cùng (always on top)",
                "Thiết lập Luôn hiện ở trên cùng (always on top)",
                "Đảo trạng thái đặc tính Luôn hiện ở trên cùng (always on top)",
            )
            radioBox = "Chọn action:"
    class Mouse:
        name = "Chuột"
        description = "Cung cấp những Action để điều khiển con trỏ chuột và các Event giả lập chuột"
        class GoDirection:
            name = "Di Chuột về một hướng"
            description = "Di Chuột về một hướng nào đó "
            label = "Di Chuột về hướng %.2f°"
            text1 = "Di con trỏ Chuột về hướng"
            text2 = "độ. (0-360)"
        class LeftButton:
            name = "Nút trái chuột"
            description = "Nút trái chuột"
        class LeftDoubleClick:
            name = "Click đúp nút trái chuột"
            description = "Click đúp nút trái chuột"
        class MiddleButton:
            name = "Nút giữa chuột"
            description = "Nút giữa chuột"
        class MouseWheel:
            name = "Nút cuộn chuột"
            description = "Dùng nút cuộn chuột"
            label = "Bấm nút cuộn chuột %d click"
            text1 = "Bấm nút cuộn chuột"
            text2 = "Click. (Negative values turn down)"
        class MoveAbsolute:
            name = "Di chuyển chuột đến điểm tuyệt đối"
            description = "Di chuyển chuột đến điểm tuyệt đối"
            label = "Di chuột đến điểm x:%s, y:%s"
            text1 = "Điểm X trên trục nằm ngang:"
            text2 = "pixels"
            text3 = "Điểm Y trên trục thẳng đứng:"
            text4 = "pixels"
        class MoveRelative:
            name = "Di chuyển chuột đến điểm tương đối"
            description = "Di chuyển chuột đến điểm tương đối"
            label = "Thay đổi vị trí chuột tại x:%s, y:%s"
            text1 = "Thay đổi điểm X trên trục ngang"
            text2 = "pixels"
            text3 = "Thay đổi điểm X trên trục thẳng đứng"
            text4 = "pixels"
        class RightButton:
            name = "Nút phải chuột"
            description = "Nút phải chuột"
        class RightDoubleClick:
            name = "Click đúp nút phải chuột"
            description = "Click đúp nút phải chuột"
        class ToggleLeftButton:
            name = "Thay đổi nút trái chuột"
            description = "Thay đổi nút trái chuột"
    class BSPlayer:
        name = "BSPlayer"
        description = "Hỗ trợ chức năng điều khiển phần mềm BSPlayer"
    class Batto_IR:
        name = "Batto IR"
        description = "Plugin cho các dòng sản phẩm công nghệ IR của Batto."
    class Keyboard:
        name = "Bàn phím"
        description = "Plugin này tạo các Event ấn phím trên bàn phím (phím tắt - hotkey).\n\n**Chú ý:**Nếu một Event bàn phím được gắn vào một macro, Plugin này sẽ chặn phím bấm này, vì thế Windows hoặc những ứng dụng khác sẽ không nhận được phím này. Điều này là cần thiết vì những phím bấm sẽ được phép thay đổi, nếu không những phím cũ nếu dùng sẽ bị lặp và kích hoạt các action khác mà bạn muốn và thường thì đây không phải dự định của bạn.\n\nSự chặn phím bấm này chỉ xảy ra nếu 1 macro được thực hiện thành công với Event. Vì thế nếu macro hoặc bất kì nhánh mẹ của nó bị tắt, phím bấm vẫn có hiệu lực. "
