# 每日签到

玩家参与后开始个人 30 天周期，每个业务日签到领取彩金，连续签到达到节点时额外获得奖励；运营在后台按 VIP 等级配置日奖和连续节点奖励，并设置补签和漏签规则。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | `/daily-check-in`；首页轮播图、浮窗区、活动入口和 Promotions 页中跳转活动为每日签到的入口 |
| 后台入口 | **活动管理 > 每日签到** |
| 核对基线 | 2026-12-13；玩家端 feat/us-ui-dev@35694668；后台 main@83b36b0e；后端 main@74291158 |

## 目标

- 玩家主动参与后开始个人 30 天周期，每个业务日签到一次，按当天充值领取免费部分或全额日奖。
- 先领了免费部分的玩家，当天充值达到门槛后，系统自动补发差额。
- 玩家用补签补回最近漏签的日子；连续签到达到 7、15、20、30 天时，系统自动发放连续节点奖励。
- 同一周期漏签达到运营设置的上限时，周期在这一天结束，新周期从第 1 天重新开始。
- 运营按 VIP 等级配置 30 天日奖、充值门槛、免费比例和连续节点奖励，保存后立即生效。
- 系统保证同一天只发一次日奖、每个周期每个节点只发一次，重复请求不重复发奖。

## 背景

每日签到是 **活动管理** 下的一个活动，与[每日挑战](../每日挑战/README.md)、[七日奖励](../七日奖励/README.md)和 VIP 奖励相互独立。每个玩家从参与当天开始自己的 30 天周期，业务日按美东时间划分。每天的日奖分两档：当天充值达到门槛领全额，没有达到领免费部分；只有全额签到和补签完成的日子计入连续天数，漏签和只领了免费部分的日子计入漏签天数，达到上限时周期提前结束。

## 前提

- 运营有“查看每日签到”权限才能打开页面。**保存** 需要“保存每日签到草稿”和“发布每日签到”两个权限，**启用** 和 **停用** 需要“启停每日签到”权限，没有权限时对应按钮不显示；没有“保存每日签到草稿”权限时，字段、复制和填充按钮不可用。页面打开后权限被收回时，操作被拒绝并提示“无权执行每日签到操作”。权限的分配见[后台账号与权限](../../后台管理/后台账号与权限/README.md)。
- USD 在 **财务管理 > 币种管理** 中的状态为“正常”。否则 **奖励币种** 没有可选项，配置无法保存。币种规则见[支付通道与币种](../../资金/支付通道与币种/README.md)。
- **会员管理 > VIP 配置** 中至少有一个已启用的 VIP 等级。没有 VIP 等级时配置无法保存。
- 系统配置了业务时区（美东时间）。没有配置时配置无法保存。
- 玩家有账号并且有 VIP 等级才能参与和签到。访客打开签到页时，系统自动为其创建游客账号；没有 VIP 等级的玩家只能查看奖励预览。VIP 等级的规则见 [VIP 俱乐部](../VIP%20俱乐部/README.md)。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 基础设置 | 作为运营，我想设置奖励币种、打码倍数、补签充值门槛、默认免费比例、补签上限和漏签上限，以便确定活动的通用规则 | 必须 | 活动名称在玩家端不显示 |
| R2 | VIP 日奖 | 作为运营，我想按 VIP 等级配置 30 天的全额日奖、充值门槛和免费比例，以便不同等级的玩家每天领到不同的奖励 | 必须 | 含仅用于预览的 VIP0 |
| R3 | 连续节点奖励配置 | 作为运营，我想按 VIP 等级配置连续 7、15、20、30 天的节点奖励，以便鼓励玩家连续签到 | 必须 | 无 |
| R4 | 保存和生效 | 作为运营，我想保存后配置立即生效，以便调整奖励不用等到下一个业务日 | 必须 | 进行中的周期也按新配置计算 |
| R5 | 启用和停用 | 作为运营，我想启用或停用活动，以便控制玩家能否参与、签到和补签 | 必须 | 立即生效 |
| R6 | 参与活动 | 作为玩家，我想主动参与活动，以便开始自己的 30 天周期 | 必须 | 参与本身不发奖 |
| R7 | 业务日和个人周期 | 作为运营，我想系统按美东时间的业务日推进每个玩家的周期，以便漏签和停用的日子按统一规则处理 | 必须 | 漏签天数达到上限时周期结束；没有全天启用的业务日，没签到的不计漏签 |
| R8 | 签到领取日奖 | 作为玩家，我想每个业务日签到一次领取日奖，以便获得彩金 | 必须 | 免费部分或全额 |
| R9 | 当天补差 | 作为玩家，我想先领免费部分，当天充值达标后自动补齐全额，以便不错过全额日奖 | 应该 | 不需要再次操作 |
| R10 | 补签 | 作为玩家，我想补回最近漏签的日子，以便保持连续天数 | 应该 | 每个业务日 1 次，每个周期 1 至 3 次；补签完成的日子不计漏签 |
| R11 | 连续节点奖励发放 | 作为玩家，我想连续签到达到节点时自动获得奖励，以便得到额外彩金 | 应该 | 每个周期每个节点 1 次 |
| R12 | 奖励入账和打码要求 | 作为运营，我想系统把奖励计入彩金并生成打码要求，以便奖励按规则使用 | 必须 | 无 |
| R13 | 重复请求和结果未知 | 作为玩家，我想重复提交同一请求时既不重复领取也不丢失结果，以便网络异常后安全重试 | 必须 | 无 |
| R14 | 每日签到页 | 作为玩家，我想在签到页看到今日奖励、30 天日历、连续奖励和补签，以便知道今天能领什么 | 必须 | 含访客和没有 VIP 等级时的预览；日历显示本周期的漏签天数 |
| R15 | 到账回执和奖励详情 | 作为玩家，我想奖励到账时看到回执并查看详情，以便确认奖励到账 | 应该 | 节点奖励不弹回执 |
| R16 | 活动规则和客服入口 | 作为玩家，我想查看活动规则并联系客服，以便了解规则和解决问题 | 可以 | 除漏签一节外，规则内容固定 |
| R17 | 入口和提示点 | 作为玩家，我想从首页进入签到页，并在能领奖时看到提示点，以便及时签到 | 应该 | 入口的配置见首页 |
| R18 | 开发预览页 | 作为运营，我想开发环境提供只用模拟数据的预览页，以便验收各种状态的界面而不产生真实奖励 | 可以 | 只在开发环境可用 |
| R19 | 活动记录 | 作为运营，我想按玩家、业务日和状态查询玩家的签到周期，以便追踪每天的签到、补签和奖励发放 | 应该 | 每个周期一行 |

### R1 基础设置

运营在 **活动管理 > 每日签到** 的 **基础设置** 页签填写活动的通用规则。

页面规则如下：

- 页面标题为“每日签到”，说明为“个人 30 日周期，与每日挑战、七日奖励及 VIP 奖励独立。按分区编辑后统一保存。”。
- 页面分为 **基础设置**、**VIP 日奖**（R2）和 **连续节点奖励**（R3）三个页签。当前页签记录在页面地址中，刷新后保留；地址中的页签无效时打开 **基础设置**。切换页签不丢失未保存的输入，三个页签的内容一起保存（R4）。
- 页签下方固定显示状态栏：**活动状态**、**停用** 或 **启用**（R5）和 **保存**（R4）。
- 打开页面时系统读取当前配置：读取中显示骨架屏；读取失败时显示“无法读取每日签到配置”、失败原因（没有原因时为“服务暂不可用”）和 **重试**。
- 保存或启停提交期间，所有字段不可编辑。

**基础设置** 页签顶部是 **生效规则** 提示框，依次显示：

1. 业务时区已配置时显示“平台时区：{timeZone}。业务日按此时区切换，不按浏览器所在时区计算。”；没有配置时显示“平台时区未配置，无法保存，请联系运维处理。”。
2. “保存后，新受理的签到、新发放的连续节点奖励、每个周期补签上限和漏签上限都按新配置计算，进行中的周期同样适用；已受理的签到和已发放的奖励按原规则结算。保存配置不会自动启用活动。”
3. “停用期间不受理参与、签到和补签；没有全天启用的业务日不计漏签，已签到的照常保留。”
4. “平台投注模式（只读）：{mode} · v{version}。模式在系统设置 → 基础设置中维护，不影响领奖资格。”，`{mode}` 为“充值投注限制”或“无限制投注”；读取不到投注模式时，`{mode} · v{version}` 处显示“暂不可用，新投注不会默认放行”。投注模式只在这里显示，不影响每日签到的规则。

字段区上方的说明为“保存时须完整填写配置；首次参与后锁定奖励币种。”。页面在字段下方即时显示校验提示，格式为“{字段名}：{原因}”，各字段的原因见下表。字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **活动名称** | 活动的名称；玩家端不显示，玩家端标题固定为“Daily Check-in” | 是 | “每日签到” | 最多输入 40 个字符；为空时原因为“不能为空”，超过 40 个字符时为“不能超过 40 个字符” |
| **奖励币种** | 日奖、补差、补签和节点奖励的币种 | 是 | USD | 只列出状态为“正常”的 USD，选项显示为“{currencyCode}（{scale} 位精度）”，占位“请选择”，没有可选币种时占位“暂无可用币种”；只有 USD 一个选项且已选中时不能修改，下方说明“奖励币种暂只支持 USD，不可更改。”；第一位玩家参与后奖励币种锁定，不能修改；选中的币种不在可选范围时原因为“请选择已开通币种” |
| **打码倍数** | 打码要求相对奖励金额的倍数 | 是 | 无 | 大于 0，最多 18 位整数、2 位小数；原因依次为“不能为空”“请输入普通非负十进制数，不支持负数、科学计数法或逗号”“必须大于 0”“必须小于 10^{digits}”（`{digits}` 为 18）“最多支持 {scale} 位小数”（`{scale}` 为 2） |
| **补签充值门槛（标准币）** | 玩家补签当天需要达到的充值金额，按 USD 计 | 是 | 无 | 占位“须大于 0”；大于 0，最多 30 位整数、8 位小数；原因同 **打码倍数**，其中 `{digits}` 为 30、`{scale}` 为 8 |
| **默认免费比例（0–99%）** | 某天没有单独设置免费比例时使用的比例 | 是 | 无 | 0 至 99 的整数（含两端）；格式不符时原因为“须为 0–99 的整数”。页面允许留空，留空保存时系统拒绝并提示“默认免费比例：未填写” |
| **每个周期补签上限** | 每个周期最多成功补签的次数 | 是 | 3 | 下拉选择，选项为“{n} 次”，`{n}` 为 1、2、3 |
| **每个周期漏签上限** | 同一周期的漏签天数达到这个值时，周期在这一天结束（R7）；输入框下方说明“同一周期漏签达到此天数时，周期当天结束，下一个业务日从第 1 天开始。只领免费部分算漏签，补签完成的不算。从第一次保存当天开始计数。” | 是 | 无 | 占位“1–30”；1 至 30 的整数（含两端）；为空时原因为“不能为空”，格式不符时为“须为 1–30 的整数” |

### R2 VIP 日奖

运营在 **VIP 日奖** 页签为每个在用的 VIP 等级配置 30 天的全额日奖、充值门槛和免费比例。

等级规则如下：

- 需要配置的等级是已启用的 VIP 等级，以及已停用但仍有会员的等级，按等级从低到高排列。这些等级缺一不可，系统不会用其他等级的配置代替。
- 在 VIP 配置中新增或启用等级后，页面自动加入这个等级的空白配置；运营补全并保存之前，这个等级的玩家不能签到（R8）。
- 没有需要配置的等级时，页面显示提示框“暂无可配置的 VIP 等级”，内容为“每日签到读取已启用的 VIP 等级，以及停用但仍有会员的等级。请先在 VIP 配置中创建并启用等级，再返回本页配置 30 日日奖。”，并显示 **前往 VIP 配置**，点击后打开 VIP 配置页的等级页签。此时不显示 30 天表格。

卡片说明为“每个等级的 30 天充值门槛均须填写，0 表示当天无需充值；免费比例留空继承默认比例。免费金额按奖励币种精度向下截断。复制只改变当前输入。”。页面上的控件如下：

- **当前等级**：选择正在编辑的等级，选项显示为“VIP{level} · {name}”，已停用但仍有会员的等级后面加“（停用但有会员）”。第一个选项是 VIP0，名称为“仅预览”；默认选中最低的真实等级。没有等级时占位“暂无可配置的 VIP 等级”。
- **复制来源等级**：只列出当前等级以外的真实等级（不含 VIP0），占位“选择来源等级”；没有其他等级时占位“暂无其他等级可复制”。
- 复制按钮：当前等级为 VIP0 时显示“复制来源等级的日奖”，其他等级显示“复制来源等级的日奖及连续奖励”。选择了来源等级才可点击。
- **将第 1 天填充到当前等级 30 天**：把第 1 天的全额日奖、充值门槛和免费比例填到第 2 至第 30 天。
- 30 天表格固定一页显示 30 行，列为 **周期日**（“第 {n} 天”）、**全额日奖（{currency}）**（还没选奖励币种时 `{currency}` 显示“奖励币种”）、**充值门槛（标准币）** 和 **免费比例（%）**。

点击复制或填充按钮后弹出确认框，标题为“确认覆盖当前等级配置”，按钮为 **取消** 和 **确认**。确认框的说明如下：

| 操作 | 说明 | 确认后的结果 |
| --- | --- | --- |
| 复制到 VIP0 | “复制来源等级的 30 天日奖、每日门槛和免费比例，保存后生效。” | 复制来源等级 30 天的全额日奖、充值门槛和免费比例 |
| 复制到其他等级 | “确认后只修改当前输入，保存后生效，不影响其他等级。复制来源等级时包含 30 个日奖、每日门槛、免费比例及 4 项连续奖励。” | 复制 30 天的三项设置和四个连续节点奖励 |
| 填充 30 天 | “只修改当前等级的 30 天日奖配置，保存后生效，不影响其他等级。” | 第 2 至第 30 天改成与第 1 天相同 |

复制和填充只改变页面上的输入，运营点击 **保存** 后才生效（R4）。

每一天的字段如下。校验提示中的字段名为“{等级} 第 {n} 天全额日奖”“{等级} 第 {n} 天充值门槛”“{等级} 第 {n} 天免费比例”，`{等级}` 为“VIP{level}（{name}）”，例如 VIP0 为“VIP0（仅预览）”。

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **全额日奖（{currency}）** | 当天的全额奖励 | 是 | 无 | 大于 0，小数位数不超过奖励币种的金额小数位，最多 30 位整数；原因同 R1 的 **打码倍数**，其中 `{digits}` 为 30、`{scale}` 为奖励币种的金额小数位 |
| **充值门槛（标准币）** | 当天领全额需要达到的充值金额，按 USD 计；0 表示不需要充值 | 是 | 无 | 占位“必填，0 表示无需充值”；大于或等于 0，最多 30 位整数、8 位小数；原因为“不能为空”“请输入普通非负十进制数，不支持负数、科学计数法或逗号”“必须小于 10^{digits}”“最多支持 {scale} 位小数” |
| **免费比例（%）** | 当天没有达到充值门槛时可领取的比例 | 否 | 无，留空时使用默认免费比例 | 0 至 99 的整数（含两端）；占位“继承 {比例}”，默认免费比例为空时 `{比例}` 显示“未填写”；格式不符时原因为“须为 0–99 的整数” |

VIP0 的规则如下：

- 当前等级为 VIP0 时，表格上方说明“VIP0 日奖仅供游客和未达到 VIP1 的玩家预览。留空时沿用最低已配置等级的日奖。”。
- VIP0 的日奖只用于玩家端的奖励预览（R14），不发放。VIP0 没有连续节点奖励。
- VIP0 的 30 天全部留空时，不校验也不随配置保存；填了任意一项时，30 天都按上表校验。

免费部分的金额 = 全额日奖 × 免费比例 ÷ 100，按奖励币种的金额小数位向下截断。例如金额小数位为 2、全额日奖 1.25 USD、免费比例 30% 时，免费部分为 0.37 USD。

### R3 连续节点奖励配置

运营在 **连续节点奖励** 页签为每个真实 VIP 等级配置连续 7、15、20、30 天的节点奖励。

规则如下：

- 卡片说明为“各 VIP 独立设置，每个周期每个节点仅一次。节点奖励按发放时生效的配置和达成时的 VIP 确定金额；升级不补差、不重复发放，补签可以补齐连续进度。已发放的节点奖励不随之后的保存变化。”。发放规则见 R11。
- **当前等级** 的选项与 R2 相同，但不含 VIP0。在 **VIP 日奖** 页签选中 VIP0 时，本页签显示最低的真实等级。两个页签的 **当前等级** 联动。
- 没有等级时输入框不可编辑。

字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **连续{node} 天（{currency}）** | 连续签到达到 `{node}` 天时的奖励，`{node}` 为 7、15、20、30，共 4 个输入框；还没选奖励币种时 `{currency}` 显示“奖励币种” | 是 | 无 | 大于 0，小数位数不超过奖励币种的金额小数位，最多 30 位整数；校验提示中的字段名为“{等级} 连续 {node} 天节点奖励”，原因同 R2 的 **全额日奖（{currency}）** |

### R4 保存和生效

运营点击 **保存** 后，系统校验整份配置，保存的配置立即生效；进行中的周期也按新配置计算，已受理的签到和补签、已发放的奖励不变。

保存流程如下：

1. 页面先校验三个页签的全部字段。有问题时不提交，页面切换到第一个问题所在的页签和 VIP 等级，在 **操作结果** 中提示“未保存：{message}。请修正标红字段，当前输入已保留。”，`{message}` 是第一个问题的校验提示。
2. 校验通过后提交。提交期间按钮显示“保存中…”，**保存** 和 **启用**、**停用** 不可点击，字段不可编辑。
3. 系统按下面的顺序再次校验，不通过时 **操作结果** 显示系统的提示，页面保留当前输入。
4. 保存成功后，**操作结果** 显示“配置已保存，立即生效”，页面重新读取配置。重新读取失败时显示“{成功提示}；但配置刷新失败：{原因}。请稍后刷新核对，不要重复提交。”。没有收到系统确认时显示“未收到保存确认，请刷新核对”。
5. 系统在 **系统管理 > 操作日志** 记一条日志，操作描述为“每日签到 save”。

页面输入与已保存的配置不同时，状态栏说明“保存和启停都立即生效；已有奖励按原规则处理。”后面追加“有未保存的修改，保存未完成时保留当前输入。”。

系统按以下顺序校验，遇到第一个不通过的条件即提示。提示中的字段名同 R1 至 R3；`{条件}` 为“大于”，充值门槛为“大于等于”；`{scale}` 为金额允许的小数位数：

1. 运营没有“保存每日签到草稿”或“发布每日签到”权限时，提示“无权执行每日签到操作”。
2. 页面打开后其他运营保存过配置时，提示“配置已变化，请重新加载后核对”。
3. 活动名称超过 40 个字符、比例不是 0 至 99 的整数、补签上限不是 1 至 3、漏签上限不是 1 至 30 的整数、某个等级不足 30 天或金额不是普通十进制数时，提示“{字段名}：{原因}”，原因分别为“不能超过 40 个字符”“须为 0–99 的整数”“须为 1–3 的整数”“须为 1–30 的整数”“须完整配置 30 天日奖”“请输入合法值；金额须为普通非负十进制数，不能使用负数、科学计数法或逗号”。
4. 同一个 VIP 等级出现两次时，提示“VIP 等级不能重复”。
5. 已填写的打码倍数、补签充值门槛、全额日奖、充值门槛或节点奖励超出范围或小数位数过多时，提示“{字段名}：须{条件} 0，最多 {scale} 位小数，且小于 10^30”；打码倍数大于或等于 10^18 时提示“打码倍数超出范围”。
6. 奖励币种不是 USD 时，提示“奖励币种暂只支持 USD”；USD 不存在或状态不是“正常”时，提示“奖励币种 USD 未开通或已停用”。
7. 第一位玩家参与后，业务时区与当时不同时，提示“运行期间不能切换业务时区”。
8. 活动名称为空时，提示“名称和已开通币种必填”。
9. 第一位玩家参与后奖励币种被更换时，提示“参与后奖励币种不可更换”。
10. 业务时区没有配置时，提示“业务时区未知”；配置无效时，提示“业务时区无效”。
11. 奖励币种的金额小数位不在 0 至 8 之间时，提示“币种精度未知”。
12. 没有需要配置的 VIP 等级，或有在用等级没有配置时，提示“在用 VIP 等级必须完整覆盖，不能套用其他等级”。
13. 打码倍数、补签充值门槛或默认免费比例为空时，提示“{字段名}：未填写”；打码倍数或补签充值门槛不合法时提示同第 5 条。
14. 逐个等级检查，每个等级先逐天检查日奖，再检查节点奖励（VIP0 不检查节点奖励）：
    - 全额日奖为空时提示“{字段名}：未填写”，不合法时提示同第 5 条；全额日奖 × 打码倍数大于或等于 10^20 时，提示“{等级} 第 {n} 天全额日奖：打码义务超出范围”。
    - 充值门槛为空时提示“{字段名}：未填写”，不合法时提示同第 5 条。
    - 节点奖励为空时提示“{字段名}：未填写”，不合法时提示同第 5 条；节点奖励 × 打码倍数大于或等于 10^20 时，提示“{等级} 连续 {node} 天节点奖励：节点打码义务超出范围”。

保存后的生效规则如下：

- 保存的配置从保存时起生效。保存不改变活动的启用状态（R5）。
- 新配置从保存时起用于：每个周期漏签上限（R7）、新受理的签到（R8）、补签的充值门槛和每个周期补签上限（R10）、之后发放的连续节点奖励（R11），以及玩家端显示的报价和预览（R14）。进行中的周期同样适用。
- 第一次保存 **每个周期漏签上限** 的业务日是漏签天数的计数开始日，之后再保存不改变计数开始日（R7）。
- 已受理的签到和补签按受理时锁定的规则发放；补差按签到时锁定的门槛、全额和打码倍数计算（R9）；已发放的节点奖励不变。
- 漏签日的补签金额按系统记下那一天时生效的配置计算，系统晚些才记下的已结束业务日也是如此（R7、R10）。
- 第一位玩家参与后，奖励币种和业务时区锁定（R6）。

### R5 启用和停用

运营启用或停用活动。启用和停用都立即生效；玩家端下次读取时即按新的状态显示。

操作规则如下：

- 有“启停每日签到”权限的运营在状态栏看到按钮：活动为“已启用”时显示 **停用**，为“已停用”时显示 **启用**。活动从未启用过时为“已停用”。
- 活动为“已停用”且从未保存过配置时，**启用** 不可点击，悬停提示和状态栏下方显示“请先保存完整配置，再启用活动”。
- 点击后弹出确认框，按钮为 **取消** 和 **确认停用** 或 **确认启用**。提交期间两个按钮都不可点击，确认框不能关闭。确认框的内容如下：

| 操作 | 标题 | 说明 |
| --- | --- | --- |
| 停用 | “停用活动” | “立即生效：不再受理参与、签到和补签，已受理的奖励照常发放。当天未签到的玩家不计漏签。” |
| 启用 | “启用活动” | “立即生效：玩家当天即可参与和签到。” |

- 成功后确认框关闭，**操作结果** 显示“活动已停用”或“活动已启用”，页面重新读取配置，**活动状态** 和按钮随之更新；没有收到系统确认时显示“未收到启停确认，请刷新核对”。失败时提示显示在确认框和 **操作结果** 中，确认框保持打开。

系统按以下顺序处理：

1. 运营没有“启停每日签到”权限时，提示“无权执行每日签到操作”。
2. 活动当前的状态与页面显示的不同时（例如其他运营刚启用或停用过），提示“活动状态已变化，请刷新后重试”。
3. 还没有保存过配置就启用时，提示“请先保存完整配置”。
4. 系统记录这次启停，从这一刻起生效，并在 **系统管理 > 操作日志** 记一条日志，操作描述为“每日签到 switch”。
5. 启用时，系统立即为周期已结束、今天还没开始新周期的已参与玩家开始新周期，玩家当天即可签到（R7）。

停用后的规则如下：

- 玩家不能参与、签到和补签，提示见 R6、R8、R10。
- 已受理的签到和补签照常发放，补差（R9）和连续节点奖励（R11）照常发放。
- 活动没有全天启用的已结束业务日，对那天没有签到的玩家是豁免日，不计入周期，不算漏签；那天已完成或处理中的签到照常有效（R7）。
- 进行中的周期保留今天的格子；活动当天重新启用后，玩家照常签到。
- 首页 **活动入口** 和 **Promotions 活动页** 不显示每日签到的入口（R17）。

启用后，玩家当天即可参与和签到；签到页不再显示停用提示，首页入口恢复显示。

### R6 参与活动

玩家点击 **Join this promotion** 参与活动，参与当天是个人周期的第 1 天。

规则如下：

- 玩家已登录、有 VIP 等级、活动已启用、已保存过配置、账号未被封禁且还没参与时，今日奖励区块显示“Join to start your personal 30-day cycle.”和 **Join this promotion**。
- 参与本身不算签到，不发奖。参与后玩家还要签到才能领取当天的日奖（R8）。
- 每个玩家只参与一次，之后的周期由系统自动开始（R7）。

系统按以下顺序校验，遇到第一个不通过的条件即拒绝，今日奖励区块下方显示对应提示：

1. 玩家已参与时，直接返回已有的参与记录，不重复参与。
2. 活动当前为停用：“This activity is currently closed.”。
3. 账号处于[封禁](../../会员运营/封禁/README.md)状态：“Your account is currently restricted from participating or claiming rewards.”。
4. 从未保存过配置：“This activity is currently closed.”。
5. 业务时区与配置中的不同：“New sign-in requests are temporarily unavailable while the activity schedule is checked.”。
6. 已锁定的奖励币种与当前配置的不同：“The reward currency does not match your current sign-in cycle.”。

全部通过后，系统记录参与日（当天）和玩家当前的 VIP 等级，并立即建立玩家的周期（R7）。第一位参与的玩家同时锁定奖励币种和业务时区（R4）。页面显示“You have joined. Receive the full daily reward to complete today’s check-in.”。网络中断等原因没有收到结果时，显示“Connection failed. Please check your connection and try again.”。

### R7 业务日和个人周期

系统按美东时间的业务日为每个参与的玩家推进个人周期，每个周期最多 30 个计数日，漏签天数达到上限时提前结束；豁免日不计入。

周期规则如下：

- 业务日在美东时间 00:00 切换。玩家端的“今天”、日历日期和下一次签到时间都按业务日计算。
- 周期从参与当天开始。每个不是豁免日的业务日按顺序记为周期的第 1 至第 30 天。
- 系统在每个业务日 00:00 之后自动推进玩家的周期，玩家不打开页面也照常推进。那一天结束时还没签到、且不是豁免日的，记为漏签。
- 每一天的状态为：未签到（今天）或漏签（已结束）、处理中、已签到、只领了免费部分、补签完成、豁免。只领了免费部分的日子不能再签到，但不计入连续天数。

已结束的业务日属于下面任一种、且玩家那一天没有已完成或处理中的签到时，是这名玩家的豁免日：

- 活动没有全天启用：这一天 00:00 时活动为停用，或这一天里停用过（R5）。
- 平台登记为整日故障的业务日。

玩家在这样的一天里已完成或处理中的签到照常有效，这一天按签到结果计入周期。豁免日不计入周期的计数日，不算漏签，不中断连续天数。周期结束后遇到豁免日时，不开始新周期，下一个不是豁免日的业务日才开始；今天活动为停用时也不开始新周期，当天启用后再开始（R5）。整日故障在周期推进之后才登记、并且涉及玩家已记为漏签的日子时，系统暂停受理这个玩家的签到和补签，提示“Your participation or reward is under review. Please check again later.”。

周期在以下任一情况结束：

- 第 30 天结束。
- 一个业务日以漏签或只领了免费部分结束，使本周期的漏签天数达到 **每个周期漏签上限**（R1）时，周期在这一天结束。

周期结束后，下一个不是豁免日的业务日开始新周期，从第 1 天算起，补签次数、漏签天数和连续天数重新计算。

漏签天数按以下规则计算：

- 计入：本周期中以漏签或只领了免费部分结束的日子。
- 不计入：全额签到的日子（含补差后计为全额的日子，R9）、补签完成的日子（R10）、豁免日，以及计数开始日之前的日子。已计入的日子在周期结束前补签完成或补差成全额时，不再计入。
- 业务日结束时签到还在处理中的日子，当天不结束周期；处理完成后按结果计入，在之后的漏签日一起判断。
- 计数开始日是运营第一次保存 **每个周期漏签上限** 的业务日。系统把计数开始日随配置保存，之后再保存不改变它。
- 从未保存过 **每个周期漏签上限** 时，漏签不会让周期提前结束，周期满 30 个计数日才结束。

系统在每个业务日结束时判断这一天是否结束周期，规则如下：

- 上限修改后，进行中的周期立即按新上限判断。调低上限后，漏签天数已达到或超过新上限的周期，在下一个以漏签或只领了免费部分结束的业务日结束，不在全额签到的日子结束。
- 周期结束后才补差成全额（R9）或补签完成的日子，不会重新打开周期。

每个业务日结束后，系统记下那一天用于补签的规则：那天签到过的，使用签到时锁定的规则；没签到的，使用系统记下时生效的配置和玩家那天结束时的 VIP 等级，系统晚些才记下已结束的一天时也是如此。这份配置中没有玩家那天结束时的 VIP 等级时，规则无法确定，这一天不能补签（R10）。

### R8 签到领取日奖

玩家每个业务日签到一次，系统按当天充值发放全额日奖或免费部分。

金额规则如下：

- 签到时系统锁定当天的规则：当前生效的配置、玩家当前的 VIP 等级和今天是周期的第几天。签到后玩家 VIP 升级，不补差，也不重复发放。
- 当天充值还在核对中时，系统不按 0 计算，签到请求等待核对，核对完成后系统自动继续处理。
- 当天充值大于或等于当天的充值门槛时，发放全额日奖。门槛为 0 时，不充值也发放全额日奖。
- 当天充值低于门槛时，发放免费部分（R2）。免费部分为 0 时，系统拒绝签到。
- 只有全额签到计入连续天数。只领了免费部分的玩家，可以等当天补差（R9）或之后补签（R10）补齐。

当天充值按以下方法计算：

- 统计受理时间在这个业务日内的充值记录，包括真实支付、链上入金和计入充值的人工加款，见[充值](../../资金/充值/README.md)。
- 每笔按净额（到账本金减去已成功冲正的金额）计入，按这笔充值自己的 USD 换算折合 USD 后相加。全额冲正的充值不计入。
- 当天的充值中有付款时间还没核实或 USD 换算还没完成的，或当天有已受理、还在结算的支付订单时，当天充值视为核对中。

玩家能签到的条件：已参与、今天还没签到、活动已启用、账号未被封禁、有 VIP 等级、玩家的 VIP 等级在当前配置中、当天充值不在核对中、签到能领到大于 0 的奖励。满足这些条件时，签到按钮在能领全额时显示“Check in · Claim {amount}”，其他情况显示“Claim {amount}”；`{amount}` 为按当天充值能领到的金额。

系统按以下顺序校验签到请求，遇到第一个不通过的条件即拒绝，今日奖励区块下方显示对应提示：

1. 请求标识无效：“The request is invalid. Please refresh and try again.”。
2. 同一请求已受理过：返回首次结果，不再往下校验（R13）。
3. 活动当前为停用：“This activity is currently closed.”。
4. 账号处于封禁状态：“Your account is currently restricted from participating or claiming rewards.”。
5. 玩家还没参与：“Please join the activity before signing in.”。
6. 业务时区与玩家参与时不同：“New sign-in requests are temporarily unavailable while the activity schedule is checked.”。
7. 今天还没有建立周期日：“Your participation or reward is under review. Please check again later.”。
8. 没有生效的配置：“This activity is temporarily unavailable. Please try again later.”。
9. 今天已签到或签到正在处理：“This date has already been completed or is being processed.”。

通过后系统受理签到，今天变为处理中，然后按以下顺序决定结果：

1. 玩家没有 VIP 等级，或当前配置中没有玩家的 VIP 等级时，请求等待核对，提示“Your participation or reward is under review. Please check again later.”。
2. 当天充值在核对中时，请求等待核对，提示同上。
3. 应发金额为 0 时，拒绝签到，提示“Meet the deposit requirement before claiming this sign-in reward.”，今天恢复为未签到。被拒绝的签到不占用今天的签到机会。
4. 其他情况下，系统生成奖励并发放（R12），发放成功后今天记为已签到。

请求等待期间账号被封禁时，请求继续等待，提示“Your account is currently restricted from participating or claiming rewards.”。业务日结束后才核对完成的签到，仍按原业务日的充值和签到时锁定的规则处理。

### R9 当天补差

玩家领了免费部分后，原业务日的充值达到签到时锁定的门槛时，系统自动补发差额，玩家不需要再操作。

规则如下：

- 只对已发放成功的免费部分补差。补差金额 = 签到时锁定的全额日奖 − 已发放的免费部分。
- 充值按原业务日计算（R8 的计算方法），其他业务日的充值不计入。原业务日结束后才核对完成的充值也计入，达到门槛时系统照常补差。
- 每一天最多补差一次。补差到账后，这一天计为全额签到，计入连续天数。
- 账号处于封禁状态时暂停补差，解除后系统重新判断。活动停用后照常补差。
- 补差按签到时锁定的打码倍数生成打码要求（R12）。
- 玩家端在今日奖励区块提示还差多少充值和可补的金额（R14），补差到账后弹出回执（R15）。

### R10 补签

玩家用当天的补签机会，补回本周期最近 7 个已结束计数日中最早的一个漏签日，领取那一天的免费部分。

补签目标按以下规则确定：

- 范围是本周期中今天以前、不是豁免日的最近 7 个业务日。今天、未来的日子和以前周期的日子不能补签。
- 目标是范围内最早的漏签日或只领了免费部分的日子。
- 补签金额：漏签日为那一天的免费部分，按那一天的规则计算（R7）；只领了免费部分的日子为 0，补签只恢复连续进度。补签不发全额，之后也不补差。

玩家能补签的条件：

- 活动已启用，账号未被封禁。
- 今天的充值大于或等于当前配置的补签充值门槛，并且充值不在核对中。
- 今天还没有补签，包括处理中的补签。每个业务日最多补签 1 次。
- 本周期已成功和处理中的补签次数少于当前配置的每个周期补签上限。上限修改后，进行中的周期按新上限计算。

满足条件时，玩家点击补签按钮打开确认框（R14），确认后提交。补签金额为 0 时，确认框提示“This makeup restores progress only. No money or wagering obligation will be created. Confirm?”，确认按钮为“Confirm progress-only makeup”。

系统先按 R8 校验的第 1 至 8 条校验，再按以下顺序处理：

1. 玩家提交的补签日期与系统算出的目标不同，或已没有可补签的日子、补签次数已用完、今天已补签：“Please check the earliest available makeup date and your remaining allowance.”。
2. 目标日已完成或正在处理：“This date has already been completed or is being processed.”。只领了免费部分的日子除外。
3. 受理补签，目标日变为处理中，补签占用今天的机会和本周期的次数。
4. 今天的充值在核对中，或目标日的规则无法确定时，请求等待核对，提示“Your participation or reward is under review. Please check again later.”。
5. 今天的充值低于补签充值门槛时，拒绝补签，提示“The deposit on the original request date did not meet the makeup requirement.”。
6. 补签金额为 0 且玩家没有确认时，拒绝补签，提示“Confirm that the makeup will restore progress without paying a reward.”。
7. 补签金额为 0 且玩家已确认时，系统不发钱、不生成打码要求，直接把目标日记为补签完成。
8. 其他情况下，系统发放那一天的免费部分（R12），发放成功后目标日记为补签完成。

请求等待期间账号被封禁时，处理同 R8。被拒绝的补签不占用次数，目标日恢复为原来的状态。补签完成的日子计入连续天数（R11），不再计入本周期的漏签天数（R7）。

### R11 连续节点奖励发放

本周期连续完成 7、15、20、30 天时，系统自动发放对应的节点奖励，每个周期每个节点只发一次。

规则如下：

- 连续天数按本周期计数日的顺序计算：已签到（含补差后计为全额的日子）和补签完成的日子连续计数；漏签和只领了免费部分的日子中断连续；豁免日跳过，不中断连续。处理中的日子暂不计入，处理完成后系统重新计算。
- 节点的达成时间是连续 N 天中最后一天完成的时间；本周期多段连续都满足时，取最早满足的一段。补签补齐的日子按补签完成的时间计算。
- 节点奖励的金额按达成时玩家的 VIP 等级和系统发放时生效的配置计算。发放时生效的配置中没有这个等级时，系统暂不发放这个节点奖励，配置中有这个等级后再发放。
- 周期开始时使用全站统一节点金额的旧配置时，这个周期的节点奖励按周期开始时的统一金额发放。
- 已发放的节点奖励不随之后的配置修改或 VIP 升级变化，升级不补差。
- 账号处于封禁状态时暂停发放，解除后系统重新计算并补发。活动停用后照常发放。
- 节点奖励不弹到账回执（R15）。

### R12 奖励入账和打码要求

每日签到的全部奖励（日奖、补差、补签和节点奖励）计入玩家在奖励币种（USD）钱包的彩金，并按打码倍数生成打码要求。

入账规则如下：

- 玩家没有该币种的钱包时，系统自动创建。钱包状态不是“正常”，或奖励币种的状态不是“正常”时，奖励保持处理中，系统稍后重新发放。
- 系统为每笔奖励记一笔账变，后台 **会员管理 > 账变记录** 的 **备注** 列显示“每日签到”。
- 打码要求 = 奖励金额 × 打码倍数。日奖和补差使用签到时锁定的打码倍数，补签使用目标日规则中的打码倍数，节点奖励使用发放时生效配置的打码倍数。打码要求的完成规则见[打码](../../资金/打码/README.md)。
- 同一天的日奖、补差和补签各最多发放一次；每个周期的每个节点最多发放一次。
- 玩家在[奖励记录](../奖励记录/README.md)中查看已到账的每日签到奖励。

### R13 重复请求和结果未知

同一次签到或补签请求无论提交多少次，系统只受理一次，并返回首次结果。

规则如下：

- 玩家端为每次签到或补签生成一个请求标识，保存在当前浏览器中。得到明确结果（受理或拒绝）后丢弃。
- 网络中断、服务异常等原因没有得到明确结果时，玩家端保留请求标识，显示“Your claim result is not confirmed yet. Please check its status again.”和 **Check or retry saved request**。玩家点击后，玩家端用同一请求标识重新提交。
- 有保存的请求、请求正在发送，或读到的签到状态里还没有刚受理的这次请求时，签到按钮显示“Checking your reward…”，签到和补签按钮都不可点击，玩家端不生成新的请求。
- 系统收到同一玩家已受理过的请求标识时，返回首次结果，不重复发奖。同一请求标识用于不同的动作或不同的补签日期时，提示“This request ID was used for another action. Please refresh and try again.”。
- 同一天只受理一个签到请求；补签每个业务日只受理一个。被拒绝的请求不占用。
- 请求等待核对时（R8、R10），系统在条件满足后自动继续处理，玩家不需要重新提交。
- 玩家点击 **Check or retry saved request** 时已没有保存的请求，提示“No saved request. Your records have been refreshed.”。读取保存的请求失败时，提示“Unable to read your previous claim. Please refresh the page and try again.”。
- 玩家端提交补签时，补签目标已经变化，提示“Make-up eligibility has changed. Cancel to review the current available day.”，不提交。

### R14 每日签到页

签到页按顺序显示横幅、今日奖励、操作提示、30 天日历、连续奖励、补签，以及规则和客服入口。

页面规则如下：

- 页头左侧是返回按钮：从其他页面进入时返回上一页，直接打开时返回首页。页头标题为“Daily Check-in”，右侧 **History** 打开奖励记录页 `/account/rewards?type=dailyCheckIn`，筛选为每日签到。签到页不显示底部导航栏。
- 访客打开页面时，系统自动为其创建游客账号，游客账号视为已登录。会话恢复中或游客账号创建中时，页面显示骨架屏。游客账号创建失败时，页面按未登录显示。
- 页面定期刷新签到状态；玩家的 VIP 等级变化时立即刷新。
- 读取签到状态失败时，今日奖励区块显示“We couldn’t confirm your status”“Please check your previous claim status before trying again.”和 **Try again**，不显示日历、连续奖励和补签，规则和客服入口照常显示。
- 参与、签到、补签后或 VIP 等级变化后重新读取签到状态失败时，显示“This service is unavailable. Please refresh before trying again.”。

横幅显示“A LITTLE EVERY DAY”“30-DAY”“REWARDS”。玩家有 VIP 等级时显示“VIP {level}”；今天是周期的计数日时显示“Day {day} / 30”，否则显示“Your personal 30-day cycle”。

今日奖励区块的标题为“Today's reward”。区块按今天的情况显示：

| 情况 | 右上角状态 | 金额标签 | 金额下方说明 |
| --- | --- | --- | --- |
| 可领免费部分 | 今天的日期（日和月） | “Free now” | “{percent}% of today’s full reward” |
| 可领全额 | “Full reward ready”（前面带对勾） | “Available to claim” | “{currency} · Full daily reward” |
| 签到处理中 | “Processing…” | “Pending reward” | “Waiting for credit confirmation” |
| 免费部分已到账 | “Free reward received” | “Received today” | “Credited to bonus balance” |
| 免费部分已到账，补差处理中或在核对 | “Free reward received” | “Received today” | “Credited to bonus balance” |
| 全额已到账（直接领到全额或补差后） | “Checked in today”（前面带对勾） | “Total received today” | “{currency} · Credited to bonus balance” |

区块的其他内容如下：

- 金额：已到账时为今天到账的合计，处理中时为处理中的金额，其他情况为签到能领到的金额。
- 访客和没有 VIP 等级的玩家看到预览：金额标签为“Free reward preview”，说明为“For reference. Claim eligibility is checked separately.”，不显示下面的操作说明。预览金额按 VIP0 的日奖计算，没有配置 VIP0 时按配置中最低 VIP 等级计算。
- 还没参与的玩家，今日奖励按自己 VIP 等级的第 1 天计算。玩家的 VIP 等级不在当前配置中时，今日奖励和日历按配置中最低 VIP 等级的金额显示；已参与的玩家此时看不到提示，签到按钮显示“Claim {amount}”，`{amount}` 为“—”，不可点击。
- 金额不是全额时，右侧显示“Full reward”、当天的全额日奖和“With {amount} in deposits today”，`{amount}` 为当天的充值门槛。
- 全额已到账时显示明细：“Check-in reward”和签到发放的金额；补差到账时加一行“Automatic top-up”和补差金额；最后一行“Today’s reward”为“Complete”。
- 其他情况显示充值进度：“Today’s deposits”和“{deposit} / {threshold}”，按 USD 显示；门槛为 0 时进度为满格。充值在核对中时金额显示“—”，下方显示“Deposit details are being verified.”。

操作说明（只对有 VIP 等级的已登录玩家显示）如下：

- 签到处理中：不显示。
- 免费部分已到账，补差处理中或在核对：“Deposit target met. Your {amount} top-up is being verified and credited.”，`{amount}` 为补差金额。
- 可领全额：“Deposit target met. Check in to claim your full reward.”。
- 活动已启用、账号未被封禁、充值不在核对中、充值还没达到门槛时：签到前显示“After claiming, deposit {deposit} more today to receive +{amount} automatically.”，免费部分到账后显示“Deposit {deposit} more today to receive +{amount} automatically.”。`{deposit}` 为还差的充值金额（USD），`{amount}` 为全额与免费部分的差额。

区块中的提示按以下顺序取第一条：

1. 账号处于封禁状态：“Your account cannot accept new rewards at this time.”。
2. 从未保存过配置：“This activity has not been published yet.”。
3. 活动为停用：“New participation and claims are closed. Accepted rewards continue processing.”。
4. 没有 VIP 等级（包括访客）：“You are not yet eligible to check in: you do not have a VIP level.”。
5. 还没参与：“Join to start your personal 30-day cycle.”。
6. 当天充值在核对中：“Financial facts are being verified, not treated as zero.”。
7. 读不到今天的奖励配置：“Today's reward configuration is not available. Please refresh later.”。
8. 签到领到的金额为 0：“Not ready to claim. Check the deposit requirement or wait for eligibility verification.”。

今日奖励还没到账时，主按钮按以下顺序取第一个符合的情况：

| 情况 | 按钮文字 | 点击 |
| --- | --- | --- |
| 未登录 | “Log in to check in” | 打开登录注册弹窗，见[注册与登录](../../账号/注册与登录/README.md) |
| 没有 VIP 等级 | “Not yet eligible to check in” | 不可点击 |
| 活动为停用、从未保存过配置或读不到今天的奖励配置 | 对应提示的文字 | 不可点击 |
| 还没参与 | “Join this promotion” | 参与活动（R6） |
| 今天已签到 | “Checked in today” | 不可点击 |
| 签到处理中，或有保存的请求 | “Checking your reward…” | 不可点击 |
| 能领全额 | “Check in · Claim {amount}” | 满足 R8 的签到条件时提交签到，否则不可点击 |
| 其他 | “Claim {amount}” | 满足 R8 的签到条件时提交签到，否则不可点击 |

今日奖励到账后（免费部分或全额），主按钮变为：全额已到账时显示“Checked in today”（前面带对勾），补差处理中或在核对时显示“Confirming your top-up…”，都不可点击；其他情况显示“Deposit {amount} for full reward”，满足上面操作说明中显示还差充值的条件时可点击，打开充值页 `/account/deposit`。今日奖励还没到账、不在处理中、玩家有 VIP 等级且满足同样条件时，主按钮下方加一个 **Deposit {amount} for full reward**。`{amount}` 为还差的充值金额（USD）。

区块底部的说明：全额已到账时为“Next check-in · {date}, 00:00”（`{date}` 为下一个业务日）；补差处理中或在核对时为“Today’s check-in completes when the top-up is credited.”；免费部分已到账时为“Receive the full reward to complete today’s check-in.”；签到处理中时为“One request · Original business day and reward retained”；其他情况为“Wagering requirements apply to the amount credited”。

参与、签到和补签的结果提示显示在今日奖励区块下方（R6、R8、R10、R13）。签到或补签已受理、没有错误时不显示提示。

30 天日历的规则如下：

- 标题为“30-day calendar”，下方左侧为本周期第 1 天至第 30 天的日期范围（结束日期带年份），右侧为“Today · {date}”。
- 说明为“Full rewards shown · Free portion: {percent}%”，`{percent}` 为今天免费部分占全额的比例，无法计算时显示“—”。没有 VIP 等级时追加说明“These are reference rewards for the lowest configured VIP tier. Participation and claim eligibility are checked separately.”。
- 玩家有当前周期、并且运营保存过 **每个周期漏签上限** 时，“Full rewards shown · Free portion: {percent}%”下方显示“Missed this cycle: {count}/{limit} · Back to Day 1 after {remaining} more”。`{count}` 为本周期已结束的日子里的漏签天数（R7），`{limit}` 为当前配置的每个周期漏签上限，`{remaining}` 为上限减去漏签天数、最少为 1（调低上限后已超过时，下一个漏签日就结束周期）。
- 30 个格子依次显示“Day {n}”、金额和状态。格子状态：今天已全额签到显示“Checked in”（前面带对勾）；其他已签到的日子显示“Claimed”；补签完成显示“Repaired”；处理中显示“Processing”；今天还没完成全额签到显示“Today”；已结束但没有完成的日子（含只领了免费部分的日子）显示“Missed”；未来的日子显示“Upcoming”。豁免日不占格子。
- 格子金额均为全额日奖：今天为今天的报价；未来的日子按玩家当前的 VIP 等级和当前配置；已结束的日子按那一天记下的规则。已结束、没有记下规则的漏签日按当前 VIP 等级和当前配置估算，格子显示“Estimated”，日历下方说明“Missed days without a recorded reward show an estimate based on your current VIP level and reward configuration. Estimates are for display only; make-up rewards use the original historical rules.”。估算只用于显示，不影响补签金额。
- 日历下方始终显示“Check History for the amount actually credited.”。
- 还没参与时，第 1 天为今天，之后按日期顺推。

连续奖励区块的规则如下：

- 标题为“Streak rewards”，下方显示“Current streak ·”和当前连续天数（“{count} day”或“{count} days”），右侧为“Automatic · Once per milestone”。当前连续天数按 R11 的规则计算，今天还没完成全额签到时不中断。
- 7、15、20、30 天四个节点各显示“{day}-day streak”、金额和状态：未发放为“Locked”，处理中为“Processing”，已发放为“Awarded”并在前面加对勾。
- 已发放的节点显示实际金额；未发放的节点按玩家当前的 VIP 等级和当前配置显示；访客和没有 VIP 等级的玩家看到最低 VIP 等级的金额。

补签区块的规则如下：

- 标题为“Make up a day”。左侧显示目标“Day {day} · {date}”（没有目标时为“Eligible missed day”）和补签金额（无法确定时显示“—”）。
- 右侧第一行：能补签时为“1 / 1 available today”；今天的补签处理中为“0 / 1 left today”；今天的补签已完成为“Repaired · 0 / 1 left today”（前面带对勾）；其他情况为“No eligible day”。第二行为“Cycle: {remaining} / {limit} left”，`{limit}` 为当前配置的每个周期补签上限，`{remaining}` 为上限减去本周期已成功和处理中的补签次数；今天的补签处理中时后面加“reserved”，用“·”隔开。
- 下方显示“Deposit eligibility”、“Met”或“Not met”，以及“{deposit} / {threshold}”（今天的充值和补签充值门槛，按 USD 显示）。
- 按钮文字：今天的补签处理中为“Checking repair…”；今天的补签已完成为“Day {day} restored”；有补签目标时为“Repair Day {day} · {amount}”；没有目标时为“No missed day to repair”。满足 R10 的补签条件、补签金额确定且没有保存的请求时可点击，点击后打开补签确认框。
- 按钮下方的说明：今天还没补签、已参与且本周期次数用完时显示“No make-ups left in this cycle.”；今天还没补签且没有补签目标时显示“No eligible day to make up.”；其他情况（包括今天的补签处理中或已完成）显示“Free portion only. No balance deduction or later top-up. Use today · Current cycle only.”。

补签确认框的规则如下：

- 标题为“Repair Day {day}?”，来源为“Make-up check-in · {date}”（`{date}` 为目标日），中间是补签金额和“Historical free reward · No balance deduction”。
- 明细为“Today’s allowance”（“{count} / 1 available”）和“Cycle allowance”（“{remaining} / {limit} left”）。
- 说明：补签金额为 0 时为“This makeup restores progress only. No money or wagering obligation will be created. Confirm?”，其他情况为“This uses today’s make-up opportunity. Repaired days receive the free portion only; no later top-up.”。
- 补签资格已变化时（例如目标日或金额变了、今天的补签已用），显示“Make-up eligibility has changed. Cancel to review the current available day.”，确认按钮不可点击。
- 确认按钮为“Confirm progress-only makeup”（金额为 0）或“Repair Day {day} · {amount}”，另有 **Cancel** 和关闭按钮。提交期间确认框不能关闭；提交完成后确认框关闭，结果显示在今日奖励区块下方。

### R15 到账回执和奖励详情

奖励到账后，签到页弹出到账回执；玩家从回执进入奖励详情页查看这笔奖励。

回执的弹出规则如下：

- 在当前浏览器提交的签到或补签，奖励到账后弹出回执；今天的补差到账后也弹出回执。节点奖励不弹回执。
- 玩家在当前浏览器第一次打开签到页时已到账的奖励不弹回执。每条回执在同一浏览器中只弹一次，多条依次弹出。补签确认框打开时不弹回执。

回执的内容如下：

| 奖励 | 标题 | 说明 |
| --- | --- | --- |
| 日奖，领的是全额 | “Check-in complete” | 无 |
| 日奖，领的是免费部分 | “Free reward received” | 充值还没达到门槛时，显示“Deposit {deposit} more today to receive +{amount} automatically.” |
| 补差 | “Your top-up is here” | “Your deposit target was met. The remaining reward was credited automatically.”；另显示“Total received today”和今天到账的合计 |
| 补签 | “Missed day restored” | “The historical free reward was credited. Your repaired day counts toward your streak.” |

- 来源显示“{activity} · Day {day}”，`{activity}` 为“Daily Check-in”，`{day}` 为奖励所属的周期日；无法确定周期日时只显示“Daily Check-in”。
- 回执显示奖励金额（补差前面带“+”）和“Credited to your bonus balance”。
- 玩家点击 **Done** 或关闭按钮时，回执关闭。点击 **View reward ›** 时，回执关闭并打开奖励详情页。

奖励详情页 `/daily-check-in/reward/{id}` 的规则如下：

- 页头标题为“Reward details”，右侧为 **History**。
- 页面显示来源（同回执）、标题、带正号的金额，以及“Status”和“Credited”。节点奖励的标题为“{day}-day streak bonus”。
- 说明：日奖和节点奖励为“The reward was credited to your bonus balance.”，补差和补签同回执的说明。
- 只能查看自己已到账的奖励。奖励不存在、不属于当前玩家或还没到账时，显示“This reward is unavailable. Return to History to check your records.”。
- 未登录时显示“Log in to check in”“See your personal 30-day calendar, daily rewards and streak progress.”和 **Log in**，点击打开登录注册弹窗。加载中显示“Checking your eligibility”“Loading today’s deposits, rewards and check-in status.”和不可点击的“Checking…”。读取失败时显示 R14 中读取签到状态失败的内容，**Try again** 重新读取。

### R16 活动规则和客服入口

签到页底部提供 **Rules** 和 **Contact support**。

规则如下：

- 玩家点击 **Rules** 打开规则页 `/daily-check-in/rules`；`/daily-check-in/how-it-works` 也跳转到规则页。规则页的返回按钮：从其他页面进入时返回上一页，直接打开时返回签到页。
- 规则页的页头标题为“Rules”，正文上方为“Daily Check-in”，标题为“{activity} rules”（`{activity}` 为“Daily Check-in”）。正文固定有 6 节，不随配置变化；读到签到状态、并且运营保存过 **每个周期漏签上限** 时，第 1 节之后加一节“Missed days”，`{limit}` 为当前配置的每个周期漏签上限。文案见[文案](#文案)。
- 正文后是“Your business day”：“Daily reset”为“00:00”，“Next check-in”为下一个业务日的日期，“Current cycle”为本周期第 1 天至第 30 天的日期范围。读不到签到状态时，后两项显示“—”。
- 规则页的状态提示：未登录时显示“Sign in to see your current limits and rewards.”；加载中显示“Loading current rules…”；读取失败时显示“Rules could not be loaded. Please retry.”和 **Retry**。
- 玩家点击 **Contact support** 打开[在线客服](../../客服/在线客服/README.md)，并附上 Daily Check-in 活动卡片。卡片图片优先使用 **Promotions 活动页** 中每日签到活动的横幅，没有配置时使用签到页的横幅。

### R17 入口和提示点

玩家从首页的活动入口或直接打开链接进入签到页；能领奖时，首页 **浮窗区** 的入口显示提示点。

规则如下：

- 运营在 **内容管理 > 首页活动配置** 的 **轮播图**、**浮窗区**、**活动入口** 或 **Promotions 活动页** 页签中，把跳转活动选为“每日签到（Daily Check-in）”后，玩家端对应位置显示进入签到页的入口。入口的配置见[首页](../../首页与内容/首页/README.md)和[活动中心](../../首页与内容/活动中心/README.md)。
- 活动为停用时，**活动入口** 和 **Promotions 活动页** 不显示每日签到的入口；**轮播图** 和 **浮窗区** 的入口照常显示。
- **活动弹窗** 页签不提供每日签到，见[通知与弹窗](../../首页与内容/通知与弹窗/README.md)。
- 页头没有签到页的入口：页头头像菜单中的 **Daily Check-in** 在任何宽度下都不显示，见[账户中心](../../账号/账户中心/README.md) R2。
- `/daily-check-in/history` 跳转到奖励记录页 `/account/rewards?type=dailyCheckIn`。

首页 **浮窗区** 的每日签到入口在玩家现在签到能领到奖励时显示提示点，条件如下：

- 玩家已登录并且有 VIP 等级。
- 已参与的玩家：参与时的业务时区与平台当前的一致，活动已启用，账号未被封禁，今天还没签到，并且按当前配置、玩家的 VIP 等级和今天的充值，签到能领到大于 0 的奖励。
- 还没参与的玩家：现在能参与（R6），并且按第 1 天的奖励和今天的充值，签到能领到大于 0 的奖励。
- 当天充值在核对中时不显示提示点。

### R18 开发预览页

预览页 `/daily-check-in/preview` 只在开发环境可用，供开发、测试和设计人员用模拟数据查看签到页的各种状态，不读写真实数据，不发奖。

规则如下：

- 只有本地开发环境能打开预览页；其他环境打开时显示页面不存在（404）。
- 预览页使用与签到页相同的页头、组件和请求流程，签到状态由模拟数据提供，所有操作只保存在当前页面的内存中，不写入数据库，不发放奖励。
- 页面顶部的卡片标题为“開發驗證 · 模擬資料”，说明为“此頁復用正式頁面與請求流程，但所有獎勵操作僅保存在記憶體，不寫入資料庫、不發放獎勵。切換或重設場景會清空模擬狀態。”。
- 卡片中有 23 个场景按钮：“Free available”“VIP nodes · awarded amounts stay locked”“Missing history · Estimated Day 4”“Free credited”“Full available”“Free processing”“Full processing”“Direct full credited”“Top-up processing”“Full received”“Repair processing”“Repair completed”“可領取 / 可補簽”“未參與”“尚无 VIP 等级”“游客奖励预览”“零金額補簽”“資料核查中”“活動關閉”“接口錯誤”“免費已領 · 待補差”“補差已到帳”“補簽額度用完”。点击场景按钮时，预览页清空模拟状态并重新加载这个场景。
- 卡片下方的开发控件：**Main** 显示签到页；**History preview** 显示模拟的奖励记录列表；**Rules preview** 显示规则内容；**Simulate qualifying deposit** 模拟一笔达到门槛的充值；**模擬處理完成（無入帳）** 把处理中的请求模拟为处理完成，不入账。
- 页面地址参数 `scenario` 指定打开时的场景，无效时打开 Free available 场景；`clean=1` 隐藏卡片和开发控件，只显示页面本身。

### R19 活动记录

运营在每日签到配置页的 **活动记录** 页签按条件查询玩家的周期（R7），列表每行是一个玩家的一个周期。

列表规则如下：

- **活动记录** 是配置页的最后一个页签，能打开配置页的运营都能查看。这个页签不显示保存和启停按钮；切回配置页签后，未保存的修改仍然保留。
- 筛选条件和页码记录在页面地址中，刷新页面后保留。每页默认 20 条，可选 20、50、100 条。
- 筛选、查询、分页、加载中、空数据和出错的通用表现见[通用规则](../../通用规则/README.md)。
- 列表包含后台账号和测试账号的记录。
- 列表按周期开始日从新到旧排列。
- 当前业务日还没结束，这一天还没签到时记为“待签到”，不算漏签。

筛选条件如下：

| 筛选条件 | 类型 | 规则 |
| --- | --- | --- |
| **用户 ID** | 文本 | 玩家的玩家 ID，完全一致才匹配 |
| **业务日** | 日期范围 | 只显示在所选日期范围内进行过的周期：开始日不晚于结束日期，且还没结束或结束日不早于开始日期 |
| **状态** | 单选 | “全部”（默认）、“进行中”、“已结束” |

列表字段如下：

| 列表字段 | 内容 |
| --- | --- |
| **用户** | 玩家账号名，点击打开[会员详情](../../会员运营/会员详情/README.md)，没有账号名时显示“-”；下方是缩略显示的玩家 ID 和复制按钮，过长的账号名截断显示 |
| **开始日** | 周期的第一个业务日，格式为 YYYY-MM-DD |
| **结束日** | 周期结束的业务日；还没结束时显示“进行中” |
| **已签到** | “{n} 天”，含补签的天数；只领了免费部分的日子不算（R8、R9） |
| **补签** | “{n} 天” |
| **仅领免费** | “{n} 天”，只领了免费部分、没有补齐全额的天数 |
| **漏签** | “{n} 天”，不含豁免日和当前业务日 |
| **已到账** | 这个周期已到账奖励的合计和币种；没有奖励时为 0 |
| **操作** | **查看明细**，打开周期明细 |

周期明细的规则如下：

- 标题为“每日签到 · 周期明细”，说明为“日期为平台业务日，时间按顶栏所选时区显示。只领免费部分的日子不算签到；资金结果以资金流水为准。”。
- 上方列出用户 ID、周期 ID、第几期、状态、开始日、结束日、已签到（含补签天数）、仅领免费部分、漏签和已到账。
- 下方分 **每日状态**、**奖励**、**签到请求** 三个页签，页签名带条数，每页默认 10 条，可选 10、20、50 条：
  - **每日状态**：周期天数（“第 {n} 天”）、业务日和状态。状态为“已签到”“已补签”“仅领免费部分”“处理中”“待签到”“漏签”或“豁免”。
  - **奖励**：奖励类型（“日奖”“补签日奖”“当天补差”或“连续节点奖励 · {n} 天”）、业务日、金额、资金状态（“资金处理中”或“已到账”，发放失败的原因显示在状态下方）、到账时间、受理时间、打码倍数、资金流水 ID 和打码任务 ID。
  - **签到请求**：类型（“签到”或“补签”）、签到日、提交业务日、状态（“等待判定”“资金处理中”“已完成”或“未通过”）、提交时间和说明。

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 签到页 `/daily-check-in` | 首页轮播图、浮窗区、活动入口和 Promotions 页中跳转活动为每日签到的入口；也可以直接打开链接 | 横幅、今日奖励、30 天日历、连续奖励、补签、**Rules** 和 **Contact support**（R14） |
| 补签确认框 | 补签区块的补签按钮 | 补签金额、今天和本周期的剩余次数（R14） |
| 到账回执 | 奖励到账后在签到页自动弹出 | 奖励金额和说明（R15） |
| 奖励详情页 `/daily-check-in/reward/{id}` | 到账回执的 **View reward ›** | 一笔奖励的来源、金额和状态（R15） |
| 规则页 `/daily-check-in/rules` | 签到页的 **Rules**；`/daily-check-in/how-it-works` 跳转到这里 | 规则说明和玩家的业务日信息（R16） |
| 在线客服 | 签到页的 **Contact support** | 附 Daily Check-in 活动卡片的在线客服 |
| 奖励记录页 `/account/rewards?type=dailyCheckIn` | 签到页和奖励详情页页头的 **History**；`/daily-check-in/history` 跳转到这里 | 筛选为每日签到的奖励记录，见[奖励记录](../奖励记录/README.md) |
| 充值页 `/account/deposit` | **Deposit {amount} for full reward** | 充值，见[充值](../../资金/充值/README.md) |
| 登录注册弹窗 | 未登录时点击 **Log in to check in** 或 **Log in** | 登录或注册 |
| 开发预览页 `/daily-check-in/preview` | 开发环境中直接打开 | 用模拟数据查看签到页的各种状态（R18） |
| 每日签到配置页 | **活动管理 > 每日签到** | 基础设置、VIP 日奖、连续节点奖励、保存和启停（R1 至 R5），**活动记录** 页签（R19） |
| 周期明细 | **活动记录** 中一行的 **查看明细** | 一个周期的每日状态、奖励和签到请求（R19） |
| 每日签到配置页 | **活动管理 > 每日签到** | **基础设置**、**VIP 日奖**、**连续节点奖励** 三个页签和状态栏（R1 至 R5） |
| 覆盖确认框 | **VIP 日奖** 页签的复制按钮和 **将第 1 天填充到当前等级 30 天** | 确认覆盖当前等级的输入（R2） |
| 启停确认框 | 状态栏的 **启用** 或 **停用** | 确认启用或停用（R5） |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 加载中 | 页面打开、恢复会话、创建游客账号，或第一次读取签到状态 | 显示横幅、今日奖励和日历的骨架屏，不显示规则和客服入口 |
| 读取失败 | 读取签到状态失败 | 显示“We couldn’t confirm your status”“Please check your previous claim status before trying again.”和 **Try again**；不显示日历、连续奖励和补签 |
| 未登录 | 游客账号创建失败 | 显示奖励预览和“You are not yet eligible to check in: you do not have a VIP level.”；按钮为“Log in to check in”，点击打开登录注册弹窗 |
| 没有 VIP 等级 | 玩家还没有 VIP 等级 | 显示奖励预览和“You are not yet eligible to check in: you do not have a VIP level.”；按钮“Not yet eligible to check in”不可点击；日历显示参考说明 |
| 未发布 | 从未保存过配置 | 提示和按钮均为“This activity has not been published yet.”，按钮不可点击 |
| 已停用 | 活动为停用 | 提示和按钮均为“New participation and claims are closed. Accepted rewards continue processing.”，按钮和补签不可点击 |
| 账号受限 | 账号处于封禁状态 | 提示“Your account cannot accept new rewards at this time.”；签到和补签不可点击 |
| 未参与 | 符合参与条件、还没参与 | 提示“Join to start your personal 30-day cycle.”，按钮“Join this promotion” |
| 充值核对中 | 当天充值在核对中 | 充值进度显示“—”和“Deposit details are being verified.”；提示“Financial facts are being verified, not treated as zero.”；签到和补签不可点击 |
| 没有今日报价 | 读不到今天的奖励配置 | 提示和按钮均为“Today's reward configuration is not available. Please refresh later.”，按钮不可点击 |
| 等级未配置 | 已参与的玩家的 VIP 等级不在当前配置中 | 今日奖励和日历按配置中最低 VIP 等级的金额显示，没有提示；按钮“Claim {amount}”的 `{amount}` 为“—”，不可点击 |
| 可签到 | 满足 R8 的签到条件 | 能领全额时按钮“Check in · Claim {amount}”；充值没达到门槛时按钮“Claim {amount}”，另有 **Deposit {amount} for full reward** |
| 签到处理中 | 签到已受理，奖励还没到账 | 右上角“Processing…”，按钮“Checking your reward…”不可点击 |
| 已签到 | 今天的日奖已到账 | 见 R14 的今日奖励区块；全额已到账时按钮为“Checked in today”（前面带对勾） |
| 结果未知 | 签到或补签没有得到明确结果 | 显示“Your claim result is not confirmed yet. Please check its status again.”和 **Check or retry saved request** |
| 后台加载中 | 打开配置页 | 显示骨架屏 |
| 后台读取失败 | 读取配置失败 | 显示“无法读取每日签到配置”、失败原因和 **重试** |
| 后台没有 VIP 等级 | 没有已启用或仍有会员的 VIP 等级 | **VIP 日奖** 页签显示“暂无可配置的 VIP 等级”和 **前往 VIP 配置** |
| 后台操作出错 | 保存或启停失败 | **操作结果** 原样显示系统的提示；服务异常、网络异常等通用提示见[通用规则](../../通用规则/README.md) |

### 文案

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| 页头标题 | “Daily Check-in” | 始终 |
| 页头右侧 | “History” | 始终 |
| 横幅 | “A LITTLE EVERY DAY” | 始终 |
| 横幅 | “30-DAY” | 始终 |
| 横幅 | “REWARDS” | 始终 |
| 横幅 | “VIP {level}” | 玩家有 VIP 等级 |
| 横幅 | “Day {day} / 30” | 今天是周期的计数日 |
| 横幅 | “Your personal 30-day cycle” | 今天不是周期的计数日 |
| 今日奖励标题 | “Today's reward” | 始终 |
| 今日奖励右上角 | “Checked in today”（前面带对勾） | 全额已到账 |
| 今日奖励右上角 | “Free reward received” | 免费部分已到账 |
| 今日奖励右上角 | “Processing…” | 签到处理中 |
| 今日奖励右上角 | “Full reward ready”（前面带对勾） | 可领全额 |
| 金额标签 | “Free reward preview” | 访客或没有 VIP 等级 |
| 金额说明 | “For reference. Claim eligibility is checked separately.” | 访客或没有 VIP 等级 |
| 金额标签 | “Total received today” | 全额已到账 |
| 金额说明 | “{currency} · Credited to bonus balance” | 全额已到账 |
| 金额标签 | “Pending reward” | 签到处理中 |
| 金额说明 | “Waiting for credit confirmation” | 签到处理中 |
| 金额标签 | “Received today” | 免费部分已到账 |
| 金额说明 | “Credited to bonus balance” | 免费部分已到账 |
| 金额标签 | “Available to claim” | 可领全额 |
| 金额说明 | “{currency} · Full daily reward” | 可领全额 |
| 金额标签 | “Free now” | 可领免费部分 |
| 金额说明 | “{percent}% of today’s full reward” | 可领免费部分 |
| 全额说明 | “Full reward” | 金额不是全额 |
| 全额说明 | “With {amount} in deposits today” | 金额不是全额 |
| 到账明细 | “Check-in reward” | 全额已到账 |
| 到账明细 | “Automatic top-up” | 补差后全额到账 |
| 到账明细 | “Today’s reward” | 全额已到账 |
| 到账明细 | “Complete” | 全额已到账 |
| 充值进度 | “Today’s deposits” | 全额还没到账 |
| 充值进度 | “Deposit details are being verified.” | 当天充值在核对中 |
| 操作说明 | “Deposit target met. Your {amount} top-up is being verified and credited.” | 免费部分已到账，补差处理中或在核对 |
| 操作说明 | “Deposit target met. Check in to claim your full reward.” | 可领全额 |
| 操作说明 | “After claiming, deposit {deposit} more today to receive +{amount} automatically.” | 签到前，充值还没达到门槛 |
| 操作说明 | “Deposit {deposit} more today to receive +{amount} automatically.” | 免费部分已到账，充值还没达到门槛 |
| 提示 | “Your account cannot accept new rewards at this time.” | 账号处于封禁状态 |
| 提示 | “This activity has not been published yet.” | 从未保存过配置 |
| 提示 | “New participation and claims are closed. Accepted rewards continue processing.” | 活动为停用 |
| 提示 | “You are not yet eligible to check in: you do not have a VIP level.” | 没有 VIP 等级或未登录 |
| 提示 | “Join to start your personal 30-day cycle.” | 还没参与 |
| 提示 | “Financial facts are being verified, not treated as zero.” | 当天充值在核对中 |
| 提示 | “Today's reward configuration is not available. Please refresh later.” | 读不到今天的奖励配置 |
| 提示 | “Not ready to claim. Check the deposit requirement or wait for eligibility verification.” | 签到领到的金额为 0 |
| 主按钮 | “Log in to check in” | 未登录 |
| 主按钮 | “Not yet eligible to check in” | 没有 VIP 等级 |
| 主按钮 | “Join this promotion” | 还没参与 |
| 主按钮 | “Checked in today” | 今天已签到、今日奖励区块没有到账金额 |
| 主按钮 | “Checking your reward…” | 签到处理中或有保存的请求 |
| 主按钮 | “Check in · Claim {amount}” | 其他情况，能领全额 |
| 主按钮 | “Claim {amount}” | 其他情况，不能领全额 |
| 主按钮 | “Confirming your top-up…” | 补差处理中或在核对 |
| 充值按钮 | “Deposit {amount} for full reward” | 充值还没达到门槛 |
| 区块底部 | “Next check-in · {date}, 00:00” | 全额已到账 |
| 区块底部 | “Today’s check-in completes when the top-up is credited.” | 补差处理中或在核对 |
| 区块底部 | “Receive the full reward to complete today’s check-in.” | 免费部分已到账 |
| 区块底部 | “One request · Original business day and reward retained” | 签到处理中 |
| 区块底部 | “Wagering requirements apply to the amount credited” | 其他情况 |
| 结果提示 | “You have joined. Receive the full daily reward to complete today’s check-in.” | 参与成功 |
| 结果提示 | “Your claim result is not confirmed yet. Please check its status again.” | 签到或补签没有得到明确结果 |
| 结果按钮 | “Check or retry saved request” | 有保存的请求，且这次请求没有在发送中 |
| 结果提示 | “No saved request. Your records have been refreshed.” | 重试时已没有保存的请求 |
| 结果提示 | “Unable to read your previous claim. Please refresh the page and try again.” | 读取保存的请求失败 |
| 结果提示 | “This service is unavailable. Please refresh before trying again.” | 操作后重新读取签到状态失败 |
| 结果提示 | “Make-up eligibility has changed. Cancel to review the current available day.” | 补签目标已变化 |
| 结果提示 | “Not accepted” | 请求被拒绝且没有原因 |
| 结果提示 | “This activity is currently closed.” | 活动为停用或从未保存过配置 |
| 结果提示 | “Your account is currently restricted from participating or claiming rewards.” | 账号处于封禁状态 |
| 结果提示 | “Please join the activity before signing in.” | 还没参与 |
| 结果提示 | “New sign-in requests are temporarily unavailable while the activity schedule is checked.” | 业务时区变化 |
| 结果提示 | “The reward currency does not match your current sign-in cycle.” | 奖励币种与锁定的不同 |
| 结果提示 | “Please check the earliest available makeup date and your remaining allowance.” | 补签目标或次数不符 |
| 结果提示 | “This date has already been completed or is being processed.” | 这一天已完成或处理中 |
| 结果提示 | “Meet the deposit requirement before claiming this sign-in reward.” | 签到领到的金额为 0 |
| 结果提示 | “The deposit on the original request date did not meet the makeup requirement.” | 今天的充值低于补签充值门槛 |
| 结果提示 | “Confirm that the makeup will restore progress without paying a reward.” | 金额为 0 的补签没有确认 |
| 结果提示 | “Your participation or reward is under review. Please check again later.” | 请求等待核对 |
| 结果提示 | “This activity is temporarily unavailable. Please try again later.” | 没有生效的配置 |
| 结果提示 | “The request is invalid. Please refresh and try again.” | 请求标识无效 |
| 结果提示 | “This request ID was used for another action. Please refresh and try again.” | 请求标识用于其他动作 |
| 结果提示 | “Connection failed. Please check your connection and try again.” | 参与时网络中断 |
| 读取失败 | “We couldn’t confirm your status” | 读取签到状态失败 |
| 读取失败 | “Please check your previous claim status before trying again.” | 读取签到状态失败 |
| 读取失败按钮 | “Try again” | 读取签到状态失败 |
| 日历标题 | “30-day calendar” | 读到签到状态 |
| 日历 | “Today · {date}” | 读到签到状态 |
| 日历 | “Full rewards shown · Free portion: {percent}%” | 读到签到状态 |
| 日历 | “Missed this cycle: {count}/{limit} · Back to Day 1 after {remaining} more” | 玩家有当前周期，运营保存过漏签上限 |
| 日历 | “These are reference rewards for the lowest configured VIP tier. Participation and claim eligibility are checked separately.” | 没有 VIP 等级或未登录 |
| 日历格子 | “Day {n}” | 始终 |
| 日历格子 | “Estimated” | 估算金额 |
| 日历格子 | “Checked in”（前面带对勾） | 今天已全额签到 |
| 日历格子 | “Claimed” | 已签到的其他日子 |
| 日历格子 | “Repaired” | 补签完成 |
| 日历格子 | “Missed” | 已结束但没有完成 |
| 日历格子 | “Today” | 今天还没完成全额签到 |
| 日历格子 | “Upcoming” | 未来的日子 |
| 日历格子 | “Processing” | 处理中 |
| 日历下方 | “Missed days without a recorded reward show an estimate based on your current VIP level and reward configuration. Estimates are for display only; make-up rewards use the original historical rules.” | 有估算金额 |
| 日历下方 | “Check History for the amount actually credited.” | 读到签到状态 |
| 连续奖励标题 | “Streak rewards” | 读到签到状态 |
| 连续奖励 | “Current streak ·” | 读到签到状态 |
| 连续奖励 | “{count} day” | 连续天数为 1 |
| 连续奖励 | “{count} days” | 连续天数不为 1 |
| 连续奖励 | “Automatic · Once per milestone” | 读到签到状态 |
| 连续奖励节点 | “{day}-day streak” | 始终 |
| 连续奖励状态 | “Locked” | 未发放 |
| 连续奖励状态 | “Processing” | 处理中 |
| 连续奖励状态 | “Awarded” | 已发放 |
| 补签标题 | “Make up a day” | 读到签到状态 |
| 补签目标 | “Eligible missed day” | 没有补签目标 |
| 补签次数 | “1 / 1 available today” | 能补签 |
| 补签次数 | “0 / 1 left today” | 今天的补签处理中 |
| 补签次数 | “Repaired · 0 / 1 left today”（前面带对勾） | 今天的补签已完成 |
| 补签次数 | “No eligible day” | 其他情况 |
| 补签次数 | “Cycle: {remaining} / {limit} left” | 读到签到状态 |
| 补签次数 | “reserved” | 今天的补签处理中 |
| 补签资格 | “Deposit eligibility” | 读到签到状态 |
| 补签资格 | “Met” | 今天的充值达到补签充值门槛 |
| 补签资格 | “Not met” | 今天的充值没达到补签充值门槛或在核对中 |
| 补签按钮 | “No missed day to repair” | 没有补签目标 |
| 补签按钮 | “Repair Day {day} · {amount}” | 有补签目标 |
| 补签按钮 | “Checking repair…” | 今天的补签处理中 |
| 补签按钮 | “Day {day} restored” | 今天的补签已完成 |
| 补签说明 | “Free portion only. No balance deduction or later top-up. Use today · Current cycle only.” | 其他情况 |
| 补签说明 | “No make-ups left in this cycle.” | 今天还没补签，已参与且本周期次数用完 |
| 补签说明 | “No eligible day to make up.” | 今天还没补签，没有补签目标 |
| 补签确认框标题 | “Repair Day {day}?” | 打开补签确认框 |
| 补签确认框来源 | “Make-up check-in · {date}” | 打开补签确认框 |
| 补签确认框 | “Historical free reward · No balance deduction” | 打开补签确认框 |
| 补签确认框明细 | “Today’s allowance” | 打开补签确认框 |
| 补签确认框明细 | “{count} / 1 available” | 打开补签确认框 |
| 补签确认框明细 | “Cycle allowance” | 打开补签确认框 |
| 补签确认框明细 | “{remaining} / {limit} left” | 打开补签确认框 |
| 补签确认框说明 | “This uses today’s make-up opportunity. Repaired days receive the free portion only; no later top-up.” | 补签金额大于 0 |
| 补签确认框说明 | “This makeup restores progress only. No money or wagering obligation will be created. Confirm?” | 补签金额为 0 |
| 补签确认框按钮 | “Confirm progress-only makeup” | 补签金额为 0 |
| 补签确认框按钮 | “Cancel” | 打开补签确认框 |
| 到账回执标题 | “Check-in complete” | 全额日奖到账 |
| 到账回执标题 | “Free reward received” | 免费部分到账 |
| 到账回执标题 | “Your top-up is here” | 补差到账 |
| 到账回执标题 | “Missed day restored” | 补签到账 |
| 到账回执来源 | “{activity} · Day {day}” | 能确定周期日 |
| 到账回执 | “Credited to your bonus balance” | 回执打开 |
| 到账回执明细 | “Total received today” | 补差到账 |
| 到账回执说明 | “Your deposit target was met. The remaining reward was credited automatically.” | 补差到账 |
| 到账回执说明 | “The historical free reward was credited. Your repaired day counts toward your streak.” | 补签到账 |
| 到账回执按钮 | “Done” | 回执打开 |
| 到账回执链接 | “View reward ›” | 回执打开 |
| 奖励详情页标题 | “Reward details” | 始终 |
| 奖励详情页标题 | “{day}-day streak bonus” | 节点奖励 |
| 奖励详情页 | “Status” | 读到奖励 |
| 奖励详情页 | “Credited” | 读到奖励 |
| 奖励详情页说明 | “The reward was credited to your bonus balance.” | 日奖或节点奖励 |
| 奖励详情页 | “This reward is unavailable. Return to History to check your records.” | 读不到奖励 |
| 奖励详情页 | “Log in to check in” | 未登录 |
| 奖励详情页 | “See your personal 30-day calendar, daily rewards and streak progress.” | 未登录 |
| 奖励详情页按钮 | “Log in” | 未登录 |
| 奖励详情页 | “Checking your eligibility” | 加载中 |
| 奖励详情页 | “Loading today’s deposits, rewards and check-in status.” | 加载中 |
| 奖励详情页按钮 | “Checking…” | 加载中 |
| 签到页底部 | “Rules” | 读到签到状态或读取失败 |
| 签到页底部 | “Contact support” | 读到签到状态或读取失败 |
| 规则页页头标题 | “Rules” | 始终 |
| 规则页标题上方 | “Daily Check-in” | 始终 |
| 规则页标题 | “{activity} rules” | 始终 |
| 规则页提示 | “Sign in to see your current limits and rewards.” | 未登录 |
| 规则页提示 | “Loading current rules…” | 加载中 |
| 规则页提示 | “Rules could not be loaded. Please retry.” | 读取失败 |
| 规则页按钮 | “Retry” | 读取失败 |
| 规则页第 1 节标题 | “One check-in each day” | 始终 |
| 规则页第 1 节内容 | “Your personal cycle lasts up to 30 counting days. Claim once each business day. Deposits qualify you for a reward tier. Fully stopped days are exempt. After Day 30, the next business day starts at Day 1.” | 始终 |
| 规则页漏签一节标题 | “Missed days” | 读到签到状态，运营保存过漏签上限 |
| 规则页漏签一节内容 | “Miss {limit} days in a cycle and the cycle ends that day. The next business day starts again at Day 1. Days with only the free portion count as missed; made-up days and exempt days don’t.” | 读到签到状态，运营保存过漏签上限 |
| 规则页第 2 节标题 | “Free or full reward” | 始终 |
| 规则页第 2 节内容 | “Claim the free portion before reaching today’s deposit target, or claim the full reward after you meet it. Only the full reward counts toward your check-in.” | 始终 |
| 规则页第 3 节标题 | “Automatic top-up” | 始终 |
| 规则页第 3 节内容 | “After a successful free claim, deposits credited that same business day can trigger the remaining amount automatically. The calendar keeps a single check-in for that day.” | 始终 |
| 规则页第 4 节标题 | “Streak rewards” | 始终 |
| 规则页第 4 节内容 | “Complete 7, 15, 20 or 30 consecutive days for an extra bonus, once per milestone per cycle. The amount follows the rates in effect and your VIP level when you reach each milestone. An awarded bonus does not change with later rate updates or VIP upgrades. Make-up check-ins can complete a streak.” | 始终 |
| 规则页第 5 节标题 | “Make up a missed day” | 始终 |
| 规则页第 5 节内容 | “A qualifying deposit can grant one make-up opportunity for today, within daily and cycle limits. It applies to the earliest eligible missed day among the last seven ended eligible business days of this cycle. The free portion is paid only if you have not already received it. Your deposit balance stays intact.” | 始终 |
| 规则页第 6 节标题 | “Amounts and wagering” | 始终 |
| 规则页第 6 节内容 | “The calendar displays the configured full rewards. History lists confirmed credits. Each credited bonus carries its recorded wagering requirement.” | 始终 |
| 规则页业务日 | “Your business day” | 始终 |
| 规则页业务日 | “Daily reset” | 始终 |
| 规则页业务日 | “Next check-in” | 始终 |
| 规则页业务日 | “Current cycle” | 始终 |

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 活动没有全天启用的已结束业务日（这一天 00:00 时为停用，或这一天里停用过），对那天没有签到的玩家是豁免日，不算漏签；那天已完成或处理中的签到照常有效 | 未决定 |
| 页面允许 **默认免费比例** 留空，系统保存时拒绝并提示“默认免费比例：未填写” | 未决定 |
| 后台的 **活动名称** 在玩家端和其他地方都不显示，玩家端标题固定为“Daily Check-in” | 未决定 |
| 系统按平台登记的整日故障把业务日记为豁免日，但后台和系统都没有登记整日故障的入口 | 未决定 |
| 玩家端的错误提示用“sign in”“sign-in”指签到，例如“Please join the activity before signing in.”“Meet the deposit requirement before claiming this sign-in reward.”，页面其他地方都用“check in” | 未决定 |
| 只领了免费部分的已结束日子在日历上显示“Missed”，与真正漏签的日子相同 | 未决定 |
| 本周期补签次数用完、但仍有漏签日时，补签按钮显示“No missed day to repair”；有补签目标但今天充值没达到门槛时，次数显示“No eligible day” | 未决定 |
| 玩家的 VIP 等级不在当前配置中（例如运营启用了新等级，还没保存每日签到配置）时，签到页按配置中最低 VIP 等级显示今日奖励和日历金额，不说明原因；签到按钮显示“Claim {amount}”，`{amount}` 为“—”，不可点击 | 未决定 |
| 访客（游客账号创建失败）看到“You are not yet eligible to check in: you do not have a VIP level.”，与是否有 VIP 等级无关 | 未决定 |
| 免费部分已到账、充值没达到门槛时，如果活动已停用、账号处于封禁状态或充值在核对中，今日奖励区块显示“Deposit target met. Your {amount} top-up is being verified and credited.”和“Confirming your top-up…”，实际没有达到门槛 | 未决定 |
| 系统为没有 VIP 等级的玩家准备了 VIP1 的升级条件（“VIP1 entry requirements: total deposits ≥ {deposit} and total valid wagers ≥ {wagered} (both in USD; both requirements must be met).”），玩家端没有显示 | 未决定 |
| 节点奖励按系统发放时生效的配置计算，规则页第 4 节却写“The amount follows the rates in effect and your VIP level when you reach each milestone.”；两者只在发放晚于达成时不同，例如节点达成后账号被封禁、解除封禁后才发放 | 未决定 |
| 后台文案：节点奖励输入框的标签为“连续{node} 天（{currency}）”，“连续”和数字之间缺空格；生效规则写“模式在系统设置 → 基础设置中维护”，菜单实际为 **系统管理 > 基础设置**；操作日志的操作描述为“每日签到 save”“每日签到 switch” | 未决定 |
| 原规则下，漏签只在本周期补签次数用完后才结束周期，一直没有完成签到的玩家也按日期推进到第 29、30 天的高额日奖 | 2026-12-12 确认：新增 **每个周期漏签上限**，漏签天数按周期累计，只领免费部分算漏签，从第一次保存上限的业务日开始计数；补签上限仍按周期计算，改名为 **每个周期补签上限**；删除补签次数用完后结束周期的规则（R1、R7、R10） |

## 不做

- **活动弹窗** 不提供每日签到。
- 节点奖励不弹到账回执。
- 玩家端没有单独的签到记录页，`/daily-check-in/history` 跳转到奖励记录页。
- 补签只发那一天的免费部分，之后不补差；补签不扣玩家余额。
- 签到后 VIP 升级不补发差额；已发放的节点奖励不随配置修改或 VIP 升级变化。
