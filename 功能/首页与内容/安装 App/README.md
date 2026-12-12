# 安装 App

玩家在安装页把网站安装到手机主屏幕，之后从图标全屏打开游戏；推广渠道的安装链接带着渠道落到安装页，运营按渠道查看安装统计。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | 安装页 `/install`：推广渠道的 PWA 链接 `/install?ch={渠道 ID}`、安装 App 横幅的 **Install**（部分设备，见 R12）、电脑上扫码后在手机打开；站内没有其他入口 |
| 后台入口 | 没有专门的设置；网站名称、应用图标和描述在 **内容管理 > 网站管理**，见[网站信息](../网站信息/README.md)；PWA 链接和 **安装统计** 在 **推广渠道 > 推广渠道**，见[推广渠道](../../代理与推广/推广渠道/README.md) |
| 核对基线 | 2026-12-07；玩家端 feat/us-ui-dev@d72303c4；后台 main@4f3282ef；后端 main@7a0979b6。安装的广告回传（KAN-1367）于 2026-12-12 按玩家端 feat/kan-1367-install-report-session@0bdaefa7 核对 |

## 目标

- 玩家在 Android 手机和 iPhone 上把网站安装到主屏幕，之后从图标全屏打开游戏。
- 安装页按玩家的设备和浏览器给出走得通的安装方式：Android 一键安装或按浏览器菜单安装，iPhone 用 Safari 的分享菜单添加，内置浏览器先转到 Chrome 或 Safari，电脑和 iPad 扫码到手机上安装。
- 不想安装的玩家在安装页随时直接进入游戏。
- 推广渠道的安装链接带来的玩家，在浏览器和安装后的 App 中注册都归入这个渠道；运营按渠道和业务日查看打开、安装和选择网页玩的数量。

## 背景

玩家端是网站，没有上架应用商店的 App。安装指把网站添加到手机主屏幕：之后玩家点击图标，网站像 App 一样全屏打开。安装页 `/install` 介绍这个 App 并带玩家完成安装，版式仿照应用商店的详情页：Android 手机和电脑仿 Google Play，iPhone 仿 App Store。

推广渠道中网站类渠道的 PWA 链接指向安装页，首页的安装 App 横幅在部分设备上也会打开安装页。安装页用到的网站名称、应用图标和描述来自[网站信息](../网站信息/README.md)，安装 App 横幅的弹出规则见[通知与弹窗](../通知与弹窗/README.md)。

本文用到以下说法：

- 已安装的 App：从主屏幕图标打开的网站，全屏显示，没有浏览器的地址栏和标签页。
- 一键安装：浏览器提供的安装方式。玩家点击页面上的安装按钮后，浏览器弹出自己的安装框，玩家确认即安装。Android 上的 Chrome 和基于 Chrome 内核的浏览器支持；Samsung Internet（三星手机自带的浏览器）和 Firefox 不支持。安装页在 iPhone 上不使用一键安装。
- 内置浏览器：Facebook、Instagram 等 App 内打开网页的浏览器，不能安装。
- 套壳 App：合作方开发的、在 App 内显示本网站的手机 App。
- 转交：安装页让手机用 Chrome 或 Safari 打开同一个安装页，玩家在那里继续安装。
- 广告点击 ID：Facebook、TikTok 广告带到落地页地址中的点击标识，用于[广告回传](../../代理与推广/广告回传/README.md)。
- 安装页对没有账号的访客和已登录的玩家相同，下文统称玩家。

## 前提

- 运营已在 **内容管理 > 网站管理** 设置 **网站名称** 并上传 **应用图标**，见[网站信息](../网站信息/README.md) R8。没有应用图标时，玩家端不提供安装，安装页转到首页。
- 玩家使用 Android 手机、iPhone 或 iPod。电脑和 iPad 不能安装，只能扫码在手机上打开安装页。
- Android 上一键安装要求浏览器支持一键安装，不支持时玩家按浏览器菜单的步骤安装；iPhone 上玩家在 Safari 中用分享菜单添加到主屏幕。
- 玩家不需要账号就能使用安装页，安装页不创建游客账号。
- 安装统计要求安装链接带渠道 ID，渠道由运营在 **推广渠道 > 推广渠道** 创建，见[推广渠道](../../代理与推广/推广渠道/README.md)。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 打开安装页 | 作为运营，我想系统只在提供安装时显示安装页，并按设备显示版式，以便玩家只看到走得通的安装方式 | 必须 | 不提供安装时转到首页 |
| R2 | Android 和电脑的版式 | 作为玩家，我想在 Android 手机和电脑上看到像 Google Play 一样的应用介绍，以便了解要安装的 App | 必须 | 不显示评分和下载量 |
| R3 | iPhone 的版式 | 作为玩家，我想在 iPhone 上看到像 App Store 一样的应用介绍，以便了解要添加的 App | 必须 | 不显示评分和排行 |
| R4 | Android 一键安装 | 作为玩家，我想在 Android 浏览器中点一下就安装 App，以便少走步骤 | 必须 | 最多等浏览器 3 秒 |
| R5 | Android 内置浏览器转到 Chrome | 作为玩家，我想在 Facebook 等 App 内点击安装后转到 Chrome 继续，以便完成安装 | 应该 | Chrome 中先确认再安装 |
| R6 | Android 手动安装步骤 | 作为玩家，我想在浏览器不能一键安装时看到菜单中的操作步骤，以便自己完成安装 | 应该 | Samsung Internet 有单独的步骤 |
| R7 | Android 安装中和已安装 | 作为玩家，我想看到安装进度，并在安装后直接打开 App，以便确认安装成功 | 应该 | iPhone 不能判断是否已安装 |
| R8 | iPhone 添加到主屏幕引导 | 作为玩家，我想在 iPhone 上看到添加到主屏幕的步骤，以便在 Safari 中完成添加 | 必须 | 第 1 步按 Safari 版本区分 |
| R9 | iPhone 内置浏览器转到 Safari | 作为玩家，我想在 iPhone 的内置浏览器中看到转到 Safari 的方法，以便继续添加到主屏幕 | 应该 | 打开即弹出提示 |
| R10 | 电脑和 iPad 的二维码 | 作为玩家，我想在电脑上扫码用手机打开安装页，以便在手机上安装 | 可以 | 电脑和 iPad 不能安装 |
| R11 | 在浏览器中玩 | 作为玩家，我想不安装也能直接进入游戏，以便马上开始玩 | 应该 | 带渠道 ID 进入首页 |
| R12 | 安装 App 横幅的安装流程 | 作为玩家，我想点击安装 App 横幅后直接进入适合我设备的安装方式，以便快速安装 | 应该 | 横幅的显示条件见通知与弹窗 |
| R13 | 安装后的 App | 作为玩家，我想安装后的 App 显示本站的名称和图标并全屏打开游戏，以便像 App 一样使用 | 必须 | 从首页打开 |
| R14 | 渠道识别 | 作为运营，我想安装页和安装后的 App 保留渠道信息，以便玩家注册后归入推广渠道 | 必须 | 安装页不检查渠道状态 |
| R15 | 安装统计 | 作为运营，我想系统按渠道统计安装页的打开、安装和选择网页玩，以便评估渠道效果 | 应该 | 按业务日去重 |

### R1 打开安装页

玩家端提供安装时，玩家打开 `/install` 看到安装页；不提供安装，或页面在已安装的 App、套壳 App 中打开时，系统把玩家转到首页。

打开安装页时，系统按以下顺序处理：

1. 系统读取网站信息。网站名称或应用图标没有设置，或读取失败时，玩家端不提供安装，系统直接把玩家转到首页 `/`，地址中的参数全部保留（包括渠道 ID）。
2. 系统按玩家浏览器的标识判断设备，显示这类设备的版式（见下表），页面一出现就是这个版式。
3. 页面在已安装的 App 中打开（从主屏幕图标打开），或在套壳 App 中打开时，玩家端随即把页面换成首页，地址只保留渠道 ID 和广告点击 ID，不计入安装统计（R15）。
4. 其他情况下，玩家端计一次打开安装页（R15）。

设备按以下规则判断：

| 设备 | 判断条件 | 版式和安装方式 |
| --- | --- | --- |
| Android | 浏览器标识含“Android”，不区分大小写 | Google Play 样式（R2）；一键安装（R4）、转到 Chrome（R5）或手动步骤（R6） |
| iPhone、iPod | 浏览器标识含“iPhone”或“iPod” | App Store 样式（R3）；添加到主屏幕引导（R8）或转到 Safari（R9） |
| 电脑、iPad | 以上都不是；iPad 不论浏览器以哪种模式访问都归为这一类 | Google Play 样式，显示二维码（R10） |

内置浏览器按以下规则判断：

- Android：Facebook 或 Instagram 的内置浏览器，以及其他 App 内嵌的网页（浏览器标识带内嵌网页的标记）。
- iPhone：Facebook 或 Instagram 的内置浏览器，以及浏览器标识中没有 Safari 标记的浏览器。
- Samsung Internet 单独识别：它不支持一键安装，菜单在屏幕右下角（R6）。

页面规则如下：

- 安装页不使用玩家端的主布局：没有页头、侧边栏、底部导航栏、网站页脚和客服入口。通知弹窗、活动弹窗和安装 App 横幅都不在安装页出现，见[通知与弹窗](../通知与弹窗/README.md) R14。
- 安装页为白色背景，内容区最宽 480 像素并居中，内容超出屏幕时在页面内滚动。手机上浏览器地址栏的颜色，以及 Safari 状态栏下方和工具栏后面的区域，也为白色。
- 安装页不创建游客账号：没有账号的访客保持没有账号，进入游戏后才按[注册与登录](../../账号/注册与登录/README.md)获得游客账号；已登录的玩家打开安装页，登录状态不变。
- 浏览器标签页的标题和链接预览与其他页面相同，见[网站信息](../网站信息/README.md) R7。
- 广告回传的测试链接打开的是测试页，不是安装页，见[广告回传](../../代理与推广/广告回传/README.md)。

### R2 Android 和电脑的版式

Android 手机和电脑上，安装页按 Google Play 应用详情页的样式展示 App。

页面从上到下依次为：

| 区块 | 内容 |
| --- | --- |
| 页头 | 应用图标（74 像素，圆角）、网站名称和当前访问的主域名（绿色）；Android 上域名下方再加一行说明，见下文 |
| 信息行 | 3 项，竖线分隔：“18+”标识和“Rated for 18+”；“Free”和“To install”；全屏图标和“Full screen”。信息行不显示评分、评论数和下载量 |
| 操作区 | Android 上为 **Install**（R4 至 R7）；电脑上为二维码（R10） |
| 进入游戏的链接 | 地球图标和“Play in browser”；Android 上 App 已安装时为“Continue in browser”（R11） |
| 截图 | 见下文 |
| 应用介绍 | 标题“About this app”，下方为描述和安装的好处，见下文 |
| 页脚 | 见下文 |

页头的主域名为当前访问的域名，去掉开头的 `www.` 和端口；访问的地址不是有效的域名时不显示。

Android 上页头说明行的内容如下，电脑上没有这一行：

- 普通浏览器：“Free. Installs straight from your browser.”
- 内置浏览器：“Free. The install continues in Chrome.”
- App 已安装：“Installed”

截图规则如下，iPhone 的版式也使用：

- 3 张固定的玩家端手机截图，依次为首页、老虎机大厅和 Promotions 页，并排显示；屏幕放不下时左右滑动。Android 和电脑上高 224 像素，iPhone 上高 384 像素。
- 截图是固定图片，图中的 Logo、余额、中奖记录、活动横幅和奖金文字不随网站信息、玩家数据和活动配置变化。
- 读屏文字依次为“{name} home screen”“{name} slots lobby”“{name} promotions”，`{name}` 为网站名称。

应用介绍规则如下，iPhone 的版式也使用：

- 先显示网站信息中当前语言的 **描述**。当前语言没有标题和描述时（见[网站信息](../网站信息/README.md) R10），不显示这一段。
- 然后是 3 条安装的好处，每条有图标、标题和说明，`{name}` 为网站名称：

| 标题 | 说明 |
| --- | --- |
| “One tap to play” | “Open {name} straight from your home screen.” |
| “Full screen” | “No address bar or tabs in the way.” |
| “Always up to date” | “No updates to download. You always get the latest version.” |

页脚规则如下，iPhone 的版式也使用：

- 文字“18+ only. Please play responsibly.”。
- 链接“Terms of Service”和“Privacy Policy”，在新的浏览器标签页中打开条款与条件页和隐私政策页，见[站点导航与法律页面](../站点导航与法律页面/README.md)。
- 页面内容较少时，页脚位于屏幕底部。

### R3 iPhone 的版式

iPhone 和 iPod 上，安装页按 App Store 应用详情页的样式展示 App。

页面从上到下依次为：

| 区块 | 内容 |
| --- | --- |
| 顶栏 | 右侧为蓝色链接“Play in browser”（R11） |
| 页头 | 左侧为应用图标（118 像素，圆角，细边框）；右侧依次为网站名称、当前访问的主域名（灰色，规则同 R2），以及蓝色圆角按钮 **Get** 和它旁边的说明“Three quick taps. We’ll show you how.”（R8、R9） |
| 信息行 | 3 项，竖线分隔，见下表；信息行不显示评分和排行 |
| 预览 | 标题“Preview”和 3 张截图（同 R2） |
| 应用介绍 | 分隔线之后为描述和 3 条好处（同 R2），没有标题 |
| 信息表 | 分隔线之后为标题“Information”和下表 |
| 页脚 | 同 R2 |

信息行的内容如下，标题以大写字母显示：

| 标题 | 中间 | 下方 |
| --- | --- | --- |
| “Age” | “18+” | “Years Old” |
| “Developer” | 人像图标 | 网站名称，过长时截断 |
| “Language” | “EN” | “English” |

信息表的内容如下：

| 行 | 内容 |
| --- | --- |
| “Website” | 当前访问的主域名；没有域名时不显示这一行 |
| “Compatibility” | “iPhone” |
| “Age Rating” | “18+” |
| “Price” | “Free” |

### R4 Android 一键安装

在支持一键安装的 Android 浏览器中，玩家点击 **Install**，浏览器弹出自己的安装框，玩家确认后开始安装 App。

规则如下：

- 浏览器读取并检查网站的安装信息和图标后，向页面提供安装机会；App 已安装时浏览器不提供。
- 玩家端所有页面都接住这次机会，不显示浏览器自带的安装提示条；安装只由安装页的 **Install** 和安装 App 横幅（R12）发起。玩家仍能通过浏览器菜单安装（R6）。

玩家点击 **Install** 后，按以下规则处理：

1. 浏览器已提供安装机会时，立即弹出浏览器的安装框；安装框显示期间 **Install** 显示转圈，不可点击。
2. 浏览器还没提供时，**Install** 显示转圈并最多等待 3 秒：期间浏览器提供了，就弹出安装框；3 秒后仍没有，弹出手动安装步骤（R6）。
3. 玩家在安装框中确认后，页面显示安装中（R7）。
4. 玩家取消或关闭安装框，或浏览器没有弹出安装框时，页面恢复原样，玩家能再次点击 **Install**。
5. 浏览器不支持一键安装时（例如 Samsung Internet、Firefox），点击 **Install** 直接弹出手动安装步骤（R6）。

### R5 Android 内置浏览器转到 Chrome

在 Android 的内置浏览器中，玩家点击 **Install** 后，安装页转到 Chrome 打开，玩家在 Chrome 中确认安装。

1. 内置浏览器中，页头说明为“Free. The install continues in Chrome.”。
2. 玩家点击 **Install**，按钮显示转圈，玩家端让手机用 Chrome 打开同一个安装页，地址中的参数全部保留，并加上转交标记。
3. 约 2.5 秒内页面转到后台（Chrome 已接手）时，内置浏览器中的页面恢复原样；2.5 秒后页面仍在前台（没有 App 接手）时，弹出手动安装步骤（R6）。
4. Chrome 打开带转交标记的安装页时，从底部弹出确认层。Chrome 只在玩家点击它自己的页面后才安装，所以玩家要在 Chrome 中再确认一次：
   - 确认层显示应用图标、标题“Almost there”、说明“Tap Install to add {name} to your home screen.”、**Install** 和链接“Not now, play in browser”，`{name}` 为网站名称。
   - 玩家点击 **Install**，按 R4 弹出安装框。
   - 玩家点击“Not now, play in browser”，进入首页（R11）。
   - 玩家下滑确认层、点击确认层外部或按 Esc 键时，确认层关闭，页面恢复原样。
   - App 已安装时，页面改为显示已安装（R7）。
5. 带转交标记的安装页在不支持一键安装的浏览器或内置浏览器中打开时（例如转到 Chrome 没有成功，见 R12），直接弹出手动安装步骤，不弹出确认层。

### R6 Android 手动安装步骤

浏览器不能一键安装时，安装页从底部弹出手动安装步骤，玩家通过浏览器菜单自己安装。

手动安装步骤在以下情况弹出：

- 浏览器不支持一键安装，玩家点击 **Install**，或打开带转交标记的安装页。
- 玩家点击 **Install** 后 3 秒内浏览器没有提供安装机会（R4）。
- 内置浏览器转到 Chrome 没有成功（R5），或内置浏览器打开了带转交标记的安装页。

步骤的标题为“Install from your browser menu”，下面是 3 个编号步骤、按钮 **Got it** 和链接“Play in browser”。步骤按浏览器区分：

| 步骤 | Samsung Internet 以外的浏览器 | Samsung Internet |
| --- | --- | --- |
| 1 | “Tap {menu} at the top right of your browser”，`{menu}` 为竖排三点图标 | “Tap {menu} at the bottom right of your browser”，`{menu}` 为三横线图标 |
| 2 | “Tap **Add to Home screen** or **Install app**” | “Tap **Add page to**, then **Home screen**” |
| 3 | “Tap **Install** to confirm” | “Tap **Add** to confirm” |

步骤中加粗的文字是浏览器菜单中的选项名称。

关闭规则如下：

- 玩家点击 **Got it**、下滑步骤、点击步骤外部或按 Esc 键时，步骤关闭，页面恢复原样；玩家再次点击 **Install** 时重新按 R4、R5 处理。
- 玩家点击“Play in browser”，进入首页（R11）。
- 玩家按步骤安装后，浏览器在安装页打开期间报告安装完成时，页面显示已安装（R7）。

### R7 Android 安装中和已安装

玩家确认安装后，安装页显示安装进度；浏览器报告安装完成后，安装页显示已安装并提供 **Open**。

安装中的界面如下：

- 页头的应用图标缩小，外面是一圈转动的绿色圆环。
- **Install** 的位置显示灰色的“Installing…”，下方为“Adding {name} to your home screen. Keep this page open.”，`{name}` 为网站名称。

已安装的界面如下：

- 页头图标右下角显示绿色的对勾标记，页头说明为“Installed”。
- 操作区为 **Open** 和“Find the {name} icon on your home screen or in your app list.”；进入游戏的链接为“Continue in browser”。
- 玩家点击 **Open**，玩家端让手机打开已安装的 App（打开页面见 R13）。约 2.5 秒后页面仍在前台时，页面提示“Couldn’t open {name} from here. Tap its icon on your home screen.”。手机上没有这个 App 时，浏览器自己打开首页。

安装页按以下规则判断 App 是否已安装：

- 浏览器在安装页打开期间报告安装完成时，页面显示已安装，这个浏览器记住已安装，系统计 1 次安装（R15）。
- 打开安装页时，符合以下任一条件也显示已安装：
  - Chrome 找到从同一个安装链接（渠道 ID 和广告点击 ID 都相同）安装的 App。
  - 这个浏览器记得之前在安装页或通过安装 App 横幅（R12）安装过。
- 浏览器之后向页面提供安装机会，说明 App 已不在手机上：页面忘掉记住的安装，改回未安装的样子。
- 其他情况按未安装显示，例如换了浏览器或清除了浏览器数据。
- iPhone 不能判断 App 是否已安装，安装页始终显示 **Get**。

### R8 iPhone 添加到主屏幕引导

在 iPhone 的 Safari 中，玩家点击 **Get** 后，安装页从底部弹出添加到主屏幕的步骤，玩家在 Safari 中完成添加。

规则如下：

- 打开带转交标记的安装页（从安装 App 横幅或内置浏览器转来，见 R9、R12）时，引导自动弹出。
- 引导顶部为应用图标和标题“Add {name} to your Home Screen”，然后是 3 个编号步骤和按钮 **Got it**，最下方为“Safari’s toolbar is just below”和指向下方工具栏的箭头。
- 玩家点击 **Got it**、下滑引导、点击引导外部或按 Esc 键时，引导关闭；再次点击 **Get** 重新弹出。
- Safari 不告诉页面是否添加成功：安装页始终显示 **Get**；App 第一次从主屏幕打开时计 1 次安装（R15）。

第 1 步按 Safari 的版本区分，Safari 的版本与 iOS 版本相同：

| Safari 版本 | 第 1 步 |
| --- | --- |
| 26 及以上 | “Tap {more} in Safari’s toolbar, then {share} **Share**” |
| 26 以下 | “Tap {share} **Share** in Safari’s toolbar” |
| 无法判断 | “Tap {share} **Share** in Safari’s toolbar”，下方另起一行“On newer iOS, tap the ••• button first.” |

第 2 步为“Scroll down and tap {add} **Add to Home Screen**”，第 3 步为“Tap **Add** in the top right corner”。`{more}` 为三点图标，`{share}` 为分享图标，`{add}` 为方框加号图标；加粗的文字是 Safari 中的选项名称。

### R9 iPhone 内置浏览器转到 Safari

在 iPhone 的内置浏览器中，安装页一打开就从底部弹出转到 Safari 的提示，因为内置浏览器不能添加到主屏幕。

规则如下：

- 提示的标题为“Open in Safari to continue”，说明为“This in-app browser can’t add apps to your Home Screen.”，按钮为 **Open in Safari**；下方为“Didn’t open? Do it by hand:”和 2 个编号步骤“Tap {more} at the top right”“Tap **Open in external browser**”；最下方为链接“Play here instead”。
- 玩家点击 **Open in Safari**，玩家端让手机用 Safari 打开同一个安装页，并加上转交标记；Safari 打开后自动弹出添加到主屏幕引导（R8）。
- 玩家点击“Play here instead”，在当前浏览器进入首页（R11）。
- 玩家下滑提示、点击提示外部或按 Esc 键时，提示关闭；点击 **Get** 重新弹出。

### R10 电脑和 iPad 的二维码

在电脑和 iPad 上，安装页的操作区显示二维码，玩家用手机扫码后在手机上打开同一个安装页安装。

规则如下：

- 二维码的内容为当前安装页的完整地址，包括渠道 ID 等全部参数。
- 二维码旁为标题“Get {name} on your phone”、说明“Scan the code with your phone camera, then follow the steps to install the app.”和“Rather stay on this computer?”，下方为“Play in browser”（R11），`{name}` 为网站名称。
- 二维码的读屏文字为“QR code for this page’s link”。
- 电脑和 iPad 上没有页头说明行，也不弹出任何安装步骤。

### R11 在浏览器中玩

安装页的每种状态都提供不安装、直接进入游戏的链接，链接打开首页 `/`，并带上安装页地址中的渠道 ID 和广告点击 ID。

| 位置 | 文字 |
| --- | --- |
| Android 和电脑：操作区下方 | “Play in browser”；Android 上已安装时为“Continue in browser” |
| iPhone：顶栏右侧 | “Play in browser” |
| Android 确认层（R5） | “Not now, play in browser” |
| Android 手动安装步骤（R6） | “Play in browser” |
| iPhone 转到 Safari 的提示（R9） | “Play here instead” |

规则如下：

- 链接在当前浏览器中打开首页；安装页地址中的其他参数不带过去。
- 点击链接计入选择网页玩人数（R15）。
- 进入首页后，没有账号的访客按[注册与登录](../../账号/注册与登录/README.md)获得游客账号。

### R12 安装 App 横幅的安装流程

玩家点击安装 App 横幅的 **Install** 后，横幅关闭，系统按设备和浏览器选择安装方式。横幅的显示条件见[通知与弹窗](../通知与弹窗/README.md) R19。

| 设备和浏览器 | 点击 **Install** 后 |
| --- | --- |
| Android 上已提供安装机会的浏览器（R4） | 直接弹出浏览器的安装框，不打开安装页；玩家确认后，这个浏览器记住已安装（R7） |
| Android 内置浏览器；Samsung Internet 以外不支持一键安装的 Android 浏览器，例如 Firefox | 让手机用 Chrome 打开安装页，Chrome 中弹出确认层（R5）；约 2.5 秒后页面仍在前台时，在当前浏览器打开安装页，直接弹出手动安装步骤（R6） |
| Samsung Internet | 在当前浏览器打开安装页，直接弹出 Samsung Internet 的手动安装步骤（R6） |
| iPhone 上按 Safari 处理的浏览器（R1） | 在当前浏览器打开安装页，自动弹出添加到主屏幕引导（R8） |
| iPhone 内置浏览器 | 让手机用 Safari 打开安装页，自动弹出添加到主屏幕引导；约 2.5 秒后页面仍在前台时，在当前浏览器打开安装页，弹出转到 Safari 的提示（R9） |

规则如下：

- 横幅打开的安装页带着这个浏览器保存的渠道 ID 和广告点击 ID（来自玩家此前打开的推广链接），并带有转交标记和来自横幅的标记。
- 来自横幅的安装页不计入打开安装页人数和选择网页玩人数，Android 上的安装也不计入；iPhone 的情况见 R15。
- Samsung Internet 不转到 Chrome：在 Samsung Internet 中添加到主屏幕的 App 与浏览器共用数据，玩家打开 App 后仍是原来的账号；转到 Chrome 会按第一次访问处理。

### R13 安装后的 App

玩家端提供安装时（R1），所有页面都带安装信息，浏览器按以下设置把网站安装为 App。

| 项目 | 设置 |
| --- | --- |
| App 名称 | 网站名称 |
| 图标 | **应用图标**（512×512 像素的 PNG）。Android 按系统的图标形状裁切，所以后台要求主体四周留边，见[网站信息](../网站信息/README.md) R1；iPhone 添加到主屏幕时也用这张图 |
| 打开方式 | 全屏，不显示浏览器的地址栏和标签页 |
| 打开页面 | 首页 `/`，不是安装页。从安装页安装时，带安装页地址中的渠道 ID 和广告点击 ID；从其他页面安装时不带 |
| 启动背景色和主题色 | #001829，与玩家端手机页面的底色相同 |

规则如下：

- 同一域名下只有一个 App：不论从哪个页面、哪个安装链接安装，都是同一个 App。
- iPhone 上，玩家在任何页面用 Safari 的分享菜单都能添加到主屏幕，图标都是 **应用图标**；只有从安装页添加的 App 带渠道 ID。
- 运营修改网站名称或应用图标后，之后的安装使用新的名称和图标，生效时间见[网站信息](../网站信息/README.md) R4。
- 不提供安装时，页面不带安装信息。
- 在已安装的 App 中，打开安装页的链接直接进入首页（R1），安装 App 横幅不出现（[通知与弹窗](../通知与弹窗/README.md) R19）。
- Android 上 App 与安装它的浏览器共用浏览器数据。iPhone 上 App 不与 Safari 共用浏览器数据，App 只能从打开页面知道玩家来自哪个渠道。

### R14 渠道识别

安装页按地址中的渠道 ID 识别推广渠道，并把渠道 ID 带到首页和安装后的 App，玩家之后注册时归入这个渠道。

规则如下：

- 推广渠道中网站类渠道的 PWA 链接为 `https://{域名}/install?ch={渠道 ID}`，链接的生成见[推广渠道](../../代理与推广/推广渠道/README.md)。
- 玩家打开安装页时，这个浏览器记住地址中的渠道 ID 和广告点击 ID，之后在这个浏览器中获得游客账号或注册时使用，归属规则见[推广渠道](../../代理与推广/推广渠道/README.md)和[注册与登录](../../账号/注册与登录/README.md)。
- 以下去处都带着渠道 ID 和广告点击 ID：进入游戏的链接（R11）、从安装页安装的 App 的打开页面（R13）、安装页在已安装的 App 或套壳 App 中转去的首页（R1）。不提供安装时转去的首页带着原地址的全部参数（R1）。
- 安装页不检查渠道是否存在或已停用，任何渠道 ID 都照常显示安装页。
- 地址没有渠道 ID 时，安装页照常使用，不计入任何渠道的安装统计。
- 渠道开启广告回传时，安装页和其他页面一样加载渠道的广告像素，见[广告回传](../../代理与推广/广告回传/README.md)。

### R15 安装统计

系统按渠道和业务日（美东时间）统计安装页的打开、安装和选择网页玩，运营在 **推广渠道 > 推广渠道** 中渠道的 **安装统计** 查看，见[推广渠道](../../代理与推广/推广渠道/README.md)。

| 统计项 | 计入时机 | 去重 |
| --- | --- | --- |
| “打开安装页人数” | 安装页在浏览器中打开；转到首页的情况不计入（R1） | 同一浏览器、同一渠道每个业务日只计 1 次 |
| “安装成功数” | Android：浏览器在安装页打开期间报告安装完成（R7）。iPhone：打开页面带渠道 ID 的 App 第一次从主屏幕打开 | 每次安装计 1 次；iPhone 上每个主屏幕图标只计 1 次 |
| “选择网页玩人数” | 玩家点击进入游戏的链接（R11） | 同打开安装页人数 |

规则如下：

- 统计计入安装页地址中的渠道。地址没有渠道 ID 或渠道 ID 不存在时，都不计入；渠道已停用时照常计入。
- 安装页由安装 App 横幅打开时，打开安装页人数和选择网页玩人数不计入，Android 上的安装也不计入；iPhone 上从这样的安装页添加的 App 带着渠道 ID，第一次打开时仍计入安装成功数。
- 同一浏览器按浏览器中保存的设备标识判断：换浏览器或清除浏览器数据后算作新的浏览器。玩家从内置浏览器转到 Chrome 或 Safari 后，两个浏览器各计 1 次打开安装页人数。浏览器不能保存数据时，打开和选择网页玩不计入。
- iPhone 上，App 第一次打开时没有报上去的，下次从图标打开时再报；玩家把 App 多次添加到主屏幕时，每个图标各计 1 次。套壳 App 不计入。
- 系统按事件发生时的业务日计入。
- 计入安装成功数的安装，玩家端同时在浏览器中记下，等玩家登录后按[广告回传](../../代理与推广/广告回传/README.md) R2 回传给广告平台。
- 上报失败不影响玩家使用，页面不提示。
- 按 IP 计算的上报次数有上限，超出后不计入。

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 安装页 `/install`（Android 和电脑） | 推广渠道的 PWA 链接；安装 App 横幅（R12）；Chrome 接手内置浏览器的转交（R5）；电脑上扫码后在手机打开；直接打开链接 | Google Play 样式的应用详情（R2） |
| 安装页 `/install`（iPhone） | 推广渠道的 PWA 链接；安装 App 横幅（R12）；Safari 接手内置浏览器的转交（R9）；直接打开链接 | App Store 样式的应用详情（R3） |
| 浏览器的安装框 | Android 上点击 **Install**（R4）、确认层的 **Install**（R5）、安装 App 横幅的 **Install**（R12） | 浏览器自己的界面 |
| 确认层 | Chrome 打开带转交标记的安装页 | “Almost there”和 **Install**（R5） |
| 手动安装步骤 | 浏览器不能一键安装时 | 浏览器菜单中的 3 个步骤（R6） |
| 添加到主屏幕引导 | iPhone 上点击 **Get**；打开带转交标记的安装页 | Safari 中的 3 个步骤（R8） |
| 转到 Safari 的提示 | iPhone 内置浏览器打开安装页；点击 **Get** | **Open in Safari** 和手动步骤（R9） |
| 首页 `/` | 进入游戏的链接（R11）；已安装的 App（R13）；不提供安装时（R1） | 带渠道 ID 和广告点击 ID |
| 条款与条件页、隐私政策页 | 页脚的“Terms of Service”“Privacy Policy” | 在新的浏览器标签页打开，见[站点导航与法律页面](../站点导航与法律页面/README.md) |
| 安装统计 | **推广渠道 > 推广渠道** 中渠道的 **安装统计** | 见[推广渠道](../../代理与推广/推广渠道/README.md) |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 不提供安装 | 网站名称或应用图标没有设置，或读取网站信息失败 | 直接转到首页，地址中的参数保留 |
| 在已安装的 App 或套壳 App 中 | 从主屏幕图标或套壳 App 打开安装页 | 页面换成首页 |
| 未安装（Android） | 打开安装页，App 未安装 | 页头说明“Free. Installs straight from your browser.”和 **Install** |
| 等待浏览器（Android） | 点击 **Install** 后等待浏览器提供安装机会、浏览器的安装框显示中，或内置浏览器正在转到 Chrome | **Install** 显示转圈，不可点击 |
| 安装中（Android） | 玩家在安装框中确认 | 图标外有转动的圆环，显示“Installing…” |
| 已安装（Android） | 浏览器报告安装完成，或打开时判断为已安装（R7） | 图标带对勾，“Installed”，**Open** 和“Continue in browser” |
| 不能一键安装（Android） | 见 R6 | 弹出手动安装步骤 |
| 内置浏览器（Android） | 在 Facebook、Instagram 等 App 内打开 | 页头说明“Free. The install continues in Chrome.” |
| 转交到 Chrome（Android） | Chrome 打开带转交标记的安装页 | 弹出确认层 |
| Safari（iPhone） | 打开安装页 | **Get**；点击后弹出引导 |
| 转交到 Safari（iPhone） | 打开带转交标记的安装页 | 自动弹出引导 |
| 内置浏览器（iPhone） | 在内置浏览器中打开 | 自动弹出转到 Safari 的提示 |
| 电脑和 iPad | 设备不是 Android 手机、iPhone 或 iPod | 显示二维码，不能安装 |
| 没有描述 | 当前语言没有标题和描述 | 应用介绍只显示 3 条好处 |
| 没有域名 | 访问的地址不是有效的域名 | 页头不显示域名；iPhone 的信息表不显示“Website”行 |
| 打开 App 失败（Android） | 点击 **Open** 约 2.5 秒后页面仍在前台 | 提示“Couldn’t open {name} from here. Tap its icon on your home screen.” |

### 文案

`{name}` 为网站名称；`{menu}`、`{more}`、`{share}`、`{add}` 为图标，见 R6、R8；文案中加粗的部分在界面上加粗显示。

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| Android 页头说明 | “Free. Installs straight from your browser.” | Android 普通浏览器，App 未安装 |
| Android 页头说明 | “Free. The install continues in Chrome.” | Android 内置浏览器 |
| Android 页头说明 | “Installed” | App 已安装 |
| 信息行（Android 和电脑） | “18+”“Rated for 18+” | 始终 |
| 信息行（Android 和电脑） | “Free”“To install” | 始终 |
| 信息行（Android 和电脑） | “Full screen” | 始终，上方为全屏图标 |
| Android 操作按钮 | “Install” | App 未安装 |
| Android 安装中 | “Installing…” | 玩家确认安装后 |
| Android 安装中说明 | “Adding {name} to your home screen. Keep this page open.” | 玩家确认安装后 |
| Android 已安装按钮 | “Open” | App 已安装 |
| Android 已安装说明 | “Find the {name} icon on your home screen or in your app list.” | App 已安装 |
| Android 打开失败提示 | “Couldn’t open {name} from here. Tap its icon on your home screen.” | 点击 **Open** 后 App 没有打开 |
| 进入游戏的链接 | “Play in browser” | Android 未安装、电脑、iPhone 顶栏、手动安装步骤 |
| 进入游戏的链接 | “Continue in browser” | Android 已安装 |
| 应用介绍标题 | “About this app” | Android 和电脑 |
| 好处 1 | “One tap to play”“Open {name} straight from your home screen.” | 始终 |
| 好处 2 | “Full screen”“No address bar or tabs in the way.” | 始终 |
| 好处 3 | “Always up to date”“No updates to download. You always get the latest version.” | 始终 |
| 截图读屏文字 | “{name} home screen”“{name} slots lobby”“{name} promotions” | 始终 |
| 页脚 | “18+ only. Please play responsibly.” | 始终 |
| 页脚链接 | “Terms of Service”“Privacy Policy” | 始终 |
| 确认层标题 | “Almost there” | Chrome 打开带转交标记的安装页 |
| 确认层说明 | “Tap Install to add {name} to your home screen.” | 同上 |
| 确认层按钮 | “Install” | 同上 |
| 确认层链接 | “Not now, play in browser” | 同上 |
| 手动安装步骤标题 | “Install from your browser menu” | 手动安装步骤 |
| 手动安装第 1 步 | “Tap {menu} at the top right of your browser” | Samsung Internet 以外的浏览器 |
| 手动安装第 2 步 | “Tap **Add to Home screen** or **Install app**” | Samsung Internet 以外的浏览器 |
| 手动安装第 3 步 | “Tap **Install** to confirm” | Samsung Internet 以外的浏览器 |
| 手动安装第 1 步 | “Tap {menu} at the bottom right of your browser” | Samsung Internet |
| 手动安装第 2 步 | “Tap **Add page to**, then **Home screen**” | Samsung Internet |
| 手动安装第 3 步 | “Tap **Add** to confirm” | Samsung Internet |
| 步骤关闭按钮 | “Got it” | 手动安装步骤、添加到主屏幕引导 |
| 二维码标题 | “Get {name} on your phone” | 电脑和 iPad |
| 二维码说明 | “Scan the code with your phone camera, then follow the steps to install the app.” | 电脑和 iPad |
| 二维码下方 | “Rather stay on this computer?” | 电脑和 iPad |
| 二维码读屏文字 | “QR code for this page’s link” | 电脑和 iPad |
| iPhone 页头按钮 | “Get” | 始终 |
| iPhone 页头说明 | “Three quick taps. We’ll show you how.” | 始终 |
| iPhone 信息行 | “Age”“18+”“Years Old” | 始终 |
| iPhone 信息行 | “Developer”和网站名称 | 始终 |
| iPhone 信息行 | “Language”“EN”“English” | 始终 |
| iPhone 截图标题 | “Preview” | 始终 |
| iPhone 信息表标题 | “Information” | 始终 |
| iPhone 信息表 | “Website”“Compatibility”“iPhone”“Age Rating”“Price”“Free” | “Website”行只在有域名时显示 |
| 引导标题 | “Add {name} to your Home Screen” | 添加到主屏幕引导 |
| 引导第 1 步 | “Tap {more} in Safari’s toolbar, then {share} **Share**” | Safari 26 及以上 |
| 引导第 1 步 | “Tap {share} **Share** in Safari’s toolbar” | Safari 26 以下，或无法判断版本 |
| 引导第 1 步补充 | “On newer iOS, tap the ••• button first.” | 无法判断 Safari 版本 |
| 引导第 2 步 | “Scroll down and tap {add} **Add to Home Screen**” | 添加到主屏幕引导 |
| 引导第 3 步 | “Tap **Add** in the top right corner” | 添加到主屏幕引导 |
| 引导底部 | “Safari’s toolbar is just below” | 添加到主屏幕引导 |
| 转到 Safari 的提示标题 | “Open in Safari to continue” | iPhone 内置浏览器 |
| 转到 Safari 的提示说明 | “This in-app browser can’t add apps to your Home Screen.” | iPhone 内置浏览器 |
| 转到 Safari 的提示按钮 | “Open in Safari” | iPhone 内置浏览器 |
| 手动步骤引导语 | “Didn’t open? Do it by hand:” | iPhone 内置浏览器 |
| 手动步骤第 1 步 | “Tap {more} at the top right” | iPhone 内置浏览器 |
| 手动步骤第 2 步 | “Tap **Open in external browser**” | iPhone 内置浏览器 |
| 转到 Safari 的提示链接 | “Play here instead” | iPhone 内置浏览器 |

### 流程

```mermaid
flowchart TD
  open["打开 /install"] --> installable{"提供安装"}
  installable -- 否 --> home["转到首页"]
  installable -- 是 --> standalone{"在已安装的 App 或套壳 App 中"}
  standalone -- 是 --> home
  standalone -- 否 --> device{"设备"}
  device -- 电脑或 iPad --> qr["二维码 R10"]
  device -- Android --> androidInApp{"内置浏览器"}
  androidInApp -- 是 --> chrome["点击 Install 转到 Chrome R5"]
  chrome -- Chrome 接手 --> confirm["Chrome 中弹出确认层"]
  chrome -- 没有接手 --> manual["手动安装步骤 R6"]
  confirm -- Install --> prompt
  androidInApp -- 否 --> supported{"支持一键安装"}
  supported -- 否 --> manual
  supported -- 是 --> prompt["点击 Install 弹出安装框 R4"]
  prompt -- 3 秒内没有安装机会 --> manual
  prompt -- 确认 --> installed["安装中，然后已安装 R7"]
  device -- iPhone --> iosInApp{"内置浏览器"}
  iosInApp -- 是 --> safari["转到 Safari 的提示 R9"]
  safari -- Open in Safari --> guide
  iosInApp -- 否 --> guide["点击 Get 弹出引导 R8"]
```

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 来自安装 App 横幅的安装页不计入打开安装页人数和选择网页玩人数，Android 上从横幅发起的安装也不计入；iPhone 上玩家从这样的安装页添加到主屏幕后，App 第一次打开时仍按这个浏览器保存的渠道计入安装成功数。两种设备的统计口径不一致 | 未决定 |
| 安装页不检查渠道状态：渠道停用后，它的安装页照常显示并计入安装统计。从这个渠道安装的 App 每次打开都带着这个渠道 ID，而系统拒绝用停用的渠道创建游客账号和注册（见[注册与登录](../../账号/注册与登录/README.md)），所以 App 中没有账号的访客既得不到游客账号，也不能注册。渠道 ID 不存在时同样如此 | 未决定 |
| 安装页把 iPhone 上浏览器标识带 Safari 标记的浏览器都按 Safari 处理。iPhone 上的 Chrome 等浏览器的标识也带这个标记，玩家在这些浏览器中看到的是 Safari 的操作步骤，例如“Safari’s toolbar is just below” | 未决定 |
| 安装页的 3 张截图是随玩家端代码发布的固定图片，图中的 Logo、余额、中奖记录、活动横幅和奖金文字不随网站信息和活动配置变化；运营修改网站名称、Logo 或活动后，截图与玩家端的实际页面不一致 | 未决定 |

## 不做

- 不提供应用商店中的原生 App，安装的是网站的主屏幕版本；合作方的套壳 App 不在本文范围。
- 后台没有安装页的专门设置；截图、信息行、信息表、3 条好处和页脚是固定内容，不能在后台修改。
- 安装页不显示评分、评论数、下载量和排行。
- iPhone 上安装页不能替玩家完成添加，也不能判断 App 是否已安装。
- 电脑和 iPad 不能安装。
- 安装页不创建游客账号，也不提供登录和注册入口。
- 本文不写安装 App 横幅的弹出规则（见[通知与弹窗](../通知与弹窗/README.md)），推广渠道的创建、安装链接的生成和安装统计的查看（见[推广渠道](../../代理与推广/推广渠道/README.md)），安装的广告回传（见[广告回传](../../代理与推广/广告回传/README.md) R2），网站名称和图标的配置（见[网站信息](../网站信息/README.md)）。
