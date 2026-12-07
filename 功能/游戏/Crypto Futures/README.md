# Crypto Futures

玩家在玩家端预测加密货币价格的涨跌，按倍数开仓，随时平仓，或设置止盈止损由系统自动平仓。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | `/crypto`（币种列表页）、`/crypto/{name}`（交易页）；侧边栏 **Crypto Futures** 分组 |
| 后台入口 | 无 |
| 核对基线 | 2026-12-07；玩家端 feat/us-ui-dev@52552bff；后台 main@80ba9b7d；后端 main@2f7a9d1c；合约服务 main@104e162 |

## 目标

- 玩家查看可交易币种的实时价格、24 小时行情和走势图，判断涨跌。
- 玩家选择方向、下注金额和倍数开仓，随时手动平仓，或设置止盈价和止损价由系统自动平仓。
- 系统在价格触及强平价时自动平仓，单个仓位的亏损不超过下注金额。
- 玩家查看自己的持仓和已平仓记录，用 ROI Calculator 估算不同价格下的收益。

## 背景

Crypto Futures 是平台自营的合约交易游戏，在后台是内置平台下的预置子游戏，运营用游戏开关和维护开关控制它是否开放，见[游戏与厂家](../游戏与厂家/README.md)。玩家判断某个币种对 USDT 的价格会上涨还是下跌，选择 1 至 1000 倍的倍数放大收益和风险。其他原创游戏见[原创游戏](../原创游戏/README.md)。

## 前提

- Crypto Futures 的前台状态为“开启”时，玩家才能开新仓。状态的判断和“维护中”“关闭”时的处理见[游戏与厂家](../游戏与厂家/README.md) R5 和本篇 R11。
- 玩家已登录，游客账号视为已登录，见[注册与登录](../../账号/注册与登录/README.md)。访客只能查看行情和走势图。
- 玩家 USD 钱包的可用余额不少于 1 时，**Wager** 才能输入下注金额。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 入口和风险提示 | 作为玩家，我想从侧边栏进入 Crypto Futures 并先看到风险提示，以便了解交易风险 | 必须 | 风险提示可设为不再显示 |
| R2 | 币种列表 | 作为玩家，我想查看可交易币种的价格和涨跌幅并搜索币种，以便选择要交易的币种 | 必须 | 共 9 个币种 |
| R3 | 行情和图表 | 作为玩家，我想查看币种的实时价格、24 小时行情和走势图，以便判断涨跌 | 必须 | 无 |
| R4 | 开仓 | 作为玩家，我想选择方向、下注金额和倍数开仓，以便从价格变动中获利 | 必须 | 按系统的最新价成交 |
| R5 | 手续费类型 | 作为玩家，我想在 PnL Fee 和 Flat Fee 之间选择，以便按交易习惯支付手续费 | 应该 | 默认 PnL Fee |
| R6 | 止盈止损 | 作为玩家，我想在开仓时或持仓中设置止盈价和止损价，以便系统按目标价自动平仓 | 应该 | 无 |
| R7 | 平仓和强平 | 作为玩家，我想随时平仓，并由系统在触及止盈价、止损价或强平价时自动平仓，以便锁定结果、控制亏损 | 必须 | 亏损不超过下注金额 |
| R8 | 收益计算 | 作为玩家，我想按固定公式计算强平价、手续费和盈亏，以便预估每个仓位的结果 | 必须 | 无 |
| R9 | 仓位列表和详情 | 作为玩家，我想查看持仓和已平仓记录，以便掌握交易结果 | 必须 | 只显示自己在当前币种的仓位 |
| R10 | 玩法说明和 ROI Calculator | 作为玩家，我想查看玩法说明并估算不同价格下的收益，以便理解规则 | 可以 | ROI Calculator 没有可用入口 |
| R11 | 游戏状态和行情异常 | 作为玩家，我想在游戏维护、关闭或行情中断时知道哪些操作可用，以便管理已有仓位 | 必须 | 无 |
| R12 | 资金和记录 | 作为运营，我想明确仓位与钱包、投注记录和有效投注的关系，以便核对资金 | 必须 | 仓位不产生账变 |

### R1 入口和风险提示

玩家从侧边栏的 **Crypto Futures** 分组进入币种列表页 `/crypto`，每次打开币种列表页时先看到风险提示。

入口规则如下：

- 侧边栏是否显示 **Crypto Futures** 分组见[游戏与厂家](../游戏与厂家/README.md) R5。玩家点击分组名称进入 `/crypto`，点击右侧箭头展开或收起分组。
- 展开分组后，按币种列表的顺序列出每个币种的代码和最新价格。价格比上一次更新时高，显示绿色向上箭头；比上一次低，显示红色向下箭头；价格还没有变化时显示不着色的向上箭头。玩家点击币种进入该币种的交易页 `/crypto/{name}`。
- 玩家端没有打开侧边栏的按钮，玩家只能在有键盘的设备上按 Ctrl+B（macOS 上为 ⌘+B）打开（见[问题与结论](#问题与结论)），侧边栏的规则见[站点导航与法律页面](../../首页与内容/站点导航与法律页面/README.md) R6。

风险提示规则如下：

1. 玩家打开币种列表页时，此浏览器没有记住“不再显示”，页面弹出风险提示。弹窗标题为站点 Logo，正文共 5 段，原文见文案表。
2. 玩家勾选 **Don't Show Again** 后点击 **I acknowledge**，弹窗关闭，此浏览器以后打开币种列表页不再弹出。
3. 玩家不勾选就点击 **I acknowledge**，弹窗关闭，下次打开币种列表页时再次弹出。
4. 风险提示只在币种列表页弹出。玩家从侧边栏的币种或链接直接打开交易页时不弹出。

### R2 币种列表

币种列表页列出全部可交易币种，玩家点击卡片进入该币种的交易页。

- 页面标题为“Crypto Futures”（以大写显示），右侧为搜索框。
- 可交易的币种共 9 个，按系统设定的顺序显示：BTC（Bitcoin）、ETH（Ethereum）、SOL（Solana）、DOGE（Dogecoin）、BNB（Binance Coin）、XRP（XRP）、ADA（Cardano）、TRUMP（OFFICIAL TRUMP）、UNI（Uniswap）。每个币种按对 USDT 的价格交易。
- 玩家在搜索框输入关键词，页面按币种代码、交易对代码和全称模糊匹配，只显示匹配的卡片。没有匹配时卡片区为空，不显示提示。
- 币种数据加载失败时，卡片区为空，不显示提示。

每张卡片的内容如下：

| 位置 | 内容 |
| --- | --- |
| 左上角 | 币种图标 |
| 右上角 | 近 24 小时涨跌幅，显示为 `{涨跌幅}%`，保留 2 位小数；下跌为红色，上涨为绿色，为 0 时不着色 |
| 第 1 行 | 币种代码和最新价格，价格前加 `$` |
| **24H Vol** | 固定显示 `$0M` |
| **Leverage** | 固定显示 `100X` |

### R3 行情和图表

交易页顶部显示所选币种的最新价格和 24 小时行情，下方为走势图。价格为该币种对 USDT 的市场最新成交价，页面不标注价格来源。

页头的内容如下：

- 币种图标和最新价格，价格前加 `$`。价格以绿色显示并带向上箭头，不随涨跌变化。
- 币种切换按钮：展开后可搜索，按 BTC、ETH、SOL、DOGE、ADA、XRP、TRUMP、BNB、UNI 的顺序列出币种，玩家选择后进入该币种的交易页；搜索没有结果时显示“No results found”。
- 行情信息：币种代码和全称，两者之间用竖线分隔；“24h Vol:”后为近 24 小时内本站全部玩家在该币种开仓的 **Wager** × 倍数之和；“H:”和“L:”后为近 24 小时的最高价和最低价。行情信息显示在价格的下一行。
- 24h Vol 的数值不少于 1,000,000,000 时显示为 `{数值}B`，不少于 1,000,000 时显示为 `{数值}M`，不少于 1,000 时显示为 `{数值}K`，均保留 2 位小数；小于 1,000 时显示原值；没有数据时显示 `0`。
- 价格、涨跌幅、最高价、最低价和 24h Vol 由系统推送，页面自动更新。

走势图的规则如下：

- 右上角的下拉菜单切换图表类型：“Tick”为按秒更新的价格走势线；选择 `1s`、`1m`、`3m`、`5m`、`15m`、`30m`、`1h`、`2h`、`4h`、`12h`、`1d`、`3d`、`1M` 中的一个周期时，显示该周期的 K 线。
- 每次打开交易页时图表为“Tick”。此浏览器记住玩家上次选择的周期，没有选择过时为 `15m`。
- 图表先显示最近一段数据，玩家向左拖动时加载更早的数据，新数据实时追加。
- 鼠标悬停时显示该点的价格“{value} USDT”（K 线为收盘价），图表右侧同时标出光标所在高度对应的价格，保留 2 位小数。
- 图表数据的加载全站有上限，超过时提示“Too many requests. Please try again later.”。

### R4 开仓

玩家在下单面板选择方向、**Wager** 和 **Payout Multiplier**，点击 **Bet** 开仓，系统按收到请求时的最新价成交。

玩家在交易页图表下方点击 **New Bet**，打开标题为“Bet”的弹窗，弹窗中是下单面板。面板有 **Manual** 和 **Auto** 两个页签，默认 **Manual**；**Auto** 页签多出止盈止损设置，见 R6。两个页签共用方向、下注金额和倍数。

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Will the price go up or down?** | 方向：**Up** 看涨，**Down** 看跌 | 是 | **Up** | 二选一；选 **Up** 时 **Bet** 按钮为绿色，选 **Down** 时为红色 |
| **Wager** | 下注金额，以 USD 计；标题右侧显示“≈{amount} USDT”，{amount} 为输入框中的金额 | 是 | 1；可用余额不足 1 时为 0 | 1 至 USD 钱包可用余额（含两端），可用余额为本金加彩金，减去已冻结的金额。失焦时金额超出范围，提示“Invalid bet amount”并调整到范围内；**1/2** 和 **x2** 把金额减半或加倍，结果限制在范围内；滑块在 1 至可用余额之间调整金额；可用余额不足 1 时输入框和按钮不可用，提示“Balance is below the minimum bet”；可用余额降到当前金额以下时，金额改为可用余额并提示“Bet amount adjusted to available balance” |
| **Payout Multiplier** | 倍数，输入框前缀为 `X`；右侧显示估算的 **Bust Price** | 是 | 1 | 1 至 1000（含两端），保留 2 位小数，失焦时超出范围的值调整为 1 或 1000；滑块按 50 的整数倍取值，两端分别标注 x1“Safe”和 x1000“Wild” |

**Bust Price** 的估算方法：**Up** 为最新价 × (1 − 1 ÷ 倍数)，**Down** 为最新价 × (1 + 1 ÷ 倍数)，按币种价格精度显示。估算不含 Flat Fee 对强平价的调整，实际强平价见 R8。

开仓步骤如下：

1. 游戏前台状态为“维护中”或“关闭”，或玩家没有登录时，**Bet** 按钮不可点击。**Bet** 以大写显示。
2. 玩家点击 **Bet**。在 **Auto** 页签中，止盈止损有错误时提示“Check your take-profit and stop-loss settings.”，不提交。
3. **Wager** 为 0 时，提示“The bet amount must be greater than zero.”，不提交。
4. 系统按顺序校验：游戏前台状态为“开启”；倍数为不小于 1 的整数；下注金额大于 0；系统有该币种可用的最新价。任一项不满足时，系统拒绝开仓。
5. 系统以当前最新价作为开仓价（**Entry Price**），按 R8 计算强平价和 Flat Fee 手续费，创建状态为 Open 的仓位。在 **Auto** 页签开仓时，系统接着按 R6 设置止盈和止损。
6. 开仓成功时提示“Bet placed successfully!”，仓位列表刷新。开仓失败时提示“Your bet could not be placed. Please try again.”；系统拒绝开仓时，页面还会重新检查游戏状态（见 R11）。

开仓后，方向、下注金额和倍数保持不变，玩家可以继续开仓。同一币种可以同时持有多个仓位，方向可以不同。开仓价以系统收到请求时的最新价为准，可能与页面上显示的价格不同。

### R5 手续费类型

玩家在下单面板选择手续费类型，系统在开仓时记下所选类型并按它收取手续费，默认 **PnL Fee**。

- 下单面板底部的 **Show Fee Options** 展开或收起手续费选项，默认收起。
- 选项为 **PnL Fee** 和 **Flat Fee**，下方显示所选类型的一句说明；右侧信息图标展开完整说明。文案见文案表。
- 此浏览器记住玩家的选择，下次开仓沿用。手续费类型在开仓时确定，开仓后不能修改。

两种手续费的收取方式如下：

| 类型 | 收取方式 |
| --- | --- |
| **PnL Fee** | 开仓和平仓不收费；平仓时价格盈亏大于 0，收取其中的 10%；亏损时不收 |
| **Flat Fee** | 开仓时按 Wager × 倍数 × 0.08% 计算手续费（开仓和平仓各 0.04%），平仓时从盈亏中扣除；强平时不另外扣除。选 Flat Fee 时强平价离开仓价更近，见 R8 |

### R6 止盈止损

玩家在开仓时或持仓中为仓位设置止盈价和止损价，最新价触及时系统自动平仓（见 R7）。

开仓时在 **Auto** 页签设置：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Take Profit at Price/Profit** | 止盈：左侧 **Price** 填止盈价，右侧 **Profit** 填预期盈利（前缀 `+$`），填写一项后另一项自动换算 | 否 | 空 | 按价格填写时，预估盈利小于 0.01 提示“The take-profit price is too close to the current price.” |
| **Close Bet at Price/Loss** | 止损：左侧 **Price** 填止损价，右侧 **Loss** 填可接受的亏损（前缀 `-$`），填写一项后另一项自动换算 | 否 | 空 | 按价格填写时，预估亏损大于 **Wager** 提示“The stop-loss price is too close to the liquidation price.”；按亏损填写时，亏损大于 **Wager** 提示“The stop-loss price cannot exceed the liquidation price.” |

**Wager** 小于 0.01 时，两个字段下方都提示“The minimum wager is 0.01.”。

玩家端按最新价、**Wager** 和倍数换算，数量为 Wager ÷ 最新价 × 倍数：

- 预估盈利：**Up** 为 (止盈价 − 最新价) × 数量，**Down** 为 (最新价 − 止盈价) × 数量，截断保留 2 位小数。
- 由盈利换算止盈价：**Up** 为最新价 + 盈利 ÷ 数量，**Down** 为最新价 − 盈利 ÷ 数量，截断保留 2 位小数。
- 预估亏损：(最新价 − 止损价) × 数量，**Up** 和 **Down** 用同一公式。
- 由亏损换算止损价：**Up** 为最新价 − 亏损 ÷ 数量，**Down** 为最新价 + 亏损 ÷ 数量。

开仓成功后，系统先设置止盈、再设置止损，规则见本节的系统规则。不满足规则的一项不设置，仓位照常开出，页面不提示。

持仓中在 TP/SL 弹窗设置：

1. 玩家在 **Active Bets** 的 **Take-Profit (TP)** 或 **Stop-Loss (SL)** 列点击已设置的价格或“Add”，打开标题为“TP/SL”的弹窗。
2. 弹窗上部显示币种图标、方向箭头、“Buy”（**Up**）或“Sell”（**Down**）标签、倍数 `x{multiplier}`，以及“Entry Price”、“Mark Price”（最新价）和“Bust Price”。
3. 下部为 **Take Profit at Price (USD)** 和 **Stop Loss at Price (USD)** 两个输入框，已设置的价格自动带入，清空表示取消该项。每个输入框右侧的 **PnL (USDT)** 只读显示按开仓价估算的盈利（前缀 `+`）或亏损（前缀 `-`），算法同仓位列表的盈亏（见 R9），亏损取绝对值。
4. 输入框保留 2 位小数，失焦时超出下表范围的值调整到范围边界。
5. 玩家点击 **Submit**，系统先保存止盈、再保存止损。两项都成功时提示“Take Profit and Stop Loss set successfully”并关闭弹窗。任一项失败时提示系统返回的原因，弹窗不关闭，已保存的止盈不撤销。

| 方向 | 止盈价输入范围 | 止损价输入范围 |
| --- | --- | --- |
| **Up** | 不低于开仓价 | 强平价至开仓价（含两端） |
| **Down** | 总是调整为开仓价 | 不低于开仓价 |

系统规则如下，两种设置方式相同：

1. 仓位状态为 Open 时才能设置，否则提示“This bet is already closed.”。
2. 价格小于等于 0 时，系统取消该仓位的止盈或止损。
3. 系统没有该币种可用的最新价时拒绝设置，提示“Market price is unavailable right now. Please try again shortly.”。
4. 系统按方向校验价格，不满足时拒绝设置，提示见下表。
5. 每个仓位最多有一个止盈价和一个止损价，新值覆盖旧值。

| 方向 | 止盈价 | 止损价 |
| --- | --- | --- |
| **Up** | 高于最新价，否则提示“For a long bet, the take-profit price must be above the current price.” | 低于最新价，否则提示“For a long bet, the stop-loss price must be below the current price.” |
| **Down** | 低于最新价，否则提示“For a short bet, the take-profit price must be below the current price.” | 高于最新价，否则提示“For a short bet, the stop-loss price must be above the current price.” |

### R7 平仓和强平

仓位在玩家手动平仓、触及止盈价或止损价、触及强平价时平仓，平仓后状态变为 Closed。

手动平仓规则如下：

- 玩家在 **Active Bets** 点击 **Close**，系统以当前最新价平仓，成功时提示“Bet closed successfully”。
- 仓位已经平仓时提示“This bet is already closed.”；系统没有可用的最新价时提示“Market price is unavailable right now. Please try again shortly.”，仓位保持 Open。

系统每收到一个币种的最新价，检查该币种全部 Open 仓位，满足下表条件时自动平仓：

| 触发 | **Up** | **Down** | 平仓价 |
| --- | --- | --- | --- |
| 止盈 | 最新价 ≥ 止盈价 | 最新价 ≤ 止盈价 | 止盈价 |
| 止损 | 最新价 ≤ 止损价 | 最新价 ≥ 止损价 | 最新价 |
| 强平 | 最新价 ≤ 强平价 | 最新价 ≥ 强平价 | 强平价 |

其他规则如下：

- 每个仓位只平仓一次。手动平仓与自动平仓同时发生时，先完成的一方生效；玩家的手动平仓晚于自动平仓时，提示“This bet is already closed.”。
- 平仓后系统记录平仓价、平仓时间和盈亏（见 R8），状态变为 Closed；强平的仓位状态也是 Closed。
- 仓位没有持有期限，系统不收取资金费，也不按持有时间平仓。仓位不能撤单或退款。
- 方向为 **Up**、手续费类型为 **PnL Fee**、倍数为 1 的仓位，强平价为 0，不会被强平。

### R8 收益计算

系统按开仓价、平仓价、方向、倍数和手续费类型计算强平价、手续费和盈亏，单个仓位最多亏损 **Wager**。

1. 强平价：**Up** 为开仓价 × (1 − 1 ÷ 倍数 + m)，**Down** 为开仓价 × (1 + 1 ÷ 倍数 − m)。**PnL Fee** 时 m 为 0，**Flat Fee** 时 m 为 0.0008。
2. 手续费：**Flat Fee** 为 Wager × 倍数 × 0.08%，开仓时确定；**PnL Fee** 在平仓时按价格盈亏的 10% 收取。
3. 盈亏按以下顺序计算：
   - 平仓价达到或越过强平价（**Up** 时不高于强平价，**Down** 时不低于强平价）时，盈亏为 −Wager，不再扣手续费。
   - 否则先算价格盈亏：**Up** 为 Wager × 倍数 × (平仓价 ÷ 开仓价 − 1)，**Down** 为 Wager × 倍数 × (1 − 平仓价 ÷ 开仓价)。
   - **PnL Fee**：价格盈亏大于 0 时扣除其中的 10%，小于等于 0 时不扣。
   - **Flat Fee**：价格盈亏减去手续费。
4. 页面上显示的盈亏和 ROI 由玩家端计算，不扣手续费，见 R9。

以 Wager 10、倍数 10、方向 **Up**、开仓价 100,000 为例：

| 手续费类型 | 强平价 | 平仓价 101,000 | 平仓价 99,000 | 最新价跌到强平价及以下 |
| --- | --- | --- | --- | --- |
| **PnL Fee** | 90,000 | 价格盈亏 1，扣手续费 0.1，盈亏 0.9 | 盈亏 -1 | 强平，盈亏 -10 |
| **Flat Fee**（手续费 0.08） | 90,080 | 盈亏 0.92 | 盈亏 -1.08 | 强平，盈亏 -10 |

### R9 仓位列表和详情

已登录的玩家在交易页图表下方查看自己在当前币种的仓位，按开仓时间从新到旧排列。

- 页签为“Active Bets”“Closed Bets”和“Public Bets”，默认“Active Bets”。“Active Bets”显示状态为 Open 的仓位，“Closed Bets”显示状态为 Closed 和 Liquidated 的仓位，“Public Bets”始终为空。
- 列表不分页，显示该币种的全部仓位。仓位被系统自动平仓时，列表实时更新。没有仓位时只显示表头。
- 代码中页签右侧还有 **How It Works** 和 **ROI Calculator** 按钮，两者在手机版式中隐藏，而玩家端始终按手机版式显示，所以在任何宽度下都不出现，见 R10。

列表字段如下：

| 列 | Active Bets | Closed Bets |
| --- | --- | --- |
| **Player** | 当前玩家的名称 | 同左 |
| **Bet** | 币种图标和方向箭头：**Up** 为绿色向上，**Down** 为红色向下 | 同左 |
| **Entry Price** | 开仓价，按币种价格精度显示 | 同左 |
| **Wager** | 下注金额，显示为 `${wager}` | 同左 |
| **Bust Price** | 强平价，按币种价格精度显示 | 同左 |
| **Multiplier** | 倍数，显示为 `x{multiplier}` | 同左 |
| **Exit Price** | 不显示此列 | 平仓价，按币种价格精度显示；没有时显示 `-` |
| 盈亏 | 列名为“Realized P&L”，按最新价计算 | 列名为“P&L”，按平仓价计算 |
| ROI | 列名为“Realized ROI”，按最新价计算 | 列名为“ROI”，按平仓价计算 |
| **Fee Type** | “PnL Fee”或“Flat Fee”；没有时显示 `-` | 同左 |
| **Fee Amount** | Flat Fee 的手续费，显示为 `${金额}`，保留 2 位小数；PnL Fee 显示 `-` | 同左 |
| **Take-Profit (TP)** | 已设置时显示止盈价和编辑图标，价格前加 `$`；未设置时显示“Add”；点击打开 TP/SL 弹窗 | 不显示此列 |
| **Stop-Loss (SL)** | 规则同 **Take-Profit (TP)**，显示止损价 | 不显示此列 |
| **Action** | **Close** 按钮，见 R7 | **Details** 按钮 |

盈亏和 ROI 的显示规则如下：

- 盈亏：**Up** 为 (平仓价或最新价 − 开仓价) × Wager ÷ 开仓价 × 倍数，**Down** 取相反数，截断保留 2 位小数，显示为 `${盈亏}`；大于 0 为绿色，小于 0 为红色。
- ROI：盈亏 ÷ Wager × 100%，截断保留 2 位小数，最低显示 -100%，颜色规则同盈亏。鼠标悬停时显示“A variable fee was charged as a fraction of profits upon closing the trade”和“Check ROI Calculator for more details”。
- 两者都不扣手续费，与系统按 R8 记录的盈亏不同。

玩家点击 **Details** 打开仓位详情浮层，显示币种图标、方向箭头、平仓时间，以及“Entry Price”“Bust Price”“Wager Amount”“Profit & Loss”“Multiplier”“ROI”“Exit Price”“Status”和站点 Logo。平仓时间按美东时间显示，格式见[通用规则](../../通用规则/README.md)。“Status”显示为“Open”“Closed”或“Liquidated”。盈亏和 ROI 的算法同列表。

### R10 玩法说明和 ROI Calculator

玩家在交易页打开 How It Works 查看玩法说明。ROI Calculator 按假设的开仓价估算不同价格变动下的收益，但玩家端没有能打开它的入口。

How It Works 的规则如下：

- 入口为交易页图表下方的 **How It Works**，没有登录时也显示。
- 弹窗标题为“How It Works”，显示 6 张示意图，每张图下方一段说明，原文见文案表。

ROI Calculator 的规则如下：

- 交易页图表下方的 **ROI Calculator** 按钮点击无反应。代码中能打开 ROI Calculator 的是仓位列表页签右侧的 **ROI Calculator**，这个按钮在手机版式中隐藏，而玩家端始终按手机版式显示，所以在任何宽度下都不出现（见[问题与结论](#问题与结论)）。
- 以下是代码中的弹窗内容：弹窗标题为“ROI Calculator”，包含输入项和结果表；结果表在手机版式中也隐藏。

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **Entry Price** | 假设的开仓价；右侧下拉框选择币种（占位文字“Select Crypto”），币种决定 **Exit Price** 的显示精度和 **Bust Price** 的估算 | 是 | 0；币种为当前交易页的币种 | 无 |
| **Will the price go up or down?** | 方向 **Up** 或 **Down** | 是 | **Up** | 无 |
| **Bet sum** | 下注金额 | 是 | 1 | 同 R4 的 **Wager** |
| **Payout Multiplier** | 倍数；**Bust Price** 按所选币种的最新价估算，不按 **Entry Price** | 是 | 1 | 同 R4 的 **Payout Multiplier** |
| 手续费类型 | **PnL Fee** 或 **Flat Fee**，选项始终展开 | 是 | 玩家在下单面板的选择 | 无 |

- 玩家点击 **Reset fields**，方向恢复为 **Up**，**Entry Price** 和 **Bet sum** 恢复为 0，倍数恢复为 1，手续费类型恢复为 **PnL Fee**。
- 结果表按价格变动 -100%、-50%、-10%、-5%、-1%、-0.5%、-0.1%、-0.05%、-0.01%、0%、0.01%、0.05%、0.1%、0.5%、1%、5%、10%、50%、100%、1000% 列出 20 行，表头以大写显示。上涨的行为绿色，下跌的行为红色。

| 列 | 内容 |
| --- | --- |
| “Price move” | 价格变动百分比 |
| “ROI” | 按 R9 的方法计算 ROI 后扣除手续费：PnL Fee 扣除正盈利的 10%，Flat Fee 扣除 Bet sum × 0.08%；最低 -100% |
| “Exit Price” | Entry Price × (1 + 价格变动)，按所选币种的价格精度显示 |
| “P&L” | Bet sum × (1 + ROI ÷ 100)，前加 `$` |

### R11 游戏状态和行情异常

游戏维护或关闭时玩家不能开新仓，已有仓位照常平仓；行情中断时开仓、平仓和设置止盈止损暂停。

游戏状态的规则如下：

- 前台状态的判断见[游戏与厂家](../游戏与厂家/README.md) R5。
- 状态为“关闭”时，玩家打开 `/crypto` 或交易页显示 404 页面，侧边栏不显示 **Crypto Futures** 分组。
- 状态为“维护中”时，页面照常打开，顶部显示“This game is under maintenance. New rounds are paused; a round already in progress can still be finished.”和 **Check again** 按钮，**Bet** 不可点击。
- 玩家停留在交易页期间状态变为“维护中”或“关闭”时，玩家开仓失败后页面重新检查状态，顶部显示维护提示或“This game is closed to new rounds. Existing positions can still be managed and closed.”和 **Check again**，**Bet** 不可点击，页面不跳转 404。
- 玩家点击 **Check again**，页面重新检查状态。状态恢复为“开启”时提示消失，**Bet** 恢复可点击；检查请求失败时保持原状态。
- 状态为“维护中”或“关闭”时，玩家在交易页仍能平仓和设置止盈止损，系统照常执行止盈、止损和强平。
- 页面打开时读取不到游戏状态，页面照常显示，系统在开仓时仍按状态校验。系统暂时无法确认游戏状态时，拒绝开新仓。

行情异常的规则如下：

- 系统没有某个币种可用的最新价时（行情中断或该币种没有报价），开仓失败并提示“Your bet could not be placed. Please try again.”；平仓和设置止盈止损提示“Market price is unavailable right now. Please try again shortly.”。
- 行情中断期间页面上的价格停止更新，系统不触发止盈、止损和强平；行情恢复后，系统按新的最新价检查。

其他失败的提示如下，用于平仓、设置止盈止损、加载仓位列表和图表；开仓失败统一提示“Your bet could not be placed. Please try again.”：

- 登录状态失效：“Your session has expired. Please try again.”
- 网络中断：“Connection failed. Please check your connection and try again.”
- 其他错误：“Something went wrong. Please try again later.”

### R12 资金和记录

Crypto Futures 的仓位不经过玩家钱包：开仓不扣款，平仓不入账，不产生账变和投注记录。

- 开仓时系统不从玩家钱包扣除 **Wager**；平仓和强平时系统不把盈亏计入钱包。玩家端的 **Wager** 上限仍按钱包可用余额计算（见 R4）。
- 仓位不产生账变，不出现在[交易与投注记录](../../资金/交易与投注记录/README.md)中，玩家只能在交易页的仓位列表查看。
- 仓位不计入[有效投注](../../资金/打码/README.md)，不减少打码要求，也不计入[排行榜活动](../../活动/排行榜活动/README.md)和[玩家排行榜](../../会员运营/玩家排行榜/README.md)。

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 币种列表页 `/crypto` | 侧边栏 **Crypto Futures** 分组名称 | 标题、搜索框和币种卡片，见 R2 |
| 风险提示弹窗 | 打开币种列表页 | 风险提示正文、**Don't Show Again** 和 **I acknowledge**，见 R1 |
| 交易页 `/crypto/{name}` | 币种卡片；侧边栏的币种；交易页页头的币种切换 | 页头行情、走势图、**New Bet**、**How It Works**、**ROI Calculator** 和仓位列表，见 R3、R4、R9、R10 |
| 下单弹窗 | 交易页的 **New Bet** | 标题为“Bet”，内容为下单面板，见 R4 |
| TP/SL 弹窗 | **Active Bets** 的 **Take-Profit (TP)** 或 **Stop-Loss (SL)** 列 | 修改止盈价和止损价，见 R6 |
| 仓位详情浮层 | **Closed Bets** 的 **Details** | 仓位的开仓、平仓和盈亏信息，见 R9 |
| How It Works 弹窗 | 交易页图表下方的 **How It Works** | 6 张示意图和说明，见 R10 |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 访客 | 玩家没有登录 | 可以查看行情和走势图；**Bet** 不可点击；不显示仓位列表 |
| 加载中或币种不存在 | 币种数据还没有加载完成，或地址中的币种不在列表中 | 交易页内容区为空白 |
| 币种列表为空 | 币种数据加载失败，或搜索没有匹配 | 卡片区为空，不显示提示 |
| 余额不足 | USD 钱包可用余额小于 1 | **Wager** 不可输入，提示“Balance is below the minimum bet”；在 **Manual** 页签点击 **Bet** 提示“The bet amount must be greater than zero.”，在 **Auto** 页签点击提示“Check your take-profit and stop-loss settings.” |
| 没有仓位 | 当前币种没有该页签对应状态的仓位；“Public Bets”始终如此 | 只显示表头 |
| 维护中 | 游戏前台状态为“维护中” | 顶部显示维护提示和 **Check again**；**Bet** 不可点击；已有仓位照常管理 |
| 关闭 | 游戏前台状态为“关闭” | 打开页面显示 404；停留在交易页时顶部显示关闭提示和 **Check again**，**Bet** 不可点击 |
| 行情中断 | 系统没有可用的最新价 | 价格停止更新；开仓、平仓和设置止盈止损失败 |
| 已平仓 | 仓位状态为 Closed | 仓位移到“Closed Bets”，**Action** 列显示 **Details** |

### 文案

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| 侧边栏分组、币种列表页标题 | “Crypto Futures” | 始终；列表页标题以大写显示 |
| 币种列表页搜索框 | “Search coins” | 搜索框为空时 |
| 币种卡片 | “24H Vol”、“Leverage” | 始终 |
| 风险提示正文第 1 段 | “Crypto currency trading carries a high level of risk and you may lose all your funds.” | 弹出风险提示时 |
| 风险提示正文第 2 段 | “Please be mindful that the higher the multiplier you use, the more risky the bet will be. But in any circumstances, you cannot lose more than your wager.” | 弹出风险提示时 |
| 风险提示正文第 3 段 | “Keep your bet open for longer than 8 hours and you might incur or receive hourly funding payments, depending on market conditions. When the market is bullish, the funding rate is positive and long traders pay short traders. When the market is bearish, the funding rate is negative and short traders pay long traders.” | 弹出风险提示时 |
| 风险提示正文第 4 段 | “Funding payments are paid directly from your balance. Make sure you have enough to cover your bets if you're planning to have them open for longer than 8 hours. Otherwise, your bets might get closed automatically.” | 弹出风险提示时 |
| 风险提示正文第 5 段 | “*Crypto trading is not gambling, and therefore not covered by our gaming license. Utilising multiple accounts to circumvent maximum position size is strictly prohibited and can result in account penalties.” | 弹出风险提示时 |
| 风险提示复选框和按钮 | “Don't Show Again”、“I acknowledge” | 弹出风险提示时；按钮以大写显示 |
| 交易页页头 | “24h Vol:”、“H:”、“L:” | 始终 |
| 币种切换 | “No results found” | 搜索没有匹配的币种 |
| 图表类型菜单 | “Tick” | 始终 |
| 图表悬停提示 | “{value} USDT” | 鼠标悬停在图表上 |
| 交易页图表下方 | “New Bet”、“How It Works”、“ROI Calculator” | 始终 |
| 下单弹窗标题 | “Bet” | 点击 **New Bet** |
| 下单面板页签 | “Manual”、“Auto” | 始终 |
| 下单面板 | “Will the price go up or down?”、“Up”、“Down”、“Wager”、“≈{amount} USDT”、“Payout Multiplier”、“Bust Price”、“Safe”、“Wild” | 始终 |
| 下单按钮 | “Bet” | 始终；以大写显示 |
| 倍数输入框占位文字 | “Minimum $1.00” | 倍数输入框为空时 |
| 下注金额按钮 | “1/2”、“x2” | 始终 |
| 下注金额提示 | “Invalid bet amount” | 失焦时金额超出范围 |
| 下注金额提示 | “Balance is below the minimum bet” | USD 钱包可用余额小于 1 |
| 轻提示 | “Bet amount adjusted to available balance” | 可用余额降到下注金额以下 |
| **Auto** 页签 | “Take Profit at Price/Profit”、“Close Bet at Price/Loss”、“Price”、“Profit”、“Loss” | 始终 |
| **Auto** 页签字段下方 | “The minimum wager is 0.01.” | **Wager** 小于 0.01 |
| **Auto** 页签字段下方 | “The take-profit price is too close to the current price.” | 按价格填写的止盈预估盈利小于 0.01 |
| **Auto** 页签字段下方 | “The stop-loss price is too close to the liquidation price.” | 按价格填写的止损预估亏损大于 **Wager** |
| **Auto** 页签字段下方 | “The stop-loss price cannot exceed the liquidation price.” | 按亏损填写的止损大于 **Wager** |
| 轻提示 | “Check your take-profit and stop-loss settings.” | **Auto** 页签有止盈止损错误时点击 **Bet** |
| 轻提示 | “The bet amount must be greater than zero.” | **Wager** 为 0 时点击 **Bet** |
| 轻提示 | “Bet placed successfully!” | 开仓成功 |
| 轻提示 | “Your bet could not be placed. Please try again.” | 开仓失败 |
| 手续费选项 | “Show Fee Options”、“PnL Fee”、“Flat Fee” | 始终；选项在展开后显示 |
| 手续费说明 | “A fraction of your profits (if any) is taken when you close the trade” | 选中 **PnL Fee** |
| 手续费说明 | “0.040% per entry and exit trades of $100 including slippage” | 选中 **Flat Fee** |
| 手续费信息浮层第 1 段 | “With a PnL fee, you don't pay any fees to open or close the trade, and only a fraction of your profits (if any) is taken when you close the trade” | 点击信息图标 |
| 手续费信息浮层第 2 段 | “With a flat fee enabled, you receive 100% of your profits but prepay a flat fee that covers your entry, exit, and slippage before entering the trade, like on a regular exchange” | 点击信息图标 |
| 手续费信息浮层第 3 段 | “Flat fee is calculated as a percentage of your position (wager * multiplier)” | 点击信息图标 |
| 手续费信息浮层第 4 段 | “Check ROI Calculator for more details” | 点击信息图标 |
| 仓位列表页签 | “Active Bets”、“Closed Bets”、“Public Bets” | 已登录 |
| 仓位列表表头 | “Player”、“Bet”、“Entry Price”、“Wager”、“Bust Price”、“Multiplier”、“Exit Price”、“Realized P&L”、“P&L”、“Realized ROI”、“ROI”、“Fee Type”、“Fee Amount”、“Take-Profit (TP)”、“Stop-Loss (SL)”、“Action” | 已登录；各页签显示的列见 R9 |
| 仓位列表单元格 | “Add”、“Close”、“Details” | 见 R9 |
| ROI 悬停提示 | “A variable fee was charged as a fraction of profits upon closing the trade”、“Check ROI Calculator for more details” | 鼠标悬停在 ROI 上 |
| 轻提示 | “Bet closed successfully” | 手动平仓成功 |
| 仓位详情浮层 | “Entry Price”、“Bust Price”、“Wager Amount”、“Profit & Loss”、“Multiplier”、“ROI”、“Exit Price”、“Status” | 点击 **Details** |
| 仓位状态 | “Open”、“Closed”、“Liquidated” | 仓位详情浮层 |
| TP/SL 弹窗 | “TP/SL”、“Buy”、“Sell”、“Entry Price”、“Mark Price”、“Bust Price”、“Take Profit at Price (USD)”、“Stop Loss at Price (USD)”、“PnL (USDT)”、“Submit” | 打开弹窗时 |
| 轻提示 | “Take Profit and Stop Loss set successfully” | 止盈止损保存成功 |
| 轻提示 | “This bet is already closed.” | 仓位已平仓时平仓或设置止盈止损 |
| 轻提示 | “This bet could not be found.” | 仓位不存在或不属于当前玩家 |
| 轻提示 | “Market price is unavailable right now. Please try again shortly.” | 系统没有可用的最新价时平仓或设置止盈止损 |
| 轻提示 | “For a long bet, the take-profit price must be above the current price.” | **Up** 仓位的止盈价不高于最新价 |
| 轻提示 | “For a short bet, the take-profit price must be below the current price.” | **Down** 仓位的止盈价不低于最新价 |
| 轻提示 | “For a long bet, the stop-loss price must be below the current price.” | **Up** 仓位的止损价不低于最新价 |
| 轻提示 | “For a short bet, the stop-loss price must be above the current price.” | **Down** 仓位的止损价不高于最新价 |
| 轻提示 | “Too many requests. Please try again later.” | 图表数据的加载超过全站上限 |
| 轻提示 | “Your session has expired. Please try again.” | 登录状态失效 |
| 轻提示 | “Connection failed. Please check your connection and try again.” | 网络中断 |
| 轻提示 | “Something went wrong. Please try again later.” | 其他错误 |
| How It Works 弹窗标题 | “How It Works” | 打开弹窗时 |
| How It Works 第 1 张图 | “Choose the cryptocurrency that you would like to start trading.” | 打开弹窗时 |
| How It Works 第 2 张图 | “Bet on the price going up if you think the price will rise. If the price goes up, you will generate profit.” | 打开弹窗时 |
| How It Works 第 3 张图 | “Bet on the price going down if you think the price will fall. If the price goes down, you will generate profit.” | 打开弹窗时 |
| How It Works 第 4 张图 | “Pick a multiplier to maximise your bet. Setting a higher multiplier increases the risk of your bet.” | 打开弹窗时 |
| How It Works 第 5 张图 | “Cashout at any time, profit or loss. Set profit or loss targets to automatically cashout your bets.” | 打开弹窗时 |
| How It Works 第 6 张图 | “Keep your bet open for longer than 8 hours and you might incur or receive hourly funding payments, depending on market conditions.” | 打开弹窗时 |
| 交易页顶部 | “This game is under maintenance. New rounds are paused; a round already in progress can still be finished.” | 游戏前台状态为“维护中” |
| 交易页顶部 | “This game is closed to new rounds. Existing positions can still be managed and closed.” | 停留在交易页期间游戏前台状态变为“关闭” |
| 交易页顶部按钮 | “Check again” | 显示维护或关闭提示时 |

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 开仓不扣 **Wager**、平仓不把盈亏计入钱包，仓位不产生账变；风险提示却写“you may lose all your funds”，**Wager** 也按钱包可用余额限制 | 未决定 |
| 风险提示和 How It Works 写持仓超过 8 小时会按小时收付资金费、余额不足时仓位可能被自动平仓，系统没有资金费；风险提示提到的“maximum position size”页面上没有说明 | 未决定 |
| 强平的仓位状态为 Closed，系统不使用 Liquidated，玩家无法区分强平和其他平仓 | 未决定 |
| 仓位列表和详情中的盈亏、ROI 由玩家端按价格计算，不扣手续费，与系统记录的盈亏不同；**Fee Amount** 不显示 PnL Fee 的实收金额；ROI 悬停提示不论手续费类型都说明 PnL Fee | 未决定 |
| “Active Bets”的盈亏和 ROI 列名为“Realized P&L”“Realized ROI”，显示的却是未平仓的浮动盈亏；“Closed Bets”反而用“P&L”“ROI” | 未决定 |
| 下单面板和 ROI Calculator 的 **Bust Price** 不含 Flat Fee 对强平价的调整，与系统计算的强平价不同 | 未决定 |
| 倍数输入框接受 2 位小数，系统只接受整数倍数，输入小数时开仓失败；滑块拖到最左端时倍数变为 0，输入框仍显示 1.00，**Bust Price** 显示 0（**Up**）或最新价的 2 倍（**Down**），开仓失败；倍数输入框为空时的占位文字是下注金额的“Minimum $1.00” | 未决定 |
| 方向为 **Down** 时在 **Auto** 页签按价格填写止损，玩家端按 **Up** 的公式估算亏损，显示的亏损和提示不正确 | 未决定 |
| TP/SL 弹窗把 **Down** 仓位的止盈价总是调整为开仓价，无法设置其他止盈价；弹窗的价格只保留 2 位小数，价格较低的币种（如 DOGE）无法设置精确价格；输入范围按开仓价限制，系统按最新价校验 | 未决定 |
| 开仓时设置的止盈止损不满足系统规则时，系统照常开仓但不设置该项，页面仍提示“Bet placed successfully!” | 未决定 |
| 开仓失败统一提示“Your bet could not be placed. Please try again.”，不显示系统给出的原因（游戏不可用、行情不可用、倍数或金额无效），与[游戏与厂家](../游戏与厂家/README.md) R5 中开新局被拒时的提示也不同 | 未决定 |
| 游戏前台状态为“关闭”时打开 `/crypto` 和交易页都显示 404，没有停留在交易页的玩家无法查看和平仓已有仓位，与关闭开关时的说明“已有仓位仍可管理和平仓”不一致 | 未决定 |
| 币种卡片的 **24H Vol** 固定显示 `$0M`，**Leverage** 固定显示 `100X`，实际倍数上限为 1000 | 未决定 |
| 页头的“24h Vol:”显示本站玩家的仓位金额合计，名称容易被理解为市场成交量 | 未决定 |
| 交易页页头的最新价始终为绿色并带向上箭头，不随涨跌变化 | 未决定 |
| “Public Bets”页签始终为空 | 未决定 |
| 玩家端没有打开侧边栏的按钮，侧边栏只能在有键盘的设备上按 Ctrl+B 或 ⌘+B 打开；Crypto Futures 在侧边栏之外没有入口，手机上只能直接打开链接进入（R1） | 未决定 |
| 风险提示只在币种列表页弹出，从侧边栏的币种或链接直接打开交易页时不弹出 | 未决定 |
| 玩家端打不开 ROI Calculator：交易页图表下方的 **ROI Calculator** 按钮点击无反应；仓位列表页签右侧的 **How It Works**、**ROI Calculator** 按钮和 ROI Calculator 弹窗的代码还在，但玩家端始终按手机版式显示，这两个按钮不出现，弹窗的结果表在手机版式中也隐藏，弹窗文案（如“Select Crypto”“Reset fields”和结果表表头“Price move”“P&L”）玩家都看不到；下单面板的手续费信息浮层和仓位列表的 ROI 悬停提示仍让玩家查看 ROI Calculator（R5、R9、R10） | 未决定 |
| ROI Calculator 的代码中，Flat Fee 按 Bet sum × 0.08% 扣除，系统按 Wager × 倍数 × 0.08% 收取；“P&L”列显示 Bet sum × (1 + ROI ÷ 100)，是回报总额而不是盈亏 | 未决定 |

## 不做

- 后台没有 Crypto Futures 的仓位查询、币种管理和参数配置页面，运营只能用游戏开关和维护开关控制开放状态，见[游戏与厂家](../游戏与厂家/README.md)。
- 不提供挂单、部分平仓、加仓和追加保证金，也不能修改已开仓位的方向、倍数或手续费类型。
