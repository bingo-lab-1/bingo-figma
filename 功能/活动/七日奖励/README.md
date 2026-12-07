# 七日奖励

玩家用一笔达到门槛的充值开启一轮七日奖励，之后每个业务日领取一份固定彩金；运营在后台配置门槛、七份奖励和漏领处理方式，并查看每一轮的进度和领取结果。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | `/seven-day-rewards`；首页轮播图、浮窗区、活动入口和 Promotions 页中跳转活动为七日奖励的入口；首页的七日奖励弹窗 |
| 后台入口 | **活动管理 > 七日奖励** |
| 核对基线 | 2026-12-07；玩家端 feat/us-ui-dev@52552bff；后台 main@80ba9b7d；后端 main@2f7a9d1c |

## 目标

- 玩家用一笔达到门槛的充值开启一轮，之后每个业务日领取一份固定彩金，七份领完这一轮结束。
- 运营设置门槛、七份奖励的金额和打码倍数、漏领处理方式，以及正常结束后能否再次参与；门槛为 0 时玩家不充值也能参与。
- 每一轮锁定开启时的配置，之后修改配置或停用活动不影响已开始的一轮。
- 系统保证每个玩家每个业务日最多领取一份，同一请求不重复发奖，发放失败的奖励下一个业务日重新开放。
- 运营查看每一轮的进度、每份奖励的状态和每次领取的资金结果。

## 背景

七日奖励是 **活动管理** 下的一个活动，与[每日签到](../每日签到/README.md)、[每日挑战](../每日挑战/README.md)相互独立，玩家可以同时参加。玩家的一笔充值折合 USD 达到门槛时，系统为玩家开启一轮；一轮有 7 份固定奖励，按业务日逐份开放，业务日按美东时间划分。奖励金额不随充值金额和 VIP 等级变化，领取不要求当天充值或投注，奖励到账后才产生打码要求。

本文的用词：

- 一轮：玩家从开启到结束的一次七日奖励，后台称为轮次。
- 份：一轮中的一份日奖，按顺序称为第 1 至第 7 份。
- 开启（激活）：一笔达标充值或第一次免费领取为玩家建立一轮。达标充值指一笔到账的充值折合 USD 不低于最低单笔充值金额。
- 开放日：当前一份可以领取的业务日。

## 前提

- 运营有“查看七日奖励”权限才能打开配置页和记录页。**保存** 需要“保存七日奖励草稿”和“发布七日奖励配置”两个权限，**启用** 和 **停用** 需要“启停七日奖励”权限，没有权限时对应按钮不显示；没有“保存七日奖励草稿”权限时，字段不可编辑。页面打开后权限被收回时，操作被拒绝并提示“无权执行七日奖励操作”。权限的分配见[后台账号与权限](../../后台管理/后台账号与权限/README.md)。
- USD 在 **财务管理 > 币种管理** 中的状态为“正常”。否则 **奖励币种** 没有可选项，配置无法保存。币种规则见[支付通道与币种](../../资金/支付通道与币种/README.md)。
- 玩家有账号。访客打开七日奖励页时，系统自动为其创建游客账号；游客账号与其他玩家账号按同样的规则参与和领取。账号规则见[注册与登录](../../账号/注册与登录/README.md)。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 基础设置与参与门槛 | 作为运营，我想设置门槛、奖励币种、漏领处理和能否再次参与，以便确定活动的通用规则 | 必须 | 活动名称和活动说明在玩家端不显示 |
| R2 | 七份固定日奖 | 作为运营，我想为七份奖励分别设置金额和打码倍数，以便控制每天的奖励 | 必须 | 无 |
| R3 | 保存和生效 | 作为运营，我想保存配置并查看当前生效的版本，以便调整之后开启的一轮 | 必须 | 下一个业务日 00:00 生效，每个业务日最多保存一次 |
| R4 | 启用和停用 | 作为运营，我想启用或停用活动，以便控制玩家能否开启新的一轮 | 必须 | 下一个业务日 00:00 生效，已开始的一轮照常进行 |
| R5 | 充值开启一轮 | 作为玩家，我想一笔充值达到门槛后自动开启一轮，以便开始领取奖励 | 必须 | 多笔不累计，不限首充 |
| R6 | 免费参与 | 作为运营，我想门槛为 0 时玩家不充值也能参与，以便用七日奖励吸引玩家每天回访 | 应该 | 第一次领取时开启一轮 |
| R7 | 业务日和开放日 | 作为运营，我想系统按美东时间的业务日逐份开放奖励，以便每个玩家每天最多领一份 | 必须 | 跨轮也算 |
| R8 | 领取奖励 | 作为玩家，我想在开放日领取当前一份奖励，以便获得彩金 | 必须 | 不要求当天充值或投注 |
| R9 | 漏领处理 | 作为运营，我想选择漏领后中断、跳过还是保留，以便控制漏领的后果 | 必须 | 每一轮按开启时的方式处理 |
| R10 | 轮次结束和再次参与 | 作为玩家，我想一轮结束后按规则再开一轮，以便继续领取奖励 | 必须 | 正常结束后能否再参与按开启时的配置 |
| R11 | 充值退款或拒付 | 作为运营，我想开启一轮的充值退款后终止这一轮，以便奖励只发给有效充值 | 应该 | 已受理的领取照常发放 |
| R12 | 奖励入账和打码要求 | 作为运营，我想系统把奖励计入彩金并生成打码要求，以便奖励按规则使用 | 必须 | 发放失败的一份下一个业务日重新开放 |
| R13 | 重复请求和处理中 | 作为玩家，我想重复提交同一请求时不重复领取也不丢失结果，以便网络异常后安全重试 | 必须 | 无 |
| R14 | 七日奖励页 | 作为玩家，我想在七日奖励页看到七份奖励、今天的状态和领取按钮，以便知道今天能领什么 | 必须 | 含未登录、读取失败和活动停用时的显示 |
| R15 | 到账回执和奖励详情 | 作为玩家，我想奖励到账时看到回执并查看详情，以便确认奖励到账 | 应该 | 无 |
| R16 | 活动规则和客服入口 | 作为玩家，我想查看活动规则并联系客服，以便了解规则和解决问题 | 可以 | 规则按玩家这一轮的配置显示 |
| R17 | 入口和提示点 | 作为玩家，我想从首页进入七日奖励页，并在能领奖时看到提示点，以便及时领取 | 应该 | 入口的配置见首页 |
| R18 | 参与与领取记录 | 作为运营，我想按玩家、充值和状态查询每一轮，以便掌握活动的参与情况 | 应该 | 无 |
| R19 | 轮次明细 | 作为运营，我想查看一轮的每份奖励、每次领取和开启依据，以便核对发奖 | 应该 | 无 |
| R20 | 开发预览页 | 作为运营，我想开发环境提供只用模拟数据的预览页，以便验收各种状态的界面而不产生真实奖励 | 可以 | 只在开发环境可用 |

### R1 基础设置与参与门槛

运营在 **活动管理 > 七日奖励** 的 **基础设置与参与门槛** 卡片中填写活动的通用规则。

页面规则如下：

- 页面标题为“七日奖励”，右侧的 **参与与领取记录** 打开七日奖励记录页（R18）。
- 标题下方固定显示状态栏：**活动状态**（“已启用”或“已停用”）、**停用** 或 **启用**（R4）和 **保存**（R3）。状态栏说明为“保存和启停都立即生效；已开始的轮次按原配置处理。”。
- 状态栏下方的提示框依次显示：
  1. “业务时区 {timeZone}（{offset}）；当前业务日 {businessDate}。”，例如 业务时区 America/New_York（GMT-5）；当前业务日 2026-12-07。
  2. 页面输入与已保存的配置不同时：“有未保存修改，当前运行配置不变。”
  3. 页面拿到的配置版本比当前输入所基于的版本新时（例如启停后，系统返回了其他运营刚保存的配置）：红色的“配置版本已更新，当前输入已保留。请载入最新配置后核对，避免覆盖其他修改。”和 **载入最新配置**（R3）。
  4. “启停只影响本活动的新参与，已开始的轮次照常进行。”
- 有已生效的配置时，提示框下方显示可展开的“查看当前生效配置”，展开后显示 **当前生效配置** 卡片（R3）。
- 打开页面时系统读取配置：读取中显示“正在读取签到配置…”；读取失败时显示失败原因（没有原因时为“配置读取失败”）和 **重试**。页面已显示配置后再次读取失败时，页面上方显示失败原因和 **重试**，配置照常显示。
- 没有“保存七日奖励草稿”权限，或保存、启停、载入最新配置进行中时，所有字段不可编辑。
- 字段失去焦点时校验这个字段，提示显示在字段下方；点击 **保存** 时校验全部字段（R3）。

字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **活动名称** | 活动的名称；玩家端不显示，玩家端标题固定为“7-Day Rewards” | 是 | “七日奖励” | 最多输入 40 个字符，保存时去掉首尾空格；为空时提示“活动名称须为1–40个字符” |
| **最低单笔充值金额（USD）** | 开启一轮需要的单笔充值金额，按充值折合的 USD 比较（R5）；为 0 时为免费参与（R6） | 是，标签不带必填标记 | 无 | 0 或正数，最多 8 位小数，最多输入 64 个字符，接受普通小数和科学计数法；字段下方说明“填 0 表示无需充值，玩家首次领取时开启七日奖励。”“不限首充；多笔不累计，赠金和人工充值不计。金额最多 8 位小数。”；保存时为空提示“请输入非负数，0表示免费参与”，不是有效数字或为负数时提示“请输入非负有效数字，0表示免费参与”，超过 8 位小数时提示“最多支持8位小数”，数值过大时提示“数值超出支持范围” |
| **奖励币种** | 奖励发放的币种 | 是 | USD | 只列出状态为“正常”的 USD，选项显示币种代码，占位“请选择币种”；只有 USD 一个选项且已选中时不能修改，下方说明“奖励币种暂只支持 USD，不可更改。”；没有选择或所选币种不可用时提示“请选择有效奖励币种” |
| **漏领处理** | 玩家漏领一份奖励时的处理方式，规则见 R9 | 是 | “中断结束，新的达标充值重开” | 单选：“中断结束，新的达标充值重开”“跳过当日奖励，次日继续”“保留当前奖励，直到七份领完”。下方说明随选项变化，依次为“例如第 2 份漏领，本轮结束；结束后须用新的达标充值重开。”“例如第 2 份漏领，该份失效，次日开放第 3 份。”“例如第 2 份未领，十天后仍领第 2 份，无整轮到期日；本轮结束前不会另开一轮。” |
| **正常结束后可再次参与** | 开关；一轮正常结束后，玩家能否再开新的一轮，规则见 R10 | 否 | 关闭 | 开或关；下方说明“允许重复参与仍需结束后的新充值；中断或退款终止后重开不受此开关限制。进行中充值不会重置或另开一轮。” |
| **活动说明** | 运营填写的说明；玩家端不显示，只在 **当前生效配置** 和轮次明细（R19）中显示 | 否 | 无 | 最多输入 4000 个字符；超出时提示“活动说明最多4000个字符” |

### R2 七份固定日奖

运营在 **七份固定日奖** 卡片中为第 1 至第 7 份奖励分别填写彩金金额和打码倍数。

卡片说明为“每业务日最多主动领取一份，跨轮也受限；打码义务在奖励到账后产生。彩金金额的小数位不超过奖励币种的金额小数位；打码倍数最多 2 位。”。卡片规则如下：

- 每份奖励一行，行首显示“第 {n} 份”，之后是 **彩金金额**、**打码倍数** 和“需完成流水：{wagering}”。`{wagering}` 为彩金金额 × 打码倍数；任一项为空或无效时显示“待填写”。
- 卡片底部显示“本轮奖励总额：{total} {currency}”。`{total}` 为七份彩金金额之和，有一份为空或无效时显示“待填写”；`{currency}` 为奖励币种。
- 后台固定为 7 份，运营不能增减。

字段如下（每份各一组）：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **彩金金额** | 这一份奖励的金额，按奖励币种发放 | 是 | 无 | 大于 0，小数位数不超过奖励币种的金额小数位，最多输入 64 个字符；保存时为空提示“请输入大于0的数值”，不是有效数字或为 0 时提示“请输入大于0的有效数字，原值及规范值最多64个字符”，小数位数过多时提示“最多支持{scale}位小数”（`{scale}` 为奖励币种的金额小数位），数值过大时提示“数值超出支持范围” |
| **打码倍数** | 这一份奖励的打码要求相对奖励金额的倍数 | 是 | 无 | 大于 0，最多 2 位小数，最多输入 64 个字符；为空、无效或为 0 时的提示同 **彩金金额**，超过 2 位小数时提示“最多支持2位小数” |

### R3 保存和生效

运营点击 **保存** 后，系统校验整份配置并生成新版本，新版本在下一个业务日 00:00（美东时间）生效。每个业务日最多保存一次。

保存流程如下：

1. 页面拿到了更新的配置版本（R1 提示框显示红色的版本更新提示）时，点击 **保存** 不提交，提示“配置已更新，当前输入已保留，请载入最新配置后核对”。
2. 页面校验全部字段。有问题时不提交，字段下方显示提示，并提示“请补齐并修正必填配置”。
3. 校验通过后提交。提交期间按钮显示“保存中…”，**保存** 和 **启用**、**停用** 不可点击，字段不可编辑。
4. 系统按下面的顺序再次校验，不通过时提示系统返回的原因，页面保留当前输入。
5. 保存成功后提示“配置已保存，立即生效”，输入框更新为系统保存的值。没有收到系统返回的配置时提示“保存失败，未收到配置版本”。
6. 系统在 **系统管理 > 操作日志** 记一条日志，操作描述为“七日奖励 save”。

系统按以下顺序校验，遇到第一个不通过的条件即提示：

1. 运营没有“保存七日奖励草稿”或“发布七日奖励配置”权限时，提示“无权执行七日奖励操作”。
2. 页面打开后其他运营保存过配置时，提示“配置已变化，请重新加载后核对”。
3. 奖励币种不是 USD 时，提示“奖励币种暂只支持 USD”；USD 不存在或状态不是“正常”时，提示“奖励币种 USD 未开通或已停用”。
4. 依次检查最低单笔充值金额、每一份的彩金金额和打码倍数：不是数字、为负数、彩金金额或打码倍数为 0、小数位数过多或数值过大时，提示“{fieldName}须为普通十进制或科学计数法的合法正数，最多 {scale} 位小数且不得超过金额上限”。`{fieldName}` 依次为“最低充值金额”“第 {n} 天日奖”“第 {n} 天打码倍数”，`{scale}` 分别为 8、奖励币种的金额小数位和 2。按普通小数写出后超过 64 个字符时，提示“{fieldName}规范后不得超过 64 字符”。
5. 活动名称为空或超过 40 个字符时，提示“活动名称须为 1–40 字符”。
6. 漏领处理不是三种之一、日奖不是 7 份、活动说明超过 4000 个字符时，分别提示“请选择漏领模式”“须完整配置七份日奖”“币种或活动说明不合法”。
7. 门槛、彩金金额或打码倍数为空，或某一份的彩金金额 × 打码倍数大于或等于 10^30、打码倍数大于或等于 10^18 时，提示“充值门槛须为非负数（0 表示免费参与），七份日奖及倍数须为合法正数；倍数最多两位小数，金额不得超过币种精度”。
8. 当天已保存过、新版本还没生效时，提示“已有待生效版本”。

保存后的生效规则如下：

- 每次保存生成一个新版本，从下一个业务日 00:00（美东时间）起生效。生效前，玩家端显示的门槛和奖励、新开启的一轮都按当前生效的版本。
- 新版本生效前，后台不显示这个待生效的版本，也不能修改或撤销；**当前生效配置** 仍显示原版本，再次保存提示“已有待生效版本”。
- 新开启的一轮使用开启时已生效的版本（R5、R6）。已开始的一轮按开启时锁定的配置处理，不受之后保存的影响。
- 保存不改变活动的启用状态（R4）。

**当前生效配置** 卡片只读，内容如下：

- 标题“当前生效配置”，旁边是“v{version}”和“只读”；下方显示“生效时间：{time}”，格式为 YYYY-MM-DD HH:mm:ss，按业务时区显示。
- 依次显示 **活动名称**、**奖励币种**、**最低单笔充值金额（USD）**、**漏领处理**、**正常结束后可再次参与**（“允许”或“关闭”）和 **活动说明**（为空时显示“—”）。
- 七份奖励的表格，列为 **奖励份数**（“第 {n} 份”）、**彩金金额**（金额和币种）、**打码倍数** 和 **需完成流水**（彩金金额 × 打码倍数和币种）；表格下方为“本轮奖励总额：{total} {currency}”。

载入最新配置的规则如下：

- 运营点击 **载入最新配置** 后弹出确认框：标题“载入最新配置”，内容“将重新读取服务端配置并替换当前输入，未保存的修改会丢弃。此操作不会修改线上配置。”，按钮 **取消** 和 **确认载入**。
- 读取期间按钮显示“读取中…”，两个按钮都不可点击，确认框不能关闭。
- 读取成功后输入替换为系统中的配置，字段提示清空，提示“已载入最新配置”。读取失败时页面上方显示失败原因和 **重试**；系统没有返回配置时提示“配置读取失败，请重试”。

### R4 启用和停用

运营启用或停用活动。启用和停用都在下一个业务日 00:00（美东时间）生效，只影响新的一轮，已开始的一轮照常进行。

操作规则如下：

- 有“启停七日奖励”权限的运营在状态栏看到按钮：活动为“已启用”时显示 **停用**，为“已停用”时显示 **启用**。活动从未启用过时为“已停用”。
- 活动为“已停用”且当前没有已生效的配置时，**启用** 不可点击，悬停提示和状态栏下方显示“请先保存完整配置，再启用活动”。配置在保存后的下一个业务日才生效，所以第一次保存的当天 **启用** 也不可点击。
- 点击后弹出确认框，确认框只有确认按钮和右上角的关闭按钮，提交期间确认按钮不可点击。确认框的内容如下：

| 操作 | 标题 | 说明 | 按钮 |
| --- | --- | --- | --- |
| 停用 | “停用活动” | “立即生效：不再开新轮，已开始的轮次照常进行。只影响本活动。” | **确认停用** |
| 启用 | “启用活动” | “立即生效：启用后到账的充值可开新轮，停用期间到账的充值不补开。只影响本活动。” | **确认启用** |

- 成功后确认框关闭，按当前已生效的状态提示“活动已启用”或“活动已停用”：启停要到下一个业务日才生效，所以点击 **启用** 后提示“活动已停用”，点击 **停用** 后提示“活动已启用”。没有收到系统确认时提示“未收到启停确认，请刷新核对”。失败时提示原因，确认框保持打开。

系统按以下顺序处理：

1. 运营没有“启停七日奖励”权限时，提示“无权执行七日奖励操作”。
2. 已提交的启停还没生效时，提示“已有待生效启停，请生效后再操作”。
3. 活动已是目标状态时，启用提示“活动已开启”，停用提示“活动已关闭”。
4. 启用时，到下一个业务日 00:00 还没有生效的配置，提示“请先保存完整配置”。
5. 系统记录这次启停，生效时间为下一个业务日的 00:00（美东时间），并在 **系统管理 > 操作日志** 记一条日志，操作描述为“七日奖励 switch”。

生效前，后台的 **活动状态** 保持原状态，按钮也不变；后台不显示待生效的启停，也不能撤销。

停用生效后的规则如下：

- 系统不再开启新的一轮：停用期间到账的充值不开启一轮，之后重新启用也不补开（R5）；免费参与不能开始（R6）。
- 已开始的一轮照常开放、领取和推进，漏领照常处理；停用的日子不是豁免日（R7）。
- 七日奖励页显示“New participation is closed. Existing rounds continue under their original terms.”，没有一轮的玩家看到的充值按钮不可点击（R14）。
- 首页 **活动入口** 和 **Promotions 活动页** 不显示七日奖励的入口（R17）。

### R5 充值开启一轮

活动启用期间，玩家一笔到账的充值折合 USD 不低于最低单笔充值金额时，系统自动为玩家开启一轮，玩家不需要报名。

充值的统计规则如下：

- 统计真实支付、链上入金和计入充值的人工加款，见[充值](../../资金/充值/README.md)。人工商品单不是充值，不开启一轮。
- 只统计活动第一次启用生效之后到账的充值。
- 系统按到账时间逐笔判断，每笔单独折合 USD 后与门槛比较，多笔不累计；不要求是首次充值。
- 付款时间还没核实的充值，核实后再判断。

系统对每笔充值按以下顺序判断，遇到第一个满足的条件即得出结果：

1. 充值到账时活动为停用：不开启。
2. 充值到账时没有已生效的配置：不开启。
3. 充值到账时生效的配置为免费参与（门槛为 0）：不开启，免费参与的规则见 R6。
4. 这笔充值还没完成 USD 换算：这笔和这名玩家之后的充值都等换算完成后再判断。
5. 折合 USD 低于门槛：不开启。
6. 充值到账时账号处于[封禁](../../会员运营/封禁/README.md)状态：不开启。
7. 玩家有一轮正常结束且不允许再次参与（R10）：不开启。
8. 玩家最近的一轮还没结束，或这笔充值的到账时间不晚于最近一轮的结束时间：不开启。这笔充值不会留到以后再用。
9. 账号现在处于封禁状态：等解除封禁后再判断。
10. 其他情况：开启一轮。

开启一轮的规则如下：

- 这一轮使用充值到账时已生效的版本（同时有多个已生效的版本时用最新的一个），锁定门槛、奖励币种、七份奖励的金额和打码倍数、漏领处理，以及正常结束后能否再次参与。之后修改配置或停用活动，不影响这一轮。
- 激活业务日为充值到账的业务日。系统判断时已过了到账的业务日，或玩家当天已领过七日奖励时，第 1 份在判断当天的下一个业务日开放；否则在到账当天开放。
- 开启时这笔充值的净额（到账本金减去已成功冲正的金额，折合 USD）已低于门槛时，这一轮立即退款终止（R11）。
- 系统判断期间，七日奖励页显示“Checking your activation”（R14）。

### R6 免费参与

当前生效的配置的最低单笔充值金额为 0 时，玩家不用充值，第一次领取时系统开启一轮并受理第 1 份。

规则如下：

- 玩家同时满足以下条件时可以开始免费的一轮：活动当前为启用；玩家今天还没领过七日奖励；没有进行中的一轮；没有被禁止再次参与（R10）；账号未被封禁；没有处理中的领取。
- 满足条件时，七日奖励页按当前生效的配置显示七份奖励，第 1 份标“Today”，按钮为“Claim {amount}”（`{amount}` 为第 1 份的金额）。不满足条件，且玩家还没有一轮或最近一轮漏领中断时，页面显示“No deposit required. Claim one reward each business day.”和不可点击的“Start free rewards”。
- 免费参与时充值不开启一轮（R5）。配置从免费参与改为需要充值后，已开始的免费一轮照常按原配置进行。

玩家点击 **Claim {amount}** 后，系统按以下顺序校验，遇到第一个不通过的条件即拒绝：

1. 请求本身无效（R8 第 1 条）或同一请求已受理过（R13）时，按 R8 处理。
2. 领取的不是第 1 份：“The request is invalid. Please refresh and try again.”。
3. 玩家有进行中的一轮：“This reward is no longer available or is being processed.”。
4. 玩家被禁止再次参与：“This round has ended. Its rules do not allow another round.”。
5. 玩家今天已领过七日奖励：“This reward has already been claimed.”。
6. 活动当前为停用，或没有已生效的配置：“This activity is currently closed.”。
7. 当前生效的配置不是免费参与：“Meet the deposit requirement before claiming this sign-in reward.”。

全部通过后，系统按当前生效的版本开启一轮（激活业务日和第 1 份的开放日都是当天），然后按 R8 第 5 条起的规则受理第 1 份。之后任一条件不通过时拒绝领取，这一轮也不开启。免费参与的一轮在后台的 **参与方式** 为“免费参与”，没有激活充值。

### R7 业务日和开放日

一轮的七份奖励按顺序开放，每份从开放日 00:00（美东时间）起可以领取；同一玩家每个业务日最多领取一份七日奖励。

开放规则如下：

- 业务日在美东时间 00:00 切换。
- 第 1 份的开放日见 R5、R6。
- 一份奖励到账后，下一份在到账业务日的下一个业务日开放。领取处理中时下一份不开放；奖励晚到账时，下一份也晚开放。
- 同一玩家每个业务日最多受理一份七日奖励，跨轮也算。例如当天领了上一轮的第 7 份，新的一轮的第 1 份下一个业务日才开放。被拒绝的领取不占用当天的名额，发放失败的领取释放当天的名额（R12）。
- 开放日结束时玩家还没领取的，按漏领处理（R9）。系统在每个业务日 00:00 之后自动推进，玩家不打开页面也照常推进；领取处理中时不推进这一轮。

下面两种业务日是豁免日：不算漏领，开放日顺延到下一个业务日。

- 平台登记为整日故障的业务日。
- 系统整天没有正常运行的业务日。

活动停用的日子、玩家账号被封禁的日子都不是豁免日。

### R8 领取奖励

开放日当天，玩家在七日奖励页或七日奖励弹窗中点击 **Claim {amount}** 领取当前一份奖励。领取不要求当天充值或投注。

玩家能领取的条件：账号未被封禁；没有处理中的领取；没有被禁止再次参与；有进行中的一轮；今天还没领过七日奖励；当前一份的开放日是今天。活动停用不影响已开始的一轮的领取。

系统按以下顺序校验，遇到第一个不通过的条件即拒绝，七日奖励页的状态区块下方显示对应提示：

1. 请求标识为空或过长，或领取的份数不在 1 至 7 之间：“The request is invalid. Please refresh and try again.”。
2. 同一请求标识已受理过：返回首次结果，不再往下校验；请求标识已用于其他轮次或其他份时提示“This request ID was used for another action. Please refresh and try again.”（R13）。
3. 没有指定轮次：按 R6 开始免费的一轮。
4. 同一轮的同一份已有处理中或已到账的领取：返回那次领取，不重复受理。
5. 这一轮不存在或已结束：“This round has ended. Please refresh to view the current round.”。
6. 开启这一轮的充值净额已低于门槛：这一轮退款终止（R11），提示“The qualifying deposit no longer meets the requirement. Unaccepted rewards in this round have ended.”。免费的一轮不检查。
7. 账号处于封禁状态：“Your account is currently restricted from participating or claiming rewards.”。
8. 玩家在奖励币种的钱包状态不是“正常”：“The reward wallet is currently unavailable.”。玩家还没有这个钱包时不拒绝。
9. 当前一份的开放日不是今天，或领取的不是当前一份：“Your sign-in progress is being updated. Please try again shortly.”。
10. 玩家今天已受理过一份七日奖励：“This reward has already been claimed.”。
11. 这一份不是待领取：“This reward is no longer available or is being processed.”。

全部通过后系统受理领取：这一份变为资金处理中，领取记下这一份的金额、币种和打码倍数，然后发放（R12）。网络中断时提示“Connection failed. Please check your connection and try again.”；玩家的会话已失效时提示“Please sign in”。

### R9 漏领处理

开放日结束时玩家还没领取当前一份，系统按这一轮锁定的漏领处理方式处理。豁免日不算漏领（R7）。

| 漏领处理 | 漏领后 |
| --- | --- |
| “中断结束，新的达标充值重开” | 这一轮在漏领那天的下一个业务日 00:00 结束，结束原因为“漏领中断”；没领的奖励全部失效，原因为“漏领中断”。玩家之后用新的达标充值开启新的一轮（R10） |
| “跳过当日奖励，次日继续” | 漏领的一份记为“漏领跳过”，不能补领；下一份在下一个业务日开放。第 7 份漏领时，这一轮在第 7 份开放日的下一个业务日 00:00 正常结束（R10） |
| “保留当前奖励，直到七份领完” | 漏领的一份保留，玩家之后任一业务日都能领取；这一轮没有到期日，七份领完之前不会开启新的一轮 |

- 漏领处理在开启时锁定，之后修改配置不影响已开始的一轮。
- 七日奖励页的七日格子中，跳过的一份显示“Missed”，失效的一份显示“Expired”（R14）。

### R10 轮次结束和再次参与

一轮结束后，玩家按这一轮锁定的规则开启新的一轮；同一时间每个玩家最多有一轮在进行中。

一轮在以下情况结束：

| 情况 | 结束原因 | 结束时间 |
| --- | --- | --- |
| 第 7 份到账 | 正常结束 | 到账时 |
| 跳过模式下第 7 份漏领 | 正常结束 | 第 7 份开放日的下一个业务日 00:00 |
| 中断模式下漏领 | 漏领中断 | 漏领那天的下一个业务日 00:00 |
| 开启这一轮的充值净额低于门槛 | 激活充值退款或拒付（退款终止） | 系统发现时 |

再次参与的规则如下：

- 一轮正常结束，且这一轮锁定的 **正常结束后可再次参与** 为关闭时，玩家被永久禁止开启新的一轮：之后的充值不开启，免费参与也不能开始。之后修改配置也不解除。后台轮次明细的 **已锁定禁止重复** 显示“是”（R19）。
- 正常结束且允许再次参与，或漏领中断、退款终止后，玩家用这一轮结束之后到账的新达标充值开启新的一轮（R5）；免费参与时，玩家领取第 1 份即开始新的一轮（R6）。
- 进行中的一轮期间到账的充值不重置、不推进这一轮，也不留给下一轮。
- 已结束的一轮中没领取的奖励不再发放。

### R11 充值退款或拒付

开启一轮的充值因退款或拒付被冲正、净额低于这一轮锁定的门槛时，系统终止这一轮。

规则如下：

- 净额 = 这笔充值的到账本金 − 已成功冲正的金额，折合 USD。系统自动核对进行中的每一轮，玩家领取时也核对（R8）。
- 净额低于门槛时，这一轮退款终止：结束原因为“激活充值退款或拒付”，待领取的奖励全部失效。
- 已受理的领取照常发放，已到账的奖励不扣回。
- 退款终止后，玩家用之后到账的新达标充值开启新的一轮。
- 免费参与的一轮不检查净额。
- 后台记录中 **激活净额（USD）** 显示最近一次核对的净额（R18）。

### R12 奖励入账和打码要求

受理后，系统把这一份奖励计入玩家在奖励币种（USD）钱包的彩金，并按这一份的打码倍数生成打码要求。

入账规则如下：

- 玩家没有该币种的钱包时，系统自动创建。
- 系统为每笔奖励记一笔账变，类型为“彩金发放”，后台 **会员管理 > 账变记录** 的 **备注** 列显示“七日奖励第 {n} 份”，玩家端名称为“7-Day Rewards”，见[交易与投注记录](../../资金/交易与投注记录/README.md)。
- 打码要求 = 奖励金额 × 打码倍数。每一份的打码倍数都大于 0，所以每笔奖励都有打码要求。打码要求的完成规则见[打码](../../资金/打码/README.md)。
- 到账后，第 1 至第 6 份的下一份在到账业务日的下一个业务日开放（R7）；第 7 份到账后这一轮正常结束（R10）。
- 受理后账号被封禁或充值退款，已受理的领取照常发放。这一轮已退款终止时，奖励到账后这一轮不再推进。
- 玩家在[奖励记录](../奖励记录/README.md)中查看已到账的七日奖励。

发放失败的规则如下：

- 资金处理确认失败时，这次领取记为“处理失败”，这一份恢复待领取，原因为“资金处理失败”，在确认失败的下一个业务日重新开放；当天的领取名额释放，但当天不能再领这一份。这一轮已退款终止时，这一份失效。
- 发放结果未知时，领取保持资金处理中，系统稍后重新发放。
- 发放失败不算漏领，也不提前开放下一份。七日奖励页显示发放失败的状态（R14）。

### R13 重复请求和处理中

同一次领取请求无论提交多少次，系统只受理一次，并返回首次结果。

规则如下：

- 玩家端为每次领取生成一个请求标识，按玩家账号保存在当前浏览器中。再次领取同一份奖励时沿用这个标识；上一次领取处理失败后再领时生成新的标识；玩家关闭到账回执时丢弃。
- 保存的请求还没有确认结果时，七日奖励页按处理中显示（R14），领取按钮不可点击，页面不发出新的领取。
- 系统收到同一玩家已受理过的请求标识时，返回首次结果，不重复受理。同一请求标识用于其他轮次或其他份时，提示“This request ID was used for another action. Please refresh and try again.”。
- 同一轮的同一份已有处理中或已到账的领取时，系统返回那次领取。
- 同一玩家同时提交多个领取时，系统逐个处理，每个业务日只受理一个（R7）。
- 领取处理中时，七日奖励页显示“Confirming your reward”“Your claim is being processed. Please wait for the result.”和不可点击的“Confirming…”，系统不推进这一轮（R7）。

### R14 七日奖励页

七日奖励页按顺序显示横幅、七日格子、状态区块、领取条件、**Rules** 和 **Contact support**。

页面规则如下：

- 页头左侧是返回按钮：从其他页面进入时返回上一页，直接打开时返回首页。页头标题为“7-Day Rewards”，右侧 **History** 打开奖励记录页 `/account/rewards?type=sevenDayRewards`，筛选为七日奖励。页面不显示底部导航栏。
- 访客打开页面时，系统自动为其创建游客账号，游客账号视为已登录。会话恢复中或游客账号创建中时，页面显示骨架屏。游客账号创建失败时，页面按未登录显示。
- 页面定期刷新七日奖励的状态；有保存的请求时，更频繁地核对这个请求的结果。
- 页面显示的配置：玩家有一轮、且现在不是可以开始免费一轮的情况时，按这一轮锁定的配置；否则按当前生效的配置。
- 页面上的金额都按 USD 显示，保留 2 位小数，例如 $1.50；横幅、七日格子和门槛 `{minimum}` 中的金额从 100 万起缩写，例如 $1.23M。

页面按以下顺序确定状态，满足第一个条件即显示这个状态：

1. 未登录：游客账号创建失败。
2. 读取失败：读取七日奖励状态失败。
3. 加载中：第一次读取还没完成，显示骨架屏。
4. 处理中：最近的一轮有处理中的领取。
5. 账号受限：账号处于封禁状态。
6. 核对中：活动已启用，当前生效的配置需要充值，玩家没有进行中的一轮、也没有被禁止再次参与，且上一轮结束后有还没判定的充值、已受理还在结算的支付订单，或还在确认的链上入金。
7. 可领取：可以开始免费的一轮（R6）。
8. 退款终止：最近的一轮退款终止。
9. 已结束：最近的一轮正常结束时为轮次完成，漏领中断时为漏领结束。
10. 未开启：玩家还没有一轮。
11. 可领取：满足 R8 的领取条件。
12. 发放失败：当前一份的领取发放失败，等待重新开放。
13. 今天已领取：今天领取的一份已到账。
14. 等待下一份：当前一份的开放日在今天之后。
15. 其他情况按核对中显示。

按上面的顺序应显示可领取、而当前浏览器提交的领取还在提交或确认中时，页面显示处理中。

横幅从上到下显示 5 行：

| 行 | 内容 |
| --- | --- |
| 第 1 行 | 有配置时为“{amount} IN”，`{amount}` 为七份奖励的合计；没有配置时为“7 daily rewards” |
| 第 2 行 | “7 DAYS” |
| 第 3 行 | 玩家有一轮时为“Day {day} / 7”，`{day}` 为处理中的一份、今天已到账的一份或当前一份；否则为“7 daily rewards”。可以开始免费的一轮时按没有一轮显示 |
| 第 4 行 | 当前状态的标题（见下表）。玩家有一轮且可领取，或处于发放失败时，改为前面带对勾的“Active · {amount} single deposit”，`{amount}` 为开启这一轮的充值折合 USD 的金额；免费的一轮为前面带对勾的“Free reward round active” |
| 第 5 行 | 没有配置时为“Log in to view your eligible offer and round.”；没有一轮时为“{amount} minimum”（`{amount}` 为门槛），免费参与时为“No deposit required. Claim one reward each business day.”；有一轮时为“Activated {date}”，`{date}` 为激活业务日，例如 4 Nov 2026。玩家有一轮且可领取，或处于发放失败时，改为“{amount} minimum”和日期范围，中间用“·”分隔，日期范围为激活业务日至按当前开放日推算的第 7 份开放日，例如 4 – 10 Nov；免费的一轮只显示日期范围。漏领处理为保留时，有一轮的情况下都显示“No round expiry” |

七日格子的规则如下：

- 七份奖励分两行显示，第一行 4 份，第二行 3 份。每格显示“Day {day}”、奖励金额和标记。
- 标记：今天开放、待领取的一份显示“Today”，格子为金色；处理中的显示“Pending”；漏领跳过的显示“Missed”；已失效的显示“Expired”。其他显示图标：已到账为对勾，读屏文字“Credited”；其他为未开放图标，读屏文字“Upcoming”。
- 状态为核对中、读取失败、未登录、发放失败，或没有配置时，不显示七日格子。

状态区块按状态显示标题、金额、说明和按钮：

| 状态 | 标题 | 金额 | 说明 | 按钮 | 点击后 |
| --- | --- | --- | --- | --- | --- |
| 可领取 | “Available today” | 当前一份的金额；开始免费一轮时为第 1 份的金额 | 无 | “Claim {amount}” | 领取（R8） |
| 处理中 | “Confirming your reward” | 处理中的一份的金额 | “Your claim is being processed. Please wait for the result.” | “Confirming…” | 不可点击 |
| 今天已领取 | “Claimed today” | 今天到账的金额 | “Next claim: {opens}” | “Claimed today” | 不可点击 |
| 等待下一份 | “Your next reward” | 下一份的金额 | “Opens {opens}” | “Opens {opens}” | 不可点击 |
| 未开启 | “Activate your rewards” | 七份奖励的合计 | “One successfully credited deposit of {minimum} or more activates a round. Deposits do not combine.” | “Deposit {minimum} or more” | 打开充值页 `/account/deposit`；活动当前为停用时不可点击 |
| 漏领结束 | “This round has ended” | 不显示 | “A missed reward day ended this round. Remaining unaccepted rewards expired.” | “View activation options” | 打开充值页 |
| 退款终止 | “This round has ended” | 不显示 | “The activating deposit no longer meets this offer’s requirements.” | “View history” | 打开奖励记录页 |
| 轮次完成 | “Round complete” | 这一轮已到账的合计 | “Your confirmed rewards are available in History. A new round requires permission under the original terms and a new qualifying deposit.” | “View history” | 打开奖励记录页 |
| 账号受限 | “Rewards unavailable” | 不显示 | “Your account can’t claim new rewards right now. Accepted requests still reconcile.” | “View rules” | 打开规则页 |
| 核对中 | “Checking your activation” | 不显示 | “Waiting for confirmation of your qualifying deposit or current reward progress.” | “Checking…” | 不可点击 |
| 读取失败 | “Couldn’t load rewards” | 不显示 | “Please check your claim status before trying again.” | “Check status” | 重新读取 |
| 未登录 | “Your seven rewards” | 不显示 | “Log in to view your eligible offer and reward round.” | “Log in” | 打开登录注册弹窗 |

- `{minimum}` 为门槛，`{opens}` 为开放日 00:00（美东时间）按设备所在时区显示的日期和时间，例如 10 Nov 2026, 00:00；不确定时显示“—”。
- 免费参与时，未开启和漏领结束改为显示“No deposit required. Claim one reward each business day.”和不可点击的“Start free rewards”。
- 发放失败时，区块上方显示“Credit not completed”，标题为“Your reward will reopen”，说明为“Your accepted claim could not be credited. The reward is protected and reopens on the next business day, while this round remains eligible.”；下方是“Reward kept”（这一份的金额）、“Reopens”（`{opens}`）和“No bonus was credited. This reward is not treated as missed and the next reward does not open early.”；按钮“Opens {opens}”不可点击，按钮下方是 **History**，打开奖励记录页。
- 活动当前为停用时，按钮下方显示“New participation is closed. Existing rounds continue under their original terms.”。
- 领取被拒绝时，状态区块下方显示 R6、R8 中对应的提示。
- 读取到账回执失败时，状态区块下方显示“Your credit is confirmed. Try loading the receipt again.”，点击重新读取（R15）。

状态区块下方显示两行领取条件，发放失败时不显示：

1. “No daily deposit or wagering required to claim.”；免费参与时为“No deposit required. Claim one reward each business day.”。
2. 按漏领处理显示：跳过为“Missed days expire; the next day continues.”，保留为“Unclaimed rewards stay available; no round expiry.”，中断为“A missed reward day ends this round.”，没有配置时为“Your round’s missed-day rule is fixed at activation.”。

最下方是 **Rules** 和 **Contact support**（R16）。

### R15 到账回执和奖励详情

奖励到账后，七日奖励页弹出到账回执；玩家从回执进入奖励详情页查看这笔奖励。

回执的规则如下：

- 在当前浏览器提交的领取到账后弹出回执。在其他浏览器或设备提交的领取不弹回执。
- 回执显示来源“{activity} · Day {day}”（`{activity}` 为“7-Day Rewards”，`{day}` 为第几份）、标题“Your daily reward is here”、奖励金额和“Credited to your bonus balance”。
- 回执说明：这一轮还在进行中时为“Day {day} is complete. Your next reward opens {opens}.”，否则为“Day {day} is complete.”。
- 玩家点击 **Done** 或关闭按钮（读屏文字“Close”）时，回执关闭，玩家端丢弃保存的请求（R13）。点击 **View reward ›** 时，回执关闭并打开奖励详情页。
- 七日奖励弹窗中领取的回执与此相同，见[通知与弹窗](../../首页与内容/通知与弹窗/README.md)。

奖励详情页 `/seven-day-rewards/reward/{id}` 的规则如下：

- 页头标题为“Reward details”；返回按钮从其他页面进入时返回上一页，直接打开时返回奖励记录页。
- 页面显示带对勾的“Credited”、奖励金额（不带正负号）和“Credited to your bonus balance”，然后是三行：“Reward”为“{activity} · Day {day}”，“Record context”为到账时间（按设备所在时区，例如 10 Nov 2026, 00:00），“Wallet currency”为币种代码。最下方说明“Confirmed Day {day} reward. Opening this receipt does not create another claim.”。
- 只能查看自己已到账、且入账没有被冲正的奖励。奖励不存在或不属于当前玩家时，按读取失败显示。
- 未登录时显示“Log in to view rewards”“Your records are available after you log in.”和 **Log in**，点击打开登录注册弹窗。加载中显示“Loading history…”“Loading your confirmed reward records.”。读取失败时显示“Couldn’t load rewards”“Your confirmed rewards are safe. Try loading the records again.”和 **Try again**，点击重新读取。

### R16 活动规则和客服入口

七日奖励页底部提供 **Rules** 和 **Contact support**。

规则页 `/seven-day-rewards/rules` 的规则如下：

- 规则页的返回按钮：从其他页面进入时返回上一页，直接打开时返回七日奖励页。
- 页头标题为“Rules”，正文上方为“7-Day Rewards”，标题为“{activity} rules”（`{activity}` 为“7-Day Rewards”）。
- 正文分为 9 节，内容按玩家最近一轮锁定的配置填写，玩家没有一轮时按当前生效的配置；读不到配置时显示通用内容。各节的标题和内容见[文案](#文案)。
- 规则页的状态提示按以下顺序显示一个：未登录时为“Sign in to see your current limits and rewards.”；读取失败时为“Rules could not be loaded. Please retry.”和 **Retry**；加载中为“Loading current rules…”；没有配置时为“No current offer is available.”。

玩家点击 **Contact support** 打开[在线客服](../../客服/在线客服/README.md)，并附上 7-Day Rewards 活动卡片。卡片图片优先使用 **Promotions 活动页** 中七日奖励活动的横幅，没有配置时使用七日奖励页的横幅。

### R17 入口和提示点

玩家从首页的活动入口、七日奖励弹窗或直接打开链接进入七日奖励页；能领奖时，首页 **浮窗区** 的入口显示提示点。

规则如下：

- 运营在 **内容管理 > 首页活动配置** 的 **轮播图**、**浮窗区**、**活动入口** 或 **Promotions 活动页** 页签中，把跳转活动选为七日奖励后，玩家端对应位置显示进入七日奖励页的入口。入口的配置见[首页](../../首页与内容/首页/README.md)和[活动中心](../../首页与内容/活动中心/README.md)。
- 活动为停用时（按已生效的最新开关判断），**活动入口** 和 **Promotions 活动页** 不显示七日奖励的入口；**轮播图** 和 **浮窗区** 的入口照常显示。
- **活动弹窗** 页签提供七日奖励弹窗，玩家在弹窗中直接领取今天的奖励，弹出规则和弹窗内容见[通知与弹窗](../../首页与内容/通知与弹窗/README.md)。
- 页头没有七日奖励的入口。
- `/seven-day-rewards/history` 跳转到奖励记录页 `/account/rewards?type=sevenDayRewards`。

首页 **浮窗区** 的七日奖励入口在玩家现在领取能被受理时显示提示点：当前一轮今天的奖励可以领取，或玩家可以开始免费的一轮；账号未被封禁；开启这一轮的充值净额不低于门槛（免费的一轮不检查）；奖励币种的钱包不存在或状态为“正常”。提示点的显示规则见[首页](../../首页与内容/首页/README.md)。

### R18 参与与领取记录

运营点击配置页的 **参与与领取记录**，在七日奖励记录页按条件查询每一轮，列表每行是一轮。

列表规则如下：

- 页面标题为“七日奖励记录”，右侧 **返回配置** 回到配置页。
- 列表按激活时间从新到旧排列。激活时间为开启这一轮的充值的到账时间，免费参与为开始时间。
- 筛选条件和页码记录在页面地址中，刷新页面后保留。每页默认 20 条，可选 20、50、100 条。
- 筛选、查询、分页、加载中、空数据和出错的通用表现见[通用规则](../../通用规则/README.md)。

筛选条件如下：

| 筛选条件 | 类型 | 规则 |
| --- | --- | --- |
| **用户 ID** | 文本 | 玩家的玩家 ID，完全一致才匹配 |
| **激活充值 ID** | 文本 | 开启这一轮的充值的 ID，完全一致才匹配；免费参与的一轮没有激活充值 |
| **轮次状态** | 单选 | “全部”（默认）、“进行中”、“已结束”、“退款终止” |
| **激活日期起** | 日期 | 只显示激活业务日不早于所选日期的一轮，所选日期按美东时间计算 |

列表字段如下：

| 列表字段 | 内容 |
| --- | --- |
| **用户** | 玩家账号名，点击打开[会员详情](../../会员运营/会员详情/README.md)，没有账号名时显示“-”；下方是缩略显示的玩家 ID 和复制按钮，复制成功提示“会员ID已复制”，失败提示“复制失败，请手动复制” |
| **轮次 ID** | 这一轮的编号 |
| **激活业务日** | 格式为 YYYY-MM-DD |
| **奖励进度** | “第 {n} / 7 份”，`{n}` 为当前一份；已结束的一轮为结束时的那一份 |
| **当前份开放日** | 当前一份的开放日，格式为 YYYY-MM-DD |
| **原充值（USD）** | 开启这一轮的充值折合 USD 的金额；免费参与为 0 |
| **激活净额（USD）** | 最近一次核对的充值净额（R11）；免费参与为 0 |
| **状态** | “进行中”“已结束”或“退款终止” |
| **结束原因** | “正常结束”“漏领中断”或“激活充值退款或拒付”；没有结束时显示“—” |
| **操作** | **查看依据与明细**，打开轮次明细（R19） |

### R19 轮次明细

运营点击 **查看依据与明细**，打开 **七日奖励 · 轮次明细** 弹窗，查看一轮的奖励、领取和开启依据。

弹窗规则如下：

- 标题为“七日奖励 · 轮次明细”，说明为“时间按顶栏所选时区显示，日期为业务日。奖励状态与实际资金到账分别展示；长表格可横向滚动。”。时间的格式为 YYYY-MM-DD HH:mm:ss，按后台顶栏所选的时区显示；没有时显示“—”。
- 顶部依次显示 **用户 ID**、**轮次 ID**、**轮次状态**、**激活业务日**、**奖励进度**（“第 {n} / 7 份”）和 **当前份开放日**。玩家 ID 和其他 ID 旁边有复制按钮，复制成功提示“{label}已复制”，`{label}` 为字段名，例如“轮次 ID”。
- 下方是三个页签：“奖励明细（{count}）”“领取流水（{count}）”和“轮次与规则”。
- 两个表格每页默认 10 条，可选 10、20、50 条。没有数据时显示空状态文字和 **返回记录列表**，点击关闭弹窗。
- 运营点击右上角的关闭按钮或弹窗外部时，弹窗关闭。

**奖励明细** 页签每行是一份奖励，没有数据时显示“本轮暂无奖励记录。”：

| 列表字段 | 内容 |
| --- | --- |
| **奖励份额** | “第 {n} 份” |
| **奖励金额** | 这一份的金额 |
| **币种** | 这一轮的奖励币种 |
| **打码倍数** | 这一份的打码倍数 |
| **状态** | “待领取”“资金处理中”“已到账”“漏领跳过”或“已失效” |
| **原因** | 失效或跳过的原因：“正常结束”“漏领中断”“激活充值退款或拒付”或“资金处理失败”；跳过的一份也显示“漏领中断”；没有原因时显示“—” |

**领取流水** 页签每行是一次被受理的领取，没有数据时显示“本轮尚无领取请求。”：

| 列表字段 | 内容 |
| --- | --- |
| **奖励份额** | “第 {n} 份” |
| **资金状态** | “资金处理中”“已到账”或“处理失败” |
| **领取金额** | 受理时记下的金额 |
| **币种** | 奖励币种 |
| **打码倍数** | 受理时记下的打码倍数 |
| **受理业务日** | 格式为 YYYY-MM-DD |
| **受理时间** | 系统受理领取的时间 |
| **到账时间** | 奖励到账或确认发放失败的时间；处理中显示“—” |
| **领取 ID**、**资金流水 ID**、**打码任务 ID** | 编号和复制按钮；没有时显示“-” |
| **核查信息** | 发放失败时为“奖励发放失败”，发放结果未知、等待重新发放时为“奖励发放处理中，请等待结果”，其他情况显示“—” |

**轮次与规则** 页签依次显示以下字段，之后是这一轮锁定的活动说明（为空时不显示）：

| 字段 | 内容 |
| --- | --- |
| **活动名称** | 这一轮锁定的活动名称 |
| **参与方式** | “充值激活”或“免费参与” |
| **配置版本 ID** | 这一轮使用的配置版本，带复制按钮 |
| **奖励币种** | 币种代码 |
| **激活充值 ID**、**充值流水 ID** | 开启这一轮的充值及其账变的编号，带复制按钮；免费参与显示“-” |
| **充值到账时间** | 开启这一轮的充值的到账时间；免费参与为开始时间 |
| **激活门槛（USD）** | 这一轮锁定的门槛 |
| **原充值金额（USD）** | 同列表的 **原充值（USD）** |
| **最新激活净额（USD）** | 同列表的 **激活净额（USD）** |
| **漏领处理** | 这一轮锁定的漏领处理 |
| **允许重复参与** | “允许”或“关闭” |
| **已锁定禁止重复** | “是”或“否”，规则见 R10 |
| **结束原因** | 同列表 |
| **结束时间** | 这一轮结束的时间 |

### R20 开发预览页

预览页 `/seven-day-rewards/preview` 只在开发环境可用，供开发、测试和设计人员用模拟数据查看七日奖励页的各种状态，不读写真实数据，不发奖。

规则如下：

- 只有本地开发环境能打开预览页；其他环境打开时显示页面不存在（404）。
- 页面顶部显示“Isolated preview · no server requests”和场景选择框（读屏文字“Preview scenario”）。场景共 20 个：`available`、`free_active`、`loading`、`not_activated`、`processing`、`claimed`、`failed`、`retain`、`ended`、`restricted`、`revoked`、`checking`、`completed`、`error`、`signed_out`、`history`、`history_loading`、`history_empty`、`history_error`、`details`，默认为 `available`。切换场景时清空模拟状态。
- 七日奖励页的场景下方有 **Confirm credit (fixture only)** 和 **Confirm failure (fixture only)**，把处理中的模拟领取改为到账或发放失败。
- `history` 开头的场景显示一个模拟的奖励列表，`details` 显示模拟的奖励详情页。奖励列表只在预览页出现，文案为“No rewards received yet”“Your confirmed 7-Day Rewards will appear here after credit.”“Back to rewards”“Load more”和“Could not load more records. Your existing records are preserved.”。

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 七日奖励页 `/seven-day-rewards` | 首页轮播图、浮窗区、活动入口和 Promotions 页中跳转活动为七日奖励的入口；七日奖励弹窗的 **View rewards**；也可以直接打开链接 | 横幅、七日格子、状态区块、领取条件、**Rules** 和 **Contact support**（R14） |
| 七日奖励弹窗 | 首页自动弹出 | 七份奖励和今天的领取按钮，见[通知与弹窗](../../首页与内容/通知与弹窗/README.md) |
| 到账回执 | 奖励到账后在七日奖励页或弹窗中自动弹出 | 奖励金额和下一份的开放时间（R15） |
| 奖励详情页 `/seven-day-rewards/reward/{id}` | 到账回执的 **View reward ›** | 一笔奖励的来源、金额、到账时间和币种（R15） |
| 规则页 `/seven-day-rewards/rules` | 七日奖励页的 **Rules**；账号受限时的 **View rules** | 按玩家配置填写的规则说明（R16） |
| 在线客服 | 七日奖励页的 **Contact support** | 附 7-Day Rewards 活动卡片的在线客服 |
| 奖励记录页 `/account/rewards?type=sevenDayRewards` | 页头的 **History**；**View history**；发放失败时的 **History**；`/seven-day-rewards/history` 跳转到这里 | 筛选为七日奖励的奖励记录，见[奖励记录](../奖励记录/README.md) |
| 充值页 `/account/deposit` | **Deposit {minimum} or more**；**View activation options** | 充值，见[充值](../../资金/充值/README.md) |
| 登录注册弹窗 | 未登录时点击 **Log in** | 登录或注册 |
| 开发预览页 `/seven-day-rewards/preview` | 开发环境中直接打开 | 用模拟数据查看各种状态（R20） |
| 七日奖励配置页 | **活动管理 > 七日奖励** | 状态栏、提示框、当前生效配置和两张配置卡片（R1 至 R4） |
| 启停确认框 | 状态栏的 **启用** 或 **停用** | 确认启用或停用（R4） |
| 载入最新配置确认框 | 提示框的 **载入最新配置** | 确认用系统中的配置替换当前输入（R3） |
| 七日奖励记录页 | 配置页的 **参与与领取记录** | 查询每一轮（R18） |
| 轮次明细弹窗 | 记录页的 **查看依据与明细** | 一轮的奖励明细、领取流水和开启依据（R19） |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 加载中 | 页面打开、恢复会话、创建游客账号，或第一次读取七日奖励状态 | 显示骨架屏 |
| 未登录 | 游客账号创建失败 | 横幅第 5 行和状态区块提示登录；按钮“Log in”打开登录注册弹窗；不显示七日格子 |
| 读取失败 | 读取七日奖励状态失败 | 显示“Couldn’t load rewards”“Please check your claim status before trying again.”和 **Check status**；不显示七日格子 |
| 没有生效配置 | 运营从未保存过配置，或保存的配置还没生效 | 横幅显示“7 daily rewards”，金额和门槛显示“—”，不显示七日格子；活动从未启用过，充值按钮不可点击 |
| 未开启 | 玩家还没有一轮 | “Activate your rewards”和七份奖励的合计；按钮“Deposit {minimum} or more” |
| 核对中 | 充值还在判断能否开启一轮，或这一轮的进度在推进中 | “Checking your activation”，按钮“Checking…”不可点击；不显示七日格子 |
| 可领取 | 满足 R8 的领取条件，或可以开始免费的一轮 | “Available today”和金额，按钮“Claim {amount}” |
| 处理中 | 领取已受理还没到账，或当前浏览器的请求还在确认 | “Confirming your reward”，按钮“Confirming…”不可点击 |
| 今天已领取 | 今天领取的一份已到账 | “Claimed today”，说明下一份的开放时间 |
| 等待下一份 | 当前一份的开放日在今天之后 | “Your next reward”，说明开放时间 |
| 发放失败 | 当前一份的领取发放失败，等待重新开放 | “Your reward will reopen”和重新开放时间；不显示七日格子和领取条件 |
| 账号受限 | 账号处于封禁状态 | “Rewards unavailable”，按钮“View rules” |
| 漏领结束 | 最近的一轮漏领中断 | “This round has ended”，按钮“View activation options” |
| 退款终止 | 最近的一轮退款终止 | “This round has ended”，按钮“View history” |
| 轮次完成 | 最近的一轮正常结束 | “Round complete”和这一轮已到账的合计，按钮“View history” |
| 活动停用 | 活动当前为停用 | 按钮下方显示“New participation is closed. Existing rounds continue under their original terms.”；进行中的一轮照常显示和领取 |
| 领取被拒绝 | 系统拒绝领取（R6、R8） | 状态区块下方显示对应提示 |
| 后台加载中 | 打开配置页 | 显示“正在读取签到配置…” |
| 后台读取失败 | 读取配置失败 | 显示失败原因和 **重试**；已显示配置时，失败原因和 **重试** 显示在页面上方 |
| 后台版本冲突 | 页面拿到了更新的配置版本 | 提示框显示红色提示和 **载入最新配置**，**保存** 不提交 |
| 后台操作出错 | 保存、启停或载入失败 | 原样显示系统的提示；服务异常、网络异常等通用提示见[通用规则](../../通用规则/README.md) |

### 文案

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| 页头标题 | “7-Day Rewards” | 始终 |
| 页头右侧 | “History” | 始终 |
| 横幅第 1 行 | “{amount} IN” | 有配置 |
| 横幅第 1 行、第 3 行 | “7 daily rewards” | 没有配置；第 3 行为没有一轮 |
| 横幅第 2 行 | “7 DAYS” | 始终 |
| 横幅第 3 行 | “Day {day} / 7” | 有一轮 |
| 横幅第 4 行 | “Active · {amount} single deposit” | 充值开启的一轮可领取或发放失败，前面带对勾 |
| 横幅第 4 行 | “Free reward round active” | 免费的一轮可领取或发放失败，前面带对勾 |
| 横幅第 5 行 | “Log in to view your eligible offer and round.” | 没有配置 |
| 横幅第 5 行 | “{amount} minimum” | 没有一轮；或充值开启的一轮可领取、发放失败时，后接日期范围 |
| 横幅第 5 行 | “Activated {date}” | 有一轮 |
| 横幅第 5 行 | “No round expiry” | 有一轮且漏领处理为保留 |
| 七日格子 | “Day {day}” | 每一格 |
| 七日格子标记 | “Today” | 今天开放、待领取的一份 |
| 七日格子标记 | “Pending” | 处理中的一份 |
| 七日格子标记 | “Missed” | 漏领跳过的一份 |
| 七日格子标记 | “Expired” | 已失效的一份 |
| 七日格子读屏文字 | “Credited” | 已到账的一份 |
| 七日格子读屏文字 | “Upcoming” | 其他 |
| 状态区块 | 见 R14 的状态区块表 | 按状态 |
| 发放失败 | “Credit not completed” | 发放失败，标题上方 |
| 发放失败 | “Your reward will reopen” | 发放失败的标题 |
| 发放失败 | “Your accepted claim could not be credited. The reward is protected and reopens on the next business day, while this round remains eligible.” | 发放失败 |
| 发放失败 | “Reward kept” | 发放失败，右侧为这一份的金额 |
| 发放失败 | “Reopens” | 发放失败，右侧为重新开放时间 |
| 发放失败 | “No bonus was credited. This reward is not treated as missed and the next reward does not open early.” | 发放失败 |
| 免费参与 | “No deposit required. Claim one reward each business day.” | 免费参与时的横幅第 5 行、领取条件第 1 行，以及不能开始免费一轮时的状态区块说明 |
| 免费参与按钮 | “Start free rewards” | 免费参与、不能开始免费一轮，且玩家还没有一轮或最近一轮漏领中断；不可点击 |
| 状态区块下方 | “New participation is closed. Existing rounds continue under their original terms.” | 活动当前为停用 |
| 状态区块下方 | “Your credit is confirmed. Try loading the receipt again.” | 读取到账回执失败 |
| 领取条件第 1 行 | “No daily deposit or wagering required to claim.” | 不是免费参与 |
| 领取条件第 2 行 | “Missed days expire; the next day continues.” | 漏领处理为跳过 |
| 领取条件第 2 行 | “Unclaimed rewards stay available; no round expiry.” | 漏领处理为保留 |
| 领取条件第 2 行 | “A missed reward day ends this round.” | 漏领处理为中断 |
| 领取条件第 2 行 | “Your round’s missed-day rule is fixed at activation.” | 没有配置 |
| 规则入口 | “Rules” | 始终 |
| 客服入口 | “Contact support” | 始终 |
| 领取提示 | “The request is invalid. Please refresh and try again.” | 请求无效 |
| 领取提示 | “This request ID was used for another action. Please refresh and try again.” | 请求标识冲突 |
| 领取提示 | “This round has ended. Please refresh to view the current round.” | 这一轮已结束 |
| 领取提示 | “The qualifying deposit no longer meets the requirement. Unaccepted rewards in this round have ended.” | 充值净额低于门槛 |
| 领取提示 | “Your account is currently restricted from participating or claiming rewards.” | 账号处于封禁状态 |
| 领取提示 | “The reward wallet is currently unavailable.” | 奖励钱包状态不是“正常” |
| 领取提示 | “Your sign-in progress is being updated. Please try again shortly.” | 开放日或份数不一致 |
| 领取提示 | “This reward has already been claimed.” | 今天已领取 |
| 领取提示 | “This reward is no longer available or is being processed.” | 这一份不是待领取，或开始免费一轮时已有进行中的一轮 |
| 领取提示 | “This round has ended. Its rules do not allow another round.” | 被禁止再次参与 |
| 领取提示 | “This activity is currently closed.” | 开始免费一轮时活动停用或没有生效配置 |
| 领取提示 | “Meet the deposit requirement before claiming this sign-in reward.” | 开始免费一轮时配置需要充值 |
| 领取提示 | “Connection failed. Please check your connection and try again.” | 网络中断 |
| 领取提示 | “Please sign in” | 会话已失效 |
| 到账回执来源 | “{activity} · Day {day}” | 到账回执 |
| 到账回执标题 | “Your daily reward is here” | 到账回执 |
| 到账回执 | “Credited to your bonus balance” | 到账回执 |
| 到账回执说明 | “Day {day} is complete. Your next reward opens {opens}.” | 这一轮还在进行中 |
| 到账回执说明 | “Day {day} is complete.” | 这一轮已结束 |
| 到账回执按钮 | “Done” | 到账回执 |
| 到账回执链接 | “View reward ›” | 到账回执 |
| 奖励详情页页头标题 | “Reward details” | 始终 |
| 奖励详情页 | “Credited” | 奖励已到账，前面带对勾 |
| 奖励详情页 | “Reward”“Record context”“Wallet currency” | 奖励已到账 |
| 奖励详情页说明 | “Confirmed Day {day} reward. Opening this receipt does not create another claim.” | 奖励已到账 |
| 奖励详情页 | “Log in to view rewards”“Your records are available after you log in.” | 未登录 |
| 奖励详情页 | “Loading history…”“Loading your confirmed reward records.” | 加载中 |
| 奖励详情页 | “Couldn’t load rewards”“Your confirmed rewards are safe. Try loading the records again.” | 读取失败或奖励不存在 |
| 奖励详情页按钮 | “Log in”“Try again” | 未登录；读取失败 |
| 规则页页头标题 | “Rules” | 始终 |
| 规则页标题上方 | “7-Day Rewards” | 始终 |
| 规则页标题 | “{activity} rules” | 始终 |
| 规则页提示 | “Sign in to see your current limits and rewards.” | 未登录 |
| 规则页提示 | “Rules could not be loaded. Please retry.” | 读取失败，后面是 **Retry** |
| 规则页提示 | “Loading current rules…” | 加载中 |
| 规则页提示 | “No current offer is available.” | 没有配置 |
| 规则页第 1 节标题 | “Activate your round” | 始终 |
| 规则页第 1 节内容 | “One successfully credited real deposit of {minimum} or more activates a round. Deposits do not combine, and it does not have to be your first deposit. The credited business day is normally Day 1. Delayed verification preserves the original facts and may defer the first opening.” | 配置需要充值 |
| 规则页第 1 节内容 | “No deposit is required. Your first claim starts a seven-reward round. Only one reward can be accepted per business day, including across rounds.” | 免费参与 |
| 规则页第 1 节内容 | “One successfully credited deposit must meet the offer’s minimum. Deposits do not combine and it need not be your first deposit. Log in to view your threshold.” | 没有配置 |
| 规则页第 2 节标题 | “Claim once each day” | 始终 |
| 规则页第 2 节内容 | “After activation, no daily deposit or wagering is required to claim. Tap Claim for the current reward. Each business day starts at 00:00. At most one reward can be accepted per business day in this activity, including across rounds. Late activation leaves less time on Day 1.” | 有配置 |
| 规则页第 2 节内容 | “After activation, claim at most one reward per business day, including across rounds. No daily deposit or wagering is required to claim. Days start at 00:00.” | 没有配置 |
| 规则页第 3 节标题 | “If you miss a day” | 始终 |
| 规则页第 3 节内容 | “A missed reward day ends this round. Unaccepted remaining rewards expire.” | 漏领处理为中断，配置需要充值 |
| 规则页第 3 节内容 | “Missing a reward day ends the round. Unclaimed rewards expire; you can start a new free round while participation is open.” | 漏领处理为中断，免费参与 |
| 规则页第 3 节内容 | “Missed rewards expire; the next reward day continues. Missed rewards cannot be made up.” | 漏领处理为跳过 |
| 规则页第 3 节内容 | “Unclaimed rewards stay available; no round expiry. Claim at most one reward each business day.” | 漏领处理为保留 |
| 规则页第 3 节内容 | “Your round’s missed-day rule is fixed at activation.” | 没有配置 |
| 规则页第 4 节标题 | “Your seven rewards” | 始终 |
| 规则页第 4 节内容 | “Your configured rewards are {rewards}. Each reward is fixed, independent of deposit size and VIP level. There is no make-up or additional streak reward.” | 有配置，`{rewards}` 为七份金额，用“ / ”分隔 |
| 规则页第 4 节内容 | “Seven fixed rewards belong to each round. They are not a percentage of your deposit and do not increase with VIP level. Log in to view the amounts for your offer.” | 没有配置 |
| 规则页第 5 节标题 | “More deposits and new rounds” | 始终 |
| 规则页第 5 节内容 | “Extra deposits do not restart, advance or open a second active round, and cannot be saved for a later round. This round allows repeat participation after normal completion, with a new qualifying deposit after the end. If you already claimed today, the new round’s first reward opens next business day.” | 允许再次参与，配置需要充值 |
| 规则页第 5 节内容 | “After completing a round, you can start another free round when the repeat setting permits it. You cannot claim twice on the same business day.” | 允许再次参与，免费参与 |
| 规则页第 5 节内容 | “Extra deposits do not restart, advance or open a second active round, and cannot be saved for a later round. This round does not allow repeat participation after normal completion. A missed-day interruption or revoked activation may allow a new qualifying deposit after the round ends, while new participation is open.” | 不允许再次参与 |
| 规则页第 5 节内容 | “Extra deposits do not restart or advance an active round. Whether you may repeat after normal completion is fixed at activation. Log in to view your offer.” | 没有配置 |
| 规则页第 6 节标题 | “While a claim is processing” | 始终 |
| 规则页第 6 节内容 | “Check any pending claim before claiming again. Delayed rewards count toward the day you claimed and do not unlock the next reward early. Failed claims remain available and reopen the next activity day if you are still eligible. Full-day service outages do not use a reward day or create extra rewards.” | 始终 |
| 规则页第 7 节标题 | “Wagering after credit” | 始终 |
| 规则页第 7 节内容 | “Each credited reward creates its own wagering requirement. Wagering applies after credit and is not a condition for claiming.” | 有配置 |
| 规则页第 7 节内容 | “Each credited reward has its own wagering requirement. Wagering applies after credit.” | 没有配置 |
| 规则页第 8 节标题 | “Eligibility changes” | 始终 |
| 规则页第 8 节内容 | “Account restrictions prevent new claims. If a refund or chargeback reduces the activating deposit below its locked threshold, unaccepted rewards end. Previously accepted requests continue to reconcile and are not automatically reversed. Individual account restrictions do not exempt missed days.” | 始终 |
| 规则页第 9 节标题 | “Your round stays consistent” | 始终 |
| 规则页第 9 节内容 | “Threshold, currency, rewards, wagering requirements, missed-day mode and repeat permission are fixed at activation. Later configuration changes or closure to new participation do not replace those terms. Other sign-in activities are independent.” | 始终 |

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 保存的配置在下一个业务日 00:00（美东时间）才生效，每个业务日最多保存一次，但后台提示“配置已保存，立即生效”，状态栏写“保存和启停都立即生效；已开始的轮次按原配置处理。”。后台不显示待生效的版本，**当前生效配置** 在生效前仍是原版本，当天再次保存只提示“已有待生效版本” | 未决定 |
| 启用和停用在下一个业务日 00:00（美东时间）生效，但两个确认框的说明都以“立即生效：”开头。成功提示按当前已生效的状态显示，点击 **启用** 后提示“活动已停用”，点击 **停用** 后提示“活动已启用”；**活动状态** 在生效前保持原状态，后台不显示待生效的启停，也不能撤销 | 未决定 |
| 第一次保存配置的当天，**启用** 不可点击并提示“请先保存完整配置，再启用活动”，要等配置生效后的业务日才能启用；系统本身接受当天提交启用（与配置同时在下一个业务日生效） | 未决定 |
| **活动名称** 和 **活动说明** 只在后台显示，玩家端标题固定为“7-Day Rewards”，规则页内容也是固定文案 | 未决定 |
| **最低单笔充值金额（USD）** 的说明写“赠金和人工充值不计”，实际计入充值的人工加款可以开启一轮（R5） | 未决定 |
| 跳过模式下，跳过的一份在轮次明细中的原因显示“漏领中断”；第 7 份漏领时这一轮按“正常结束”处理，不允许再次参与时玩家被永久禁止开启新的一轮 | 未决定 |
| 玩家端部分文案与七日奖励的实际情况不符：第一次读取失败时，已登录的玩家在横幅上看到“Log in to view your eligible offer and round.”；奖励详情页加载中显示“Loading history…”；领取提示和规则使用每日签到的说法，例如“Your sign-in progress is being updated. Please try again shortly.”“Meet the deposit requirement before claiming this sign-in reward.” | 未决定 |
| 可以开始免费一轮时，七日奖励页按当前生效的配置显示，规则页仍按玩家最近一轮锁定的配置显示，两处的门槛、金额和漏领规则可能不同 | 未决定 |
| 后台同一项内容有多种叫法：最低单笔充值金额、激活门槛、最低充值金额、充值门槛；第 {n} 份、第 {n} 天日奖；彩金金额、日奖金额、奖励金额；漏领处理、漏领模式；启用、停用与“活动已开启”“活动已关闭”。“需完成流水”用了“流水”而不是“打码要求”，读取提示写“正在读取签到配置…”，入口 **参与与领取记录** 与页面标题“七日奖励记录”不一致，筛选条件 **激活日期起** 的条件显示为“是”、实际按不早于所选日期筛选，操作日志的描述为“七日奖励 save”“七日奖励 switch”。页面校验提示的中文与数字之间缺空格，例如“活动名称须为1–40个字符”“请输入大于0的数值” | 未决定 |

## 不做

- 玩家不需要报名；充值达标时系统自动开启一轮。
- 多笔充值不累计，充值金额和 VIP 等级不影响奖励金额。
- 漏领的奖励不能补领，没有连续领取的额外奖励。
- 同一时间每个玩家最多一轮，进行中的一轮期间的充值不留给下一轮。
- 已到账的奖励不因之后的退款、拒付或封禁扣回。
- 启停不补开停用期间到账的充值，也不终止已开始的一轮。
- 后台不能手动开启、结束或调整玩家的一轮，也不能解除“已锁定禁止重复”。
- 后台不提供记录导出。
- 奖励币种只支持 USD。
