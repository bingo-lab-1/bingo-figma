# 账户中心

玩家在账户页查看账号、余额和常用入口，在设置页管理昵称、手机号、邮箱和登录密码，并把游客账号转为正式账号。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | 账户页 `/account`：底部导航栏的 **Account**；设置页 `/account/settings`：账户页的头像、名称和 **Settings**；奖励规则页 `/account/settings/rules`：设置页奖励横幅的 **Rules** |
| 后台入口 | 无 |
| 核对基线 | 2026-12-07；玩家端 feat/us-ui-dev@52552bff；后端 main@2f7a9d1c |

## 目标

- 玩家在账户页看到自己的头像、昵称、UID、VIP 等级和当前币种的余额，并从这里进入充值、提现、记录、邀请、客服和设置。
- 玩家在设置页修改昵称和登录密码，用短信校验码验证手机号，用邮件校验码绑定邮箱或修改邮箱。
- 游客账号验证手机号或邮箱并设置登录密码后转为正式账号，UID、余额和记录不变。
- 玩家在设置页看到完成账号可得的奖励并领取。
- 系统按类型校验玩家保存的收款账号，法币提现只使用格式有效的收款信息。

## 背景

账户中心是玩家管理自己账号的地方。账户页 `/account` 汇总账号信息、余额和常用入口，是底部导航栏的最后一项；设置页 `/account/settings` 管理昵称、手机号、邮箱、登录密码和账号绑定奖励。系统为访客自动创建的游客账号离开后无法再登录，玩家在设置页把它转为正式账号（有手机号或邮箱加密码登录方式的账号）；离开游客账号、登录和退出的规则见[注册与登录](../注册与登录/README.md)。充值、提现、VIP、邀请、记录和统计页面从账户页进入，规则见各自的文档；运营在后台修改玩家资料见[会员详情](../../会员运营/会员详情/README.md)。

## 前提

- 玩家有玩家账号。访客打开账户页或设置页时，系统自动为其创建游客账号，见[注册与登录](../注册与登录/README.md) R6；游客账号创建失败时的表现见“状态”。
- 验证手机号需要站点能发送短信，绑定邮箱需要站点能发送邮件。站点能发送邮件时，修改邮箱要经过邮件确认（R7）。
- 账号被封禁登录时不能验证手机号，见[封禁](../../会员运营/封禁/README.md)。
- 网站语言只对后台账号开放（R13），后台账号见[后台账号与权限](../../后台管理/后台账号与权限/README.md)。
- 账号绑定奖励的金额、领取资格、入账和打码要求见[账号绑定奖励](../../活动/账号绑定奖励/README.md)，本篇只写入口和领取流程。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 账户页 | 作为玩家，我想在一个页面看到我的账号、余额和 VIP 等级并进入常用功能，以便管理账号和资金 | 必须 | 没有玩家账号时的页面见注册与登录 |
| R2 | 页头头像菜单 | 作为玩家，我想在页头打开头像菜单，以便快速进入账户页和常用活动 | 应该 | 玩家端不显示 |
| R3 | 设置页 | 作为玩家，我想在设置页查看账号信息和安全设置，以便知道账号还缺什么并补上 | 必须 | 无 |
| R4 | 修改昵称 | 作为玩家，我想修改昵称，以便在网站上显示我想要的名字 | 应该 | 昵称不要求唯一 |
| R5 | 验证手机号 | 作为玩家，我想用短信校验码验证美国手机号，以便用手机号登录并满足提现要求 | 必须 | 提现的手机号验证弹窗使用同一表单 |
| R6 | 绑定邮箱 | 作为没有邮箱的玩家，我想用邮件校验码绑定邮箱，以便用邮箱登录 | 应该 | 只适用于还没有邮箱的账号 |
| R7 | 修改邮箱 | 作为有邮箱的正式账号玩家，我想把登录邮箱改为新邮箱，以便继续用邮箱登录 | 可以 | 站点能发送邮件时要经过邮件确认 |
| R8 | 修改登录密码 | 作为正式账号玩家，我想修改登录密码，以便保护账号 | 必须 | 修改后结束该账号的其他会话 |
| R9 | 游客账号转为正式账号 | 作为使用游客账号的玩家，我想验证手机号或邮箱后设置登录密码，以便以后能再次登录并保留余额和记录 | 必须 | UID、余额和记录不变 |
| R10 | 账号绑定奖励入口 | 作为玩家，我想在设置页看到并领取完成账号的奖励，以便知道还能得到什么 | 应该 | 奖励规则见账号绑定奖励 |
| R11 | 奖励规则页 | 作为玩家，我想查看账号绑定奖励的规则和当前金额，以便了解怎样领取 | 可以 | 无 |
| R12 | 收款账号 | 作为运营，我想系统按类型校验并保存玩家的收款账号，以便法币提现使用有效的收款信息 | 必须 | 玩家端没有入口 |
| R13 | 网站语言 | 作为运营，我想用后台账号登录玩家端时切换网站语言，以便用中文查看玩家端 | 可以 | 玩家始终使用英文界面 |

### R1 账户页

账户页 `/account` 显示玩家的个人信息、当前币种的余额和常用入口，内容从上到下依次为个人信息行、钱包卡片、快捷入口、推广图块、待审核提现、功能入口和底部按钮。

页面规则如下：

- 页面加载中，或玩家端还没有确定玩家账号时，页面显示骨架屏，读屏软件读出“Loading account…”。
- 没有玩家账号（游客账号创建失败）时，页面显示欢迎语、**Log In** 和福利卡片，见[注册与登录](../注册与登录/README.md) R1；功能入口照常显示，点击时打开登录注册弹窗；不显示底部按钮。
- 页头只显示网站 Logo，点击回到首页，不显示钱包和通知按钮。页面底部显示底部导航栏，**Account** 为选中状态。
- 账户页、设置页和奖励规则页都不显示网站页脚。

个人信息行的规则如下：

- 头像显示玩家的头像图片；没有头像或图片加载失败时显示名称的首字母（大写）。头像由系统在注册时分配，见[注册与登录](../注册与登录/README.md) R5，玩家端不能修改。
- 名称依次取昵称、显示用户名、会员账号，都没有时显示“Account”。名称超过 10 个字符时显示前 4 个字符和后 3 个字符，中间以 3 个星号代替，鼠标悬停时显示完整名称。
- 点击头像（读屏标签“Settings”）或名称进入设置页（R3）。
- 名称下方显示 UID 的前 3 位和后 2 位，中间以 3 个星号代替，例如 `abc***45`，旁边有复制图标。点击后复制完整 UID：成功时提示“UID copied”，复制图标短暂变为对勾；失败时提示“Unable to copy. Please try again.”。
- 右侧的 VIP 入口进入 `/vip-club`，见[VIP 俱乐部](../../活动/VIP%20俱乐部/README.md)。读取中显示占位；有 VIP 等级时显示等级徽章和“VIP {level}”；没有可显示的等级（包括读取失败）时显示“V”和“VIP”。

钱包卡片的规则如下：

- 标题为“BALANCE · {currency}”，`{currency}` 为玩家端当前使用的币种代码。
- 余额为该币种钱包的本金与彩金之和，按货币格式显示，例如 `$1,240.00`，小数部分字号较小。钱包余额变动时，页面上的余额实时更新。
- 余额读取中显示占位；该币种没有钱包时显示“—”。
- 余额读取失败时，页面顶部显示“Your balance could not be loaded.”和 **Retry**，点击后重新读取。
- **Deposit** 进入充值页 `/account/deposit`，见[充值](../../资金/充值/README.md)；**Withdraw** 进入提现页 `/account/withdraw`，见[提现](../../资金/提现/README.md)。

快捷入口从左到右如下：

| 入口 | 点击后 |
| --- | --- |
| **History** | 进入 `/account/history`，见[交易与投注记录](../../资金/交易与投注记录/README.md) |
| **Rewards** | 进入 Promotions 页 `/promotions`，见[活动中心](../../首页与内容/活动中心/README.md) |
| **Invite** | 进入 `/account/invite`，见[代理与佣金](../../代理与推广/代理与佣金/README.md) |
| **Support** | 打开客服面板的渠道列表，见[在线客服](../../客服/在线客服/README.md)。有未读消息时，图标右上角显示未读条数，超过 99 条显示“99+” |

推广图块和待审核提现的规则如下：

- 快捷入口下方并排两个图片入口：左侧进入[邀请宝箱](../../活动/邀请宝箱/README.md) `/invite-chest`，读屏标签“Invite”；右侧进入[拼多多活动](../../活动/拼多多活动/README.md) `/pdd-spin`，读屏标签“Invite friends and spin to win”。
- 玩家最近的链上提现记录中有待审核的订单时，显示一行“Withdrawal in review”，下方说明“Your withdrawal is being processed”，右侧为最近一笔待审核订单的金额，点击进入 `/account/history`。法币提现不在这里显示。

功能入口和底部按钮的规则如下：

- 功能入口依次为 **Record**（`/account/bet-records`）、**Statistics**（`/account/statistics`）和 **Settings**（`/account/settings`），前两个见[交易与投注记录](../../资金/交易与投注记录/README.md)。
- 玩家有未领完的账号绑定奖励时，**Settings** 右侧显示礼物图标和“Get {amount}”，`{amount}` 为这些奖励的金额之和（R10）。
- 底部按钮：正式账号为 **Log out**，游客账号为 **Switch account**，规则见[注册与登录](../注册与登录/README.md) R8、R9。

### R2 页头头像菜单

玩家端在任何屏幕宽度下都不显示页头的头像菜单。玩家从底部导航栏的 **Account** 进入账户页，在账户页切换账号或退出登录（R1）。

规则如下：

- 页头右侧默认只有钱包和通知按钮，见[站点导航与法律页面](../../首页与内容/站点导航与法律页面/README.md) R3、R4。
- 玩家端的代码中有头像菜单，菜单项依次为 **Profile**（账户页）、**Invite & Earn**（[邀请宝箱](../../活动/邀请宝箱/README.md)）、**Welcome Gift**（[注册送好礼](../../活动/注册送好礼/README.md)）、**Daily Check-in**（[每日签到](../../活动/每日签到/README.md)），以及游客账号的 **Switch account** 或正式账号的 **Logout**。菜单在手机版式中隐藏，而玩家端始终按手机版式显示，所以菜单在任何宽度下都不出现（见[问题与结论](#问题与结论)）。

### R3 设置页

设置页 `/account/settings` 按“ACCOUNT DETAILS”“SECURITY”“PREFERENCES”三个分区列出账号信息和安全设置，玩家点击一行打开对应的弹窗，或领取该行的奖励。

页面规则如下：

- 页头显示返回按钮和标题“Settings”。返回按钮从其他页面进入时返回上一页，直接打开时返回账户页 `/account`。页面不显示底部导航栏。
- 有未领完的账号绑定奖励时，分区上方显示奖励横幅（R10）。
- “PREFERENCES”分区只对后台账号显示（R13）。
- 玩家端还没有确定玩家账号时，各行的值显示占位，所有行都不能点击，不显示奖励横幅。
- 没有玩家账号（游客账号创建失败）时，页面顶部显示 **Log in to manage your settings**，点击打开登录注册弹窗。此时 UID 和昵称显示“—”，点击 **Nickname**、**Phone**、**Login password** 或 **Withdrawal password** 行也打开登录注册弹窗。
- 账号设置读取失败时，页面顶部显示“Unable to load your settings”和 **Retry**。点击 **Retry** 重新读取，再次失败时弹出错误提示。

各行显示的内容和点击后的结果如下：

| 行 | 显示 | 点击后 |
| --- | --- | --- |
| **UID** | 掩码 UID 和复制图标，规则同账户页（R1） | 复制完整 UID |
| **Nickname** | 当前昵称；没有昵称时显示“—” | 打开昵称弹窗（R4） |
| **Email** | 见下方的邮箱行规则 | 见下方的邮箱行规则 |
| **Phone** | 有手机号时显示国家码、后 4 位和验证状态，例如 `+1 ••• ••• 0123 · Verified` 或 `+1 ••• ••• 0123 · Unverified`；没有手机号时显示“Link”。手机号奖励可领取时，行右侧另有 **Claim**（R10） | 打开手机号弹窗（R5） |
| **Login password** | 游客账号显示“Set”；正式账号显示“Change”，登录密码奖励可领取时显示“Claim” | “Set”打开设置密码弹窗（R9），“Change”打开修改密码弹窗（R8），“Claim”领取奖励（R10） |
| **Withdrawal password** | 始终显示“Unavailable” | 打开弹窗，只显示“Withdrawal password setup is not available yet.” |
| **Language / 语言** | 当前语言的名称 | 打开语言弹窗（R13） |

邮箱行按以下顺序决定显示内容：

1. 账号有邮箱且邮箱奖励可领取：显示“Claim”，行名下方显示“+{amount} bonus · {email}”，`{email}` 为掩码邮箱；点击领取奖励（R10）。
2. 账号有邮箱：显示掩码邮箱，即首字母、3 个星号和 @ 及其后的域名，例如 `n***@example.com`。正式账号点击打开修改邮箱弹窗（R7）；游客账号的邮箱行不能点击。
3. 账号没有邮箱且站点能发送邮件：显示“Link”，点击打开绑定邮箱弹窗（R6）。
4. 其他情况：显示“Unavailable”，不能点击。

弹窗的规则如下：

- 弹窗标题为对应的行名，右上角有关闭按钮，读屏标签“Close”。
- 每次打开弹窗都从第一步开始；从一个弹窗进入另一个弹窗（例如设置密码弹窗中的 **Link phone**）时，新弹窗同样从第一步开始。
- 提交期间按钮显示加载状态，输入框不可操作。
- 系统拒绝请求时，提示按系统返回的原因显示；玩家端没有该原因的文案时显示“Unknown error”，网络中断时显示“Connection failed. Please check your connection and try again.”。

### R4 修改昵称

玩家在设置页修改昵称，保存后账户页和设置页立即显示新昵称。

玩家点击 **Nickname** 行打开弹窗，字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Nickname** | 在网站上显示的名称 | 是 | 当前昵称 | 输入框最多 64 个字符；去掉首尾空格后为空时提示“Enter a nickname” |

保存规则如下：

- 玩家点击 **Save** 后，系统保存去掉首尾空格后的昵称。
- 保存成功时提示“Settings saved”，关闭弹窗。
- 保存失败时弹出错误提示，弹窗保持打开。
- 系统不要求昵称唯一，不同玩家可以使用相同的昵称。游客账号也可以修改昵称。

### R5 验证手机号

玩家在设置页用短信校验码验证美国手机号。验证后，手机号成为账号的登录方式，也满足提现的手机号验证要求。

玩家点击 **Phone** 行打开弹窗。提现时的手机号验证弹窗使用同一表单，弹窗标题、说明和验证后的奖励领取见[提现](../../资金/提现/README.md) R3。

打开弹窗后，玩家端按以下顺序决定显示内容：

1. 读取验证状态期间显示“Checking SMS verification…”；读取失败时显示错误提示和 **Retry**，点击后重新读取。
2. 账号的手机号已验证：显示“Your phone number is verified and linked.”和 **Done**，点击关闭弹窗。
3. 站点不能发送短信：显示“SMS verification is currently unavailable. Please try again later.”。
4. 当前会话中有已发出、未过期、未使用的校验码（例如玩家关闭弹窗后重新打开）：直接进入填写校验码的步骤。
5. 其他情况：进入填写手机号的步骤。

填写手机号的规则如下：

- 手机号奖励可以通过验证获得时，顶部显示“Get a {amount} bonus once your number is verified.”，`{amount}` 为奖励金额。
- 账号还没有手机号时，说明为“US mobile number. Verification links this number to your account.”，玩家输入号码。
- 账号已有手机号（用手机号注册，或运营在后台设置）时，说明为“Verify your existing login number below. Contact support to change it.”，输入框自动填入该号码且不能修改。已保存的号码不是有效的美国号码时，输入框为空且不能修改，玩家无法发送校验码。
- 字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Phone** | 美国手机号，输入框前固定显示美国国旗（读屏标签“United States”）和“+1” | 是 | 空；账号已有美国手机号时为该号码 | 最多 18 个字符；输入时自动去掉空格、括号、点和连字符，输入以 1 或 +1 开头的 11 位号码时只保留后 10 位；不是有效的美国号码（包括带分机号）时提示“Enter a valid US phone number.” |

玩家点击 **Send code** 后，系统按以下顺序检查，遇到第一个不满足的条件即拒绝，提示显示在表单下方：

1. 账号被封禁登录：“Account login is frozen”。
2. 号码不是有效的美国号码：“Enter a valid United States phone number”。
3. 站点不能发送短信：“SMS verification is currently unavailable. Please try again later.”。
4. 账号已有另一个手机号：“A different login phone number is already linked. Contact support to change it.”。
5. 账号的手机号已验证：“This phone number is already verified.”。
6. 号码已属于其他账号：“Phone number is already registered”。
7. 超过发送限制：“Too many SMS requests. Wait before requesting another code.”。限制如下：
   - 同一账号、同一号码各自 60 秒内只能发送 1 次。
   - 同一账号每小时最多 5 次，24 小时内最多 10 次；同一号码同样每小时最多 5 次，24 小时内最多 10 次。
   - 同一 IP 每小时的发送次数和全站每天的发送次数也有上限。
   - 每个限制的时间窗口从窗口内第一次计入的发送开始计算。被拒绝的发送不计入。

全部通过后，系统发送校验码：

- 校验码为 6 位数字，10 分钟内有效。同一账号再次发送时，新校验码使旧的失效。校验码只能在发出它的会话中使用。
- 短信服务商拒绝发送时提示“Unable to send the SMS code. Please try again later.”，这次发送计入发送限制，校验码不能使用。
- 系统无法确认短信是否送达时，校验码照常有效，填写校验码的步骤中显示“Delivery is being confirmed. If you receive the code, enter it below.”。
- 短信内容见“文案”。

发送后的界面变化如下：

- 发送成功后进入填写校验码的步骤，说明为“Code sent to {phone}. It is valid for {minutes} minutes.”，`{phone}` 为完整号码，例如 `+1 212 555 0123`；`{minutes}` 为剩余有效分钟数，向上取整，至少为 1，为 1 时用单数 minute。关闭后重新打开弹窗接着填写时，说明为“Code sent to {phone}. It is valid for {minutes} more minutes.”。
- 因请求过多、服务异常或网络中断导致发送失败时，表单下方显示错误提示，按钮进入 60 秒倒计时；校验码实际已经发出时，自动进入填写校验码的步骤。
- 倒计时期间，**Send code** 和 **Resend code** 显示“Resend in {seconds}s”，不可点击。

填写校验码的字段和按钮如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Verification code** | 短信中的校验码 | 是 | 空 | 最多 6 个字符；不是 6 位数字时提示“Enter the 6-digit code.” |

- **Verify and link**：提交校验码。
- **Resend code**：发送后 60 秒内显示倒计时，之后点击按上面的发送规则重新发送。
- **Use a different number**：只在账号还没有手机号时显示，点击回到填写手机号的步骤。

玩家点击 **Verify and link** 后，系统按以下顺序检查，提示显示在表单下方：

1. 账号被封禁登录、号码格式不正确或站点不能发送短信：提示同发送规则第 1 至 3 条。
2. 校验码不存在、不是本会话发出的、号码不一致、已经使用过，或短信服务商拒绝了发送：“The code is incorrect or no longer valid.”。
3. 校验码已过期：“The code has expired. Request a new code.”。
4. 已经输错 5 次：“Too many incorrect attempts. Request a new code.”。
5. 校验码错误：错误次数加 1。第 5 次输错时提示“Too many incorrect attempts. Request a new code.”，否则提示“The code is incorrect or no longer valid.”。
6. 再次检查发送规则第 4 至 6 条。
7. 全部通过后，系统把号码保存为账号已验证的手机号，校验码作废。玩家之后可以用此手机号登录；游客账号还要设置登录密码（R9）。

验证成功后，玩家端刷新设置，关闭弹窗，提示“Phone number verified and linked”。**Phone** 行显示“Verified”；手机号奖励可领取时，行右侧显示 **Claim**，玩家端不自动领取（R10）。验证已成功但刷新设置失败时，弹窗中显示“Unable to load your settings”。

### R6 绑定邮箱

还没有邮箱的账号（游客账号和用手机号注册的账号）在设置页用邮件校验码绑定邮箱，绑定后该邮箱为已验证的登录邮箱。

账号没有邮箱且站点能发送邮件时，**Email** 行显示“Link”，点击打开弹窗；设置密码弹窗中的 **Link email** 也打开此弹窗（R9）。

第一步，填写邮箱：

- 邮箱奖励可以获得时，顶部显示“Verify your email to get a {amount} bonus.”，`{amount}` 为奖励金额。
- 字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Email** | 要绑定的邮箱 | 是 | 空 | 有效的邮箱地址，首尾空格不计，提交时转为小写；不符合时提示“Enter a valid email address, such as name@example.com.” |

玩家点击 **Send code** 后，系统按以下顺序检查，提示显示在邮箱输入框下方：

1. 请求过于频繁：“Too many requests. Please try again later.”。
2. 账号已有邮箱：“This account already has an email address”。
3. 邮箱无效：“Invalid email address”。
4. 邮箱已被其他账号使用：“This email is already registered”。
5. 邮件发送失败：“Unable to send the verification email. Please try again later.”。

全部通过后，系统向该邮箱发送 6 位数字校验码，10 分钟内有效；同一邮箱再次发送时，只有最新的校验码有效。邮件内容见“文案”。发送成功后进入第二步。

第二步，填写校验码：

- 说明为“Enter the 6-digit code we sent to {email}.”，`{email}` 为掩码邮箱。
- 字段 **Verification code**：最多 6 个字符，首尾空格不计；不是 6 位数字时提示“Enter the 6-digit code”。
- **Resend code**：发送后 60 秒内显示“Resend in {seconds}s”且不可点击，之后点击按第一步的规则重新发送。
- **Use another email**：回到第一步。

玩家点击 **Verify** 后，系统按以下顺序检查，提示显示在校验码输入框下方：

1. 请求过于频繁：“Too many requests. Please try again later.”。
2. 校验码已过期：“The code has expired. Request a new one.”，校验码作废。
3. 已经输错 5 次：“Too many attempts. Request a new code.”，校验码作废。
4. 校验码错误，或校验码不存在、已作废：“The code is incorrect. Check it and try again.”；校验码错误时错误次数加 1。
5. 邮箱在此期间已被其他账号使用：“Invalid request parameters”。

全部通过后，系统把该邮箱（小写）保存为账号的已验证邮箱，校验码作废。玩家之后可以用此邮箱登录；游客账号还要设置登录密码（R9）。

绑定成功后的界面如下：

- 玩家端重新读取账号和设置；邮箱奖励可以获得时自动领取（R10）。
- 弹窗显示结果“Email linked”；奖励领取成功时，另显示带正号的奖励金额和“Bonus added to your balance.”。
- 游客账号的结果下方显示 **Set login password · +{amount}**（登录密码奖励可以获得时）或 **Set login password**，以及 **Later**。点击前者打开设置密码弹窗（R9），点击 **Later** 关闭弹窗。
- 其他账号的结果下方显示 **Done**，点击关闭弹窗。

### R7 修改邮箱

已有邮箱的正式账号在设置页提交新邮箱。站点能发送邮件时，玩家点击邮件中的链接确认后，登录邮箱才改为新邮箱。

正式账号的邮箱行显示掩码邮箱时，点击打开弹窗；邮箱奖励可领取时，点击邮箱行只领取奖励（R10）。游客账号不能修改邮箱。字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Email** | 新邮箱 | 是 | 当前邮箱 | 有效的邮箱地址，首尾空格不计，提交时转为小写；不符合时提示“Enter a valid email address, such as name@example.com.” |

玩家点击 **Save** 后，按以下规则处理：

1. 新邮箱与当前邮箱相同：提示“This email is already saved.”，关闭弹窗。
2. 请求过于频繁：提示“Too many requests. Please try again later.”，弹窗保持打开。
3. 站点能发送邮件时，系统不立即修改邮箱：
   - 当前邮箱已验证：系统向当前邮箱发送确认邮件；玩家点击确认链接后，系统向新邮箱发送验证邮件；玩家点击验证链接后，登录邮箱改为新邮箱并标记为已验证。
   - 当前邮箱未验证：系统直接向新邮箱发送验证邮件，玩家点击验证链接后，登录邮箱改为新邮箱并标记为已验证。
   - 新邮箱已被其他账号使用：系统不发送邮件，也不修改邮箱。
   - 以上三种情况，玩家端都提示“Your request was received. The email has not changed yet; it may require verification or be unavailable.”，关闭弹窗。
   - 确认链接和验证链接都在 1 小时内有效。玩家点击有效的验证链接后，浏览器回到设置页；链接无效或已过期时，浏览器同样回到设置页，页面不显示错误。
4. 站点不能发送邮件时：当前邮箱未验证则立即改为新邮箱，提示“Saved successfully.”，关闭弹窗；当前邮箱已验证则拒绝，提示“Invalid request parameters”。
5. 网络中断或保存后读取设置失败时，提示“Unable to save. Please try again.”，弹窗保持打开。

邮件内容见“文案”。

### R8 修改登录密码

正式账号在设置页输入当前密码和新密码修改登录密码。修改后，该账号在其他设备和浏览器上的会话全部结束。

**Login password** 行显示“Change”时，点击打开弹窗；登录密码奖励可领取时，行显示“Claim”，点击只领取奖励（R10）。字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Current password** | 当前登录密码 | 是 | 空 | 为空时提示“Enter your current password” |
| **New password** | 新登录密码 | 是 | 空 | 8 至 128 个字符（含两端），不符合时提示“Use a password between 8 and 128 characters” |
| **Confirm new password** | 再次输入新密码 | 是 | 空 | 与新密码不一致时提示“Passwords do not match” |

三个输入框都有显示和隐藏密码的按钮，读屏标签为“Show password”和“Hide password”。

玩家点击 **Save** 后，系统按以下顺序检查，提示以弹出提示显示，弹窗保持打开：

1. 请求过于频繁：“Too many requests. Please try again later.”。
2. 新密码长度不符：“Password is too short”或“Password is too long”（玩家端提交前已检查）。
3. 账号没有登录密码：“Invalid request parameters”。
4. 当前密码错误：“Invalid password”。

全部通过后，系统更新登录密码，结束该账号的全部其他会话，当前浏览器保持登录。其他会话结束后的表现见[注册与登录](../注册与登录/README.md) R10、R11。玩家端提示“Login password changed”，关闭弹窗。

### R9 游客账号转为正式账号

游客账号先验证手机号或绑定邮箱，再在设置页设置登录密码；系统把这个游客账号直接转为正式账号，UID、余额和全部记录不变。

游客账号的 **Login password** 行显示“Set”，点击打开弹窗，弹窗内容如下：

- 账号没有已验证的手机号，也没有已验证的邮箱时，显示“Link a phone number or email first. You’ll log in with it and your password.”和 **Link phone**，点击打开手机号弹窗（R5）。站点能发送邮件时，另显示 **Link email · +{amount}**（邮箱奖励可以获得时）或 **Link email**，点击打开绑定邮箱弹窗（R6）。
- 账号有已验证的手机号或邮箱时，显示设置密码的表单。登录密码奖励可以获得时，顶部显示“Set a password to get a {amount} bonus.”。

设置密码的字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **New password** | 登录密码 | 是 | 空 | 8 至 128 个字符（含两端），不符合时提示“Use a password between 8 and 128 characters” |
| **Confirm new password** | 再次输入密码 | 是 | 空 | 与 **New password** 不一致时提示“Passwords do not match” |

两个输入框都有显示和隐藏密码的按钮。玩家点击 **Save** 后，系统按以下顺序检查，提示以弹出提示显示，弹窗保持打开：

1. 请求过于频繁：“Too many requests. Please try again later.”。
2. 账号不是游客账号：“This account already has a password”。
3. 密码长度不符：“Password is too short”或“Password is too long”（玩家端提交前已检查）。
4. 账号没有已验证的手机号或邮箱：“Verify a phone number or email address before setting a password”。
5. 账号已有登录密码：“This account already has a password”。

全部通过后，系统把这个游客账号转为正式账号：

- UID、钱包余额和全部记录不变，当前会话继续有效。
- 玩家之后用已验证的手机号或邮箱加此密码登录，见[注册与登录](../注册与登录/README.md) R2。
- 玩家端重新读取账号和设置；登录密码奖励可以获得时自动领取（R10）。弹窗显示结果“Password set”；奖励领取成功时，另显示带正号的奖励金额和“Bonus added to your balance.”。结果下方为 **Done**，点击关闭弹窗。
- 之后账户页的底部按钮按正式账号显示（R1），**Login password** 行显示“Change”或“Claim”。

### R10 账号绑定奖励入口

设置页显示玩家完成账号可得的奖励，玩家在对应的行上领取。奖励金额、资格、入账和打码要求见[账号绑定奖励](../../活动/账号绑定奖励/README.md)。

奖励分为邮箱、手机号和登录密码三项。系统只返回启用的奖励项；账号绑定奖励停用，或账号当前不能领取奖励时，不返回任何奖励项。每项奖励的状态由系统判定，设置页按状态显示：

| 状态 | 含义 | 设置页显示 |
| --- | --- | --- |
| 可领取 | 账号已有该项（有邮箱、手机号已验证、有登录密码），奖励还没领取 | 对应行显示“Claim”或 **Claim**（R3） |
| 可获得 | 账号还没有该项，可以在设置页补上 | 对应行名下方显示“+{amount} bonus” |
| 需先绑定邮箱 | 只用于登录密码：账号既没有邮箱也没有已验证的手机号，站点能发送邮件 | **Login password** 行名下方显示“+{amount} bonus · Link email first” |
| 已领取、不可用 | 奖励已领过，或站点无法完成该项 | 不显示 |

可领取、可获得和需先绑定邮箱三种状态的奖励为未领完的奖励。横幅的规则如下：

- 有未领完的奖励时，设置页顶部显示礼物图标和“Complete your account to get up to {amount} bonus”，`{amount}` 为未领完的奖励金额之和；右侧 **Rules** 进入奖励规则页（R11）。
- 账户页的 **Settings** 入口同时显示“Get {amount}”（R1）。
- 奖励读取失败时，设置页不显示横幅和奖励行，其他功能照常。

领取规则如下：

- 玩家点击显示“Claim”的 **Email** 行或 **Login password** 行，或点击 **Phone** 行右侧的 **Claim**，系统发放该项奖励。
- 领取期间，**Email** 行、**Login password** 行和 **Claim** 按钮都不可点击；**Phone** 行本身仍可打开手机号弹窗。
- 领取成功后，弹窗标题为对应的行名，显示“Bonus claimed”、带正号的奖励金额（例如 `+$5.00`）、“Bonus added to your balance.”和 **Done**。钱包余额和奖励状态随即刷新。
- 领取失败时弹出错误提示，奖励状态不变。
- 绑定邮箱（R6）和游客账号设置密码（R9）成功后，玩家端自动领取对应的奖励。自动领取失败时弹出错误提示，绑定或设置的结果不受影响，行上仍可领取。验证手机号（R5）后不自动领取。

### R11 奖励规则页

奖励规则页 `/account/settings/rules` 说明账号绑定奖励的参与方式、当前金额和打码要求。

页面规则如下：

- 页头显示返回按钮和标题“Rules”。返回按钮从其他页面进入时返回上一页，直接打开时返回设置页。页面不显示底部导航栏。
- 页面顶部为小字“Account bonus”和标题“{activity} rules”，`{activity}` 为“Account bonus”。
- 没有玩家账号时显示“Sign in to see your current limits and rewards.”。
- 读取中且还没有数据时显示“Loading current rules…”。
- 读取失败时显示“Rules could not be loaded. Please retry.”和重试按钮（读屏标签“Retry”）。
- 系统没有返回任何奖励项时显示“No current offer is available.”，不显示规则正文。

有奖励项时，规则正文分三节：

| 小节标题 | 内容 |
| --- | --- |
| “How to join” | “In Settings, link an email, verify a phone number by SMS or set a login password to qualify for the corresponding bonus. If your account already has one of these, you can claim its bonus there.” |
| “Rewards” | 每个启用的奖励项一行“{item}: {amount}”，按邮箱、手机号、登录密码的顺序，`{item}` 分别为“Email”“Phone number”“Login password”，已领取的奖励项同样列出；最后一行为“Each bonus is paid once per account. Changing your email or phone number later does not pay it again.” |
| “Wagering requirement” | “The bonus is credited to your bonus balance. Complete its wagering requirement before withdrawal.” |

### R12 收款账号

系统按类型校验并保存玩家的收款账号，法币提现只使用玩家保存的收款账号，见[提现](../../资金/提现/README.md)。玩家端没有保存、查看或删除收款账号的入口。

收款账号的内容如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| 类型 | 收款方式 | 是 | 无 | Cash App、PayPal 或 Bank |
| 收款人姓名 | 收款人的名字 | 是 | 无 | 去掉首尾空格后 1 至 100 个字符 |
| 账号 | PayPal 为邮箱，Bank 为美国银行账号，Cash App 为 Cash App 账号 | 是 | 无 | PayPal：有效的邮箱地址，最多 254 个字符，保存为小写；Bank：4 至 17 位数字（含两端）；Cash App：去掉首尾空格后 1 至 255 个字符，原样保存 |
| 路由号 | Bank 的 ACH 路由号 | Bank 必填 | 无 | 9 位数字，且通过 ACH 路由号的校验位检查；其他类型填写路由号时系统拒绝保存 |

保存和查看的规则如下：

- 任一字段不符合要求时，系统拒绝保存。
- 同一玩家再次保存类型、账号和路由号都相同的收款账号时，系统不新增记录，只更新收款人姓名。
- 玩家的收款账号按最近更新时间从新到旧排列。
- 系统返回的账号一律为掩码，路由号是银行的公开编号，原样显示。掩码规则如下：
  - PayPal 邮箱显示首字母、3 个星号和 @ 及其后的域名，例如 `n***@example.com`。
  - 银行账号显示 3 个星号和后 4 位，例如 `***6789`；账号不足 8 位时少显示几位，至少隐藏 4 位。
  - Cash App 账号显示首字符和 3 个星号，以 $ 开头时显示前 2 个字符，例如 `$a***`。
- 玩家只能删除自己的收款账号。删除后，已提交的提现不受影响，提现订单保存了提交时的收款信息。

### R13 网站语言

运营用后台账号登录玩家端时，可以在设置页把网站语言切换为英文或中文；玩家和游客账号始终使用英文界面。

规则如下：

- 只有后台账号的设置页显示“PREFERENCES”分区和 **Language / 语言** 行，行值为当前语言的名称：“English”或“中文”。
- 点击 **Language / 语言** 行打开弹窗。字段 **Language / 语言** 为下拉选择，选项为“English”和“中文”，默认为当前语言。
- 玩家点击 **Save** 时，选择的是当前语言则直接关闭弹窗；选择其他语言时，系统保存为该账号的语言，玩家端切换到所选语言，弹窗关闭。保存失败时弹窗保持打开。

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 账户页 `/account` | 底部导航栏的 **Account**；设置页返回按钮（直接打开设置页时）；也可以直接打开链接 | 个人信息、钱包、快捷入口、推广图块、待审核提现、功能入口和底部按钮（R1） |
| 设置页 `/account/settings` | 账户页的头像、名称和 **Settings**；奖励规则页返回按钮（直接打开规则页时）；也可以直接打开链接 | 奖励横幅、账号信息和安全设置（R3） |
| 昵称弹窗 | 设置页的 **Nickname** 行 | 修改昵称（R4） |
| 手机号弹窗 | 设置页的 **Phone** 行；设置密码弹窗中的 **Link phone** | 验证手机号（R5） |
| 绑定邮箱弹窗 | 账号没有邮箱时设置页的 **Email** 行；设置密码弹窗中的 **Link email** | 用校验码绑定邮箱（R6） |
| 修改邮箱弹窗 | 正式账号有邮箱时设置页的 **Email** 行 | 提交新邮箱（R7） |
| 修改密码弹窗 | 正式账号的 **Login password** 行 | 修改登录密码（R8） |
| 设置密码弹窗 | 游客账号的 **Login password** 行；游客账号绑定邮箱后的 **Set login password** | 验证手机号或邮箱的引导，或设置登录密码（R9） |
| 领取结果弹窗 | 点击 **Claim** 领取成功 | 奖励金额（R10） |
| 提现密码弹窗 | 设置页的 **Withdrawal password** 行 | 只显示“Withdrawal password setup is not available yet.” |
| 语言弹窗 | 后台账号设置页的 **Language / 语言** 行 | 选择网站语言（R13） |
| 奖励规则页 `/account/settings/rules` | 设置页奖励横幅的 **Rules** | 账号绑定奖励的规则（R11） |
| 登录注册弹窗 | 没有玩家账号时：账户页的功能入口、设置页的 **Log in to manage your settings** 和各行；游客账号的 **Switch account** | 见[注册与登录](../注册与登录/README.md) |
| 账户预览页 `/account/preview` | 没有界面入口，开发人员直接打开链接；只在本地开发模式下可用，部署的环境（包括正式环境）打开时显示 404 页面 | 开发和设计核对外观用的示例页面，显示固定的示例数据，不创建游客账号。参数 `view` 选择页面：`account`（默认）为有账号的账户页，`guest` 为没有玩家账号的账户页，`deposit` 和 `withdraw` 为充值页和提现页，`statistics` 和 `statistics-<场景>` 为统计页的各种数据场景。示例账户页的 **Deposit**、**Withdraw** 打开对应的示例页，底部按钮打开 `guest` 示例 |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 账号确定中 | 玩家端正在检查会话或创建游客账号 | 账户页显示骨架屏；设置页各行的值显示占位，不能点击 |
| 没有玩家账号 | 游客账号创建失败 | 账户页显示欢迎语、**Log In** 和福利卡片，功能入口打开登录注册弹窗；设置页顶部显示 **Log in to manage your settings**；规则页显示“Sign in to see your current limits and rewards.” |
| 游客账号 | 当前账号是游客账号 | 账户页底部按钮为 **Switch account**；**Login password** 行显示“Set”；已有的邮箱不能修改 |
| 正式账号 | 当前账号是正式账号 | 账户页底部按钮为 **Log out**；**Login password** 行显示“Change”或“Claim” |
| 余额读取中 | 钱包读取中 | 余额位置显示占位 |
| 余额读取失败 | 钱包读取失败 | 账户页顶部显示“Your balance could not be loaded.”和 **Retry**，余额显示“—” |
| 设置读取失败 | 账号设置读取失败 | 设置页顶部显示“Unable to load your settings”和 **Retry** |
| 奖励读取失败 | 账号绑定奖励读取失败 | 设置页不显示横幅和奖励行，账户页的 **Settings** 不显示奖励金额；规则页显示“Rules could not be loaded. Please retry.”和重试按钮 |
| 没有奖励 | 系统没有返回任何奖励项 | 设置页不显示横幅和奖励行；规则页显示“No current offer is available.” |
| 领取中 | 玩家点击 **Claim** 后等待结果 | **Email** 行、**Login password** 行和 **Claim** 按钮不可点击 |
| 提交中 | 弹窗中的表单提交后等待结果 | 按钮显示加载状态，输入框不可操作 |
| 表单校验不通过 | 提交时字段不符合要求 | 字段下方显示提示 |
| 请求被拒绝 | 系统拒绝请求 | 昵称、登录密码、修改邮箱和领取奖励弹出错误提示；绑定邮箱的提示显示在输入框下方；手机号的提示显示在表单下方 |
| 手机号状态读取中 | 打开手机号弹窗 | 显示“Checking SMS verification…” |
| 手机号状态读取失败 | 读取验证状态失败 | 显示错误提示和 **Retry** |
| 短信不可用 | 站点不能发送短信 | 手机号弹窗显示“SMS verification is currently unavailable. Please try again later.” |
| 手机号已验证 | 账号的手机号已验证 | 手机号弹窗显示“Your phone number is verified and linked.”和 **Done** |
| 重新发送倒计时 | 发送校验码后 60 秒内 | 按钮显示“Resend in {seconds}s”，不可点击 |
| 短信送达未确认 | 系统无法确认短信是否送达 | 显示“Delivery is being confirmed. If you receive the code, enter it below.”，校验码照常有效 |
| 邮箱不可绑定 | 账号没有邮箱且站点不能发送邮件 | **Email** 行显示“Unavailable”，不能点击；设置密码弹窗不显示 **Link email** |

### 文案

邮件和短信中的 `{siteName}` 为网站名称，见[网站信息](../../首页与内容/网站信息/README.md)。站点没有设置网站名称时，文案中不带网站名称；短信带上网站名称后一条短信放不下时，同样不带网站名称。

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| 底部导航栏 | “Account” | 显示底部导航栏时 |
| 账户页骨架屏（读屏） | “Loading account…” | 账户页加载中或账号确定中 |
| 账户页名称 | “Account” | 玩家没有昵称和用户名 |
| 复制 UID 提示 | “UID copied” | 复制成功 |
| 复制 UID 提示 | “Unable to copy. Please try again.” | 复制失败 |
| 复制 UID 按钮（读屏） | “Copy UID” | 始终 |
| VIP 入口 | “VIP {level}” | 有 VIP 等级 |
| VIP 入口 | “VIP” | 没有可显示的等级 |
| 钱包卡片标题 | “BALANCE · {currency}” | 有玩家账号 |
| 钱包卡片按钮 | “Deposit”“Withdraw” | 有玩家账号 |
| 余额读取失败 | “Your balance could not be loaded.” | 钱包读取失败 |
| 余额读取失败按钮 | “Retry” | 钱包读取失败 |
| 快捷入口 | “History”“Rewards”“Invite”“Support” | 有玩家账号 |
| 推广图块（读屏） | “Invite”“Invite friends and spin to win” | 有玩家账号 |
| 待审核提现 | “Withdrawal in review” | 有待审核的链上提现 |
| 待审核提现说明 | “Your withdrawal is being processed” | 有待审核的链上提现 |
| 功能入口 | “Record”“Statistics”“Settings” | 始终 |
| 功能入口奖励 | “Get {amount}” | 有未领完的账号绑定奖励 |
| 设置页页头标题 | “Settings” | 始终 |
| 设置页顶部按钮 | “Log in to manage your settings” | 没有玩家账号 |
| 设置页顶部提示 | “Unable to load your settings” | 设置读取失败 |
| 设置页顶部按钮 | “Retry” | 设置读取失败 |
| 设置读取重试失败 | “Unable to save. Please try again.” | 重试失败，且系统没有返回原因 |
| 奖励横幅 | “Complete your account to get up to {amount} bonus” | 有未领完的奖励 |
| 奖励横幅链接 | “Rules” | 有未领完的奖励 |
| 分区标题 | “ACCOUNT DETAILS”“SECURITY” | 始终 |
| 分区标题 | “PREFERENCES” | 后台账号 |
| 行名 | “UID”“Nickname”“Email”“Phone”“Login password”“Withdrawal password” | 始终 |
| 行名 | “Language / 语言” | 后台账号 |
| 行值 | “Link” | 没有手机号；或没有邮箱且站点能发送邮件 |
| 行值 | “Verified”“Unverified” | 有手机号，接在掩码号码和“ · ”之后 |
| 行值 | “Set” | 游客账号的 **Login password** 行 |
| 行值 | “Change” | 正式账号的 **Login password** 行 |
| 行值 | “Claim” | **Email** 或 **Login password** 行的奖励可领取 |
| 行值 | “Unavailable” | **Withdrawal password** 行；邮箱不可绑定 |
| 行值 | “English”“中文” | 后台账号的 **Language / 语言** 行 |
| 行右侧按钮 | “Claim” | 手机号奖励可领取 |
| 奖励行 | “+{amount} bonus” | 奖励可获得 |
| 奖励行 | “+{amount} bonus · Link email first” | 登录密码奖励需先绑定邮箱 |
| 奖励行 | “+{amount} bonus · {email}” | 邮箱奖励可领取 |
| 弹窗关闭按钮（读屏） | “Close” | 打开弹窗 |
| 提现密码弹窗 | “Withdrawal password setup is not available yet.” | 点击 **Withdrawal password** 行 |
| 领取结果标题 | “Bonus claimed” | 领取成功 |
| 结果说明 | “Bonus added to your balance.” | 领取成功，或绑定邮箱、设置密码后自动领取成功 |
| 结果按钮 | “Done” | 领取成功；正式账号绑定邮箱后；设置密码后 |
| 昵称弹窗字段 | “Nickname” | 打开昵称弹窗 |
| 昵称校验提示 | “Enter a nickname” | 昵称为空 |
| 弹窗提交按钮 | “Save” | 昵称、修改邮箱、修改密码、设置密码和语言弹窗 |
| 保存昵称成功 | “Settings saved” | 昵称保存成功 |
| 修改密码字段 | “Current password”“New password”“Confirm new password” | 正式账号修改密码 |
| 设置密码字段 | “New password”“Confirm new password” | 游客账号设置密码 |
| 密码按钮（读屏） | “Show password”“Hide password” | 密码输入框 |
| 密码校验提示 | “Enter your current password” | 当前密码为空 |
| 密码校验提示 | “Use a password between 8 and 128 characters” | 新密码长度不符 |
| 密码校验提示 | “Passwords do not match” | 两次输入不一致 |
| 修改密码成功 | “Login password changed” | 修改成功 |
| 修改密码失败 | “Invalid password” | 当前密码错误 |
| 设置密码弹窗说明 | “Link a phone number or email first. You’ll log in with it and your password.” | 游客账号没有已验证的手机号或邮箱 |
| 设置密码弹窗按钮 | “Link phone” | 同上 |
| 设置密码弹窗按钮 | “Link email · +{amount}” | 同上，站点能发送邮件且邮箱奖励可以获得 |
| 设置密码弹窗按钮 | “Link email” | 同上，站点能发送邮件且邮箱奖励不可获得 |
| 设置密码弹窗奖励提示 | “Set a password to get a {amount} bonus.” | 登录密码奖励可以获得 |
| 设置密码结果标题 | “Password set” | 游客账号转为正式账号 |
| 设置密码失败 | “This account already has a password” | 账号不是游客账号或已有密码 |
| 设置密码失败 | “Verify a phone number or email address before setting a password” | 没有已验证的手机号或邮箱 |
| 设置密码失败 | “Password is too short”“Password is too long” | 密码长度不符 |
| 绑定邮箱奖励提示 | “Verify your email to get a {amount} bonus.” | 邮箱奖励可以获得 |
| 邮箱字段 | “Email” | 绑定或修改邮箱 |
| 邮箱校验提示 | “Enter a valid email address, such as name@example.com.” | 邮箱格式不正确 |
| 发送按钮 | “Send code” | 绑定邮箱第一步；手机号填写步骤 |
| 绑定邮箱第二步说明 | “Enter the 6-digit code we sent to {email}.” | 校验码已发送 |
| 校验码字段 | “Verification code” | 绑定邮箱第二步；手机号填写校验码步骤 |
| 校验码提示 | “Enter the 6-digit code” | 绑定邮箱，校验码不是 6 位数字 |
| 重新发送按钮 | “Resend in {seconds}s” | 发送后 60 秒内 |
| 重新发送按钮 | “Resend code” | 倒计时结束 |
| 绑定邮箱按钮 | “Use another email”“Verify” | 绑定邮箱第二步 |
| 绑定邮箱失败 | “This account already has an email address” | 账号已有邮箱 |
| 绑定邮箱失败 | “Invalid email address” | 邮箱无效 |
| 绑定邮箱失败 | “This email is already registered” | 邮箱已被其他账号使用 |
| 绑定邮箱失败 | “Unable to send the verification email. Please try again later.” | 邮件发送失败 |
| 绑定邮箱失败 | “The code has expired. Request a new one.” | 校验码已过期 |
| 绑定邮箱失败 | “Too many attempts. Request a new code.” | 已经输错 5 次 |
| 绑定邮箱失败 | “The code is incorrect. Check it and try again.” | 校验码错误或已作废 |
| 绑定邮箱和修改邮箱失败 | “Invalid request parameters” | 邮箱在验证前被其他账号使用；站点不能发送邮件时修改已验证的邮箱 |
| 绑定邮箱结果标题 | “Email linked” | 绑定成功 |
| 绑定邮箱结果按钮 | “Set login password · +{amount}”“Set login password”“Later” | 游客账号绑定成功 |
| 修改邮箱提示 | “This email is already saved.” | 新邮箱与当前邮箱相同 |
| 修改邮箱提示 | “Your request was received. The email has not changed yet; it may require verification or be unavailable.” | 提交后邮箱还没有改变 |
| 修改邮箱提示 | “Saved successfully.” | 邮箱已立即修改 |
| 修改邮箱提示 | “Unable to save. Please try again.” | 网络中断或保存后读取设置失败 |
| 请求过多 | “Too many requests. Please try again later.” | 修改密码、设置密码、绑定或修改邮箱请求过于频繁 |
| 手机号弹窗 | “Checking SMS verification…” | 读取验证状态 |
| 手机号弹窗 | “Your phone number is verified and linked.” | 手机号已验证 |
| 手机号弹窗按钮 | “Done” | 手机号已验证 |
| 手机号弹窗 | “SMS verification is currently unavailable. Please try again later.” | 站点不能发送短信 |
| 手机号奖励提示 | “Get a {amount} bonus once your number is verified.” | 手机号奖励可以获得 |
| 手机号说明 | “US mobile number. Verification links this number to your account.” | 账号没有手机号 |
| 手机号说明 | “Verify your existing login number below. Contact support to change it.” | 账号已有手机号 |
| 手机号字段 | “Phone” | 填写手机号步骤 |
| 国旗（读屏） | “United States” | 填写手机号步骤 |
| 手机号校验提示 | “Enter a valid US phone number.” | 不是有效的美国号码 |
| 校验码发送说明 | “Code sent to {phone}. It is valid for {minutes} minutes.” | 刚发送校验码 |
| 校验码发送说明 | “Code sent to {phone}. It is valid for {minutes} more minutes.” | 重新打开弹窗接着填写 |
| 送达说明 | “Delivery is being confirmed. If you receive the code, enter it below.” | 无法确认短信是否送达 |
| 校验码提示 | “Enter the 6-digit code.” | 手机号，校验码不是 6 位数字 |
| 手机号弹窗按钮 | “Verify and link” | 填写校验码步骤 |
| 手机号弹窗按钮 | “Use a different number” | 填写校验码步骤，账号还没有手机号 |
| 验证手机号失败 | “Account login is frozen” | 账号被封禁登录 |
| 验证手机号失败 | “Enter a valid United States phone number” | 系统判定号码无效 |
| 验证手机号失败 | “A different login phone number is already linked. Contact support to change it.” | 账号已有另一个手机号 |
| 验证手机号失败 | “This phone number is already verified.” | 手机号已验证 |
| 验证手机号失败 | “Phone number is already registered” | 号码已属于其他账号 |
| 验证手机号失败 | “Too many SMS requests. Wait before requesting another code.” | 超过发送限制 |
| 验证手机号失败 | “Unable to send the SMS code. Please try again later.” | 短信服务商拒绝发送 |
| 验证手机号失败 | “The code is incorrect or no longer valid.” | 校验码错误或不可用 |
| 验证手机号失败 | “The code has expired. Request a new code.” | 校验码已过期 |
| 验证手机号失败 | “Too many incorrect attempts. Request a new code.” | 第 5 次输错及之后 |
| 验证手机号成功 | “Phone number verified and linked” | 设置页中验证成功 |
| 验证后刷新失败 | “Unable to load your settings” | 验证成功但刷新设置失败 |
| 请求失败 | “Unknown error” | 玩家端没有系统返回原因的文案 |
| 请求失败 | “Connection failed. Please check your connection and try again.” | 网络中断 |
| 短信 | “Your {siteName} verification code is {code}. It expires in 10 minutes. Do not share this code.” | 发送手机号校验码 |
| 绑定邮箱的邮件主题 | “Your {siteName} verification code” | 发送邮箱校验码 |
| 绑定邮箱的邮件正文第 1 段 | “Your {siteName} verification code is {otp}.” | 发送邮箱校验码 |
| 绑定邮箱的邮件正文第 2 段 | “Enter it in Settings to link this email to your account. It expires in 10 minutes. If you did not request it, ignore this email.” | 发送邮箱校验码 |
| 确认修改的邮件主题 | “Confirm your {siteName} email change” | 修改已验证的邮箱 |
| 确认修改的邮件正文 | “You requested to change your {siteName} email to {newEmail}.”“Confirm this request using the link below. We will then send a verification link to your new address.”、确认链接、“This link expires in one hour. If you did not request this change, ignore this email.”，各段之间空一行 | 修改已验证的邮箱 |
| 验证新邮箱的邮件主题 | “Verify your {siteName} email” | 向新邮箱发送验证链接 |
| 验证新邮箱的邮件正文 | “Verify your {siteName} email using the link below.”、验证链接、“This link expires in one hour. If you did not request this email, ignore it.”，各段之间空一行 | 向新邮箱发送验证链接 |
| 语言弹窗字段 | “Language / 语言” | 后台账号打开语言弹窗 |
| 规则页页头标题 | “Rules” | 始终 |
| 规则页标题上方 | “Account bonus” | 始终 |
| 规则页标题 | “{activity} rules” | 始终，`{activity}` 为“Account bonus” |
| 规则页提示 | “Sign in to see your current limits and rewards.” | 没有玩家账号 |
| 规则页提示 | “Loading current rules…” | 读取中 |
| 规则页提示 | “Rules could not be loaded. Please retry.” | 读取失败 |
| 规则页重试按钮（读屏） | “Retry” | 读取失败 |
| 规则页提示 | “No current offer is available.” | 没有奖励项 |
| 规则页小节标题 | “How to join”“Rewards”“Wagering requirement” | 有奖励项 |
| 规则页奖励项名称 | “Email”“Phone number”“Login password” | 对应奖励项启用 |

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 系统支持保存和删除收款账号（R12），法币提现只使用玩家保存的收款账号，但玩家端没有保存、查看或删除收款账号的入口，玩家无法完成法币提现需要的设置。玩家端也没有收款账号格式错误（PayPal 邮箱、银行账号、路由号）的提示文案 | 未决定 |
| 用邮箱注册的账号，邮箱为未验证状态（[注册与登录](../注册与登录/README.md) R3），但设置页的 **Email** 行不显示验证状态，玩家端也没有验证已有邮箱的入口；手机号可以在 **Phone** 行验证 | 未决定 |
| 绑定邮箱第二步点击 **Resend code** 失败时，错误提示挂在已隐藏的邮箱输入框上，玩家看不到任何提示，倒计时也不开始 | 未决定 |
| 设置读取失败后点击 **Retry** 再次失败时，提示“Unable to save. Please try again.”，说的是保存而不是读取 | 未决定 |
| 同一种手机号格式错误有三种文案：设置页和提现弹窗为“Enter a valid US phone number.”，登录注册弹窗为“Enter a valid US phone number. Canadian and other +1 numbers are not supported.”，系统返回“Enter a valid United States phone number” | 未决定 |
| 账号已保存的手机号不是有效的美国号码时，手机号弹窗的输入框为空且不能修改，玩家无法验证，也就无法提现 | 未决定 |
| **Withdrawal password** 行始终显示“Unavailable”，打开后只有“Withdrawal password setup is not available yet.”，玩家端没有提现密码功能 | 未决定 |
| 账户页快捷入口 **Rewards** 打开 Promotions 页 `/promotions`，与奖励记录页 `/account/rewards`（标题“Rewards history”）名称相近，容易混淆 | 未决定 |
| 修改邮箱的确认链接或验证链接无效、过期时，浏览器回到设置页，但设置页不显示任何错误 | 未决定 |
| 绑定邮箱和游客账号设置密码后，玩家端自动领取对应奖励；验证手机号后不自动领取，玩家还要点击 **Claim** | 未决定 |
| 玩家没有邮箱也没有已验证的手机号时，登录密码奖励显示“+{amount} bonus · Link email first”，但验证手机号同样满足设置密码的条件 | 未决定 |
| 页头头像菜单的代码还在，但玩家端始终按手机版式显示，菜单不显示（R2）；菜单中退出登录的文字为“Logout”，与账户页的“Log out”不一致 | 未决定 |

## 不做

- 玩家端不能修改头像，头像由系统在注册时分配。
- 玩家不能自行更换或解绑已保存的手机号，手机号弹窗提示联系客服更换。
- 玩家端不提供解绑邮箱和注销账号。
- 玩家端不提供提现密码。
- 网站语言只对后台账号开放，玩家和游客账号始终使用英文界面。
- 运营在后台修改玩家资料不在本篇，见[会员详情](../../会员运营/会员详情/README.md)。
- 账户预览页只供开发和设计核对外观，不对玩家开放。
