# 代理与佣金

玩家用自己的推广码邀请好友注册，好友充值和有效投注时按后台配置为玩家产生佣金，玩家到可领取时间后手动领取到 USD 钱包；运营在后台配置返佣规则，查看代理和每笔佣金。

| 项目 | 内容 |
| --- | --- |
| 文档状态 | 已定稿 |
| 文档负责人 | @Valliam |
| Jira | 无 |
| 玩家端入口 | 邀请页 `/account/invite`（账户页的 **Invite**）；推广页 `/affiliate`（侧边栏菜单 **Affiliate**）；侧边栏推广卡片的 **Copy Link** |
| 后台入口 | **代理管理 > 代理列表**、**代理管理 > 佣金记录**、**代理管理 > 代理配置** |
| 核对基线 | 2026-12-07；玩家端 feat/us-ui-dev@d72303c4；后台 main@4f3282ef；后端 main@7a0979b6 |

## 目标

- 每个玩家有固定的推广码和邀请链接，好友通过邀请链接注册后成为玩家的下级。
- 下级每笔充值和有效投注按后台配置的比例为玩家产生佣金，佣金等满锁定时间后开放领取。
- 玩家一次领取全部可领取的佣金到 USD 钱包的彩金，领取的佣金按配置的倍数生成打码要求。
- 运营配置返佣比例、投注阶梯、解锁时间和参与范围，每次保存发布一个新版本；运营查看每个代理的下级和每笔佣金。

## 背景

本功能是直属一级返佣。本篇使用以下说法：

- 代理：有推广码的玩家账号。玩家端第一次读取账号的推广信息时，系统为账号生成推广码（R1），所以绝大多数账号都是代理。
- 下级：通过代理的推广码注册、与代理建立邀请关系的账号。系统只计直属一级，下级邀请的玩家不是原代理的下级。
- 佣金：下级的充值产生充值佣金（R6），下级的有效投注产生投注佣金（R7）。佣金按 USD 计算和发放。

玩家端有两个页面展示同一套推广数据：邀请页 `/account/invite` 和推广页 `/affiliate`，两个页面都能复制邀请链接和领取佣金。后台在 **代理管理** 下提供代理列表、佣金记录和代理配置三个页面。

佣金领取后产生的打码要求和有效投注的口径见[打码](../../资金/打码/README.md)，注册时邀请关系的初始化见[注册与登录](../../账号/注册与登录/README.md)。[邀请宝箱](../../活动/邀请宝箱/README.md)按同一邀请关系发放好友奖励，与佣金分开计算。下级的推广渠道和推广商归属见[推广渠道](../推广渠道/README.md)。

## 前提

- 运营有“查看代理列表”权限才能打开 **代理列表**，有“查看佣金记录”权限才能打开 **佣金记录**，有“查看代理配置”权限才能打开 **代理配置**；保存配置还需要“编辑代理配置”权限。
- 运营有“查看会员列表”权限时，佣金记录才显示 **佣金受益人** 和 **来源会员（下级）** 两个筛选条件。
- 运营有“查看用户标签”权限，并有“查看推广渠道”“新增推广渠道”“编辑推广渠道”中任一权限时，代理配置的 **参与标签** 和 **参与渠道** 才有选项。
- 运营在 **代理管理 > 代理配置** 保存过配置并打开 **启用返佣**。没有保存过或关闭时，系统不产生佣金。
- 玩家有账号。访客打开玩家端页面时，系统自动为其创建游客账号；游客账号也有推广码，也能领取佣金。
- 领取佣金时，玩家的 USD 钱包没有关闭。

## 需求

| 编号 | 标题 | 用户故事 | 重要性 | 说明 |
| --- | --- | --- | --- | --- |
| R1 | 推广码和邀请链接 | 作为玩家，我想获得固定的推广码和邀请链接，以便邀请好友注册 | 必须 | 第一次读取时生成 |
| R2 | 邀请关系 | 作为运营，我想系统在好友创建账号时按推广码绑定邀请关系且之后不变，以便佣金归属明确 | 必须 | 只计直属一级 |
| R3 | 返佣配置 | 作为运营，我想配置返佣比例、投注阶梯、解锁时间和领取后流水倍数并发布为新版本，以便调整返佣政策 | 必须 | 保存即生效 |
| R4 | 参与范围和计入上限 | 作为运营，我想按用户标签、推广渠道和注册设备、注册 IP 限定产生佣金的下级，以便控制返佣对象 | 应该 | 无 |
| R5 | 佣金产生条件 | 作为运营，我想系统只为符合当前配置的下级产生佣金，以便返佣按规则发放 | 必须 | 无 |
| R6 | 充值佣金 | 作为玩家，我想下级每笔充值都为我产生佣金，以便从邀请中获得收益 | 必须 | 按充值返佣比例 |
| R7 | 投注佣金 | 作为玩家，我想下级每笔有效投注都按阶梯为我产生佣金，以便下级投注越多收益越高 | 必须 | 按累计有效投注定档 |
| R8 | 可领取时间 | 作为运营，我想佣金等满锁定天数后在每日开放时间才能领取，以便留出核对时间 | 必须 | 无 |
| R9 | 来源撤销 | 作为运营，我想系统在来源投注被取消或来源充值被冲正时作废未领取的佣金，以便不为无效来源付佣金 | 应该 | 无 |
| R10 | 领取佣金 | 作为玩家，我想一次领取全部可领取的佣金到 USD 钱包，以便使用佣金 | 必须 | 带打码要求 |
| R11 | 邀请页 | 作为玩家，我想在邀请页复制邀请链接、查看下级和佣金并领取，以便管理邀请收益 | 必须 | 无 |
| R12 | 推广页 | 作为玩家，我想在推广页查看推广信息、佣金明细和返佣规则，以便了解怎么获得佣金 | 应该 | 含占位内容 |
| R13 | 推广条款 | 作为玩家，我想查看推广条款，以便了解参与推广的约定 | 可以 | 内容固定 |
| R14 | 代理列表 | 作为运营，我想按会员和推广码查询代理并查看邀请人数和佣金汇总，以便掌握代理情况 | 应该 | 无 |
| R15 | 代理详情和邀请用户 | 作为运营，我想查看某个代理的下级和佣金明细，以便核对代理收益 | 应该 | 无 |
| R16 | 佣金记录 | 作为运营，我想按佣金受益人和来源会员查询每笔佣金，以便核对佣金发放 | 应该 | 无 |

### R1 推广码和邀请链接

每个玩家账号有一个固定的推广码，邀请链接是站点首页地址加上推广码。

规则如下：

- 有玩家账号（包括游客账号）时，玩家端加载任何使用主布局的页面（[嵌入模式](../../首页与内容/站点导航与法律页面/README.md)除外）都读取玩家的推广信息，用于侧边栏推广卡片的邀请链接，不论侧边栏是否打开；推广页和邀请页也读取推广信息。账号还没有推广码时，系统在第一次读取时生成推广码，账号同时成为代理，出现在 **代理列表**（R14）中。游客账号同样生成。
- 推广码为 8 位，字符取自 `ABCDEFGHJKLMNPQRSTUVWXYZ23456789`（不含 0、1、I、O），不与其他推广码重复，生成后不变。
- 邀请链接是玩家当前访问的站点首页地址加上 `code` 参数：邀请页的链接为 `{origin}/?code={code}`，推广页和侧边栏的链接为 `{origin}?code={code}`，`{code}` 是推广码。两种链接打开的都是首页。
- 玩家在三个位置复制邀请链接：邀请页的 **Copy**（R11）、推广页 **Referral Link** 旁的 **Copy**（R12）和侧边栏推广卡片的 **Copy Link**。推广页还单独提供推广码的复制（R12）。
- 侧边栏打开且有玩家账号时，侧边栏顶部显示推广卡片：“Refer Friends and Earn Commissions”和 **Copy Link**。玩家点击 **Copy Link** 后，玩家端复制邀请链接并提示“Copy success”。
- 玩家端没有分享到社交平台的功能，推广页的分享图标见 R12。

### R2 邀请关系

访客打开邀请链接后创建的账号，与推广码所属的代理建立邀请关系；关系建立后不再变化。

绑定规则如下：

- 系统只在创建账号时绑定邀请关系，账号创建流程见[注册与登录](../../账号/注册与登录/README.md)：
  - 创建游客账号时，使用当前页面链接中的推广码（`code` 参数）。
  - 正式注册时，使用玩家端保存的推广码。访客每打开一次带 `code` 参数的链接，玩家端保存其中的推广码（去掉首尾空格），后打开的覆盖先打开的。
- 推广码须与某个代理的推广码完全一致，区分大小写。推广码不存在时，系统不绑定，账号照常创建，玩家看不到提示。
- 每个账号只有一个邀请人。账号已有邀请关系时，系统不再绑定。
- 已有账号的玩家打开邀请链接，邀请关系不变。游客账号在[账户中心](../../账号/账户中心/README.md)转为正式账号后，账号不变，邀请关系也不变。
- 邀请时间等于账号的创建时间。
- 关系建立后，系统按新的邀请关系重新计算邀请人和下级的用户标签，见[用户标签](../../会员运营/用户标签/README.md)。
- 系统和后台都不提供更换或解除邀请关系的操作。
- 运营在[会员详情](../../会员运营/会员详情/README.md)的 **上级代理** 中查看玩家的邀请人。

### R3 返佣配置

运营在 **代理管理 > 代理配置** 设置返佣规则；每次保存发布一个新版本，立即生效。

页面规则如下：

- 页面顶部提示的标题为“当前版本：”加版本号（例如 V3），还没有保存过时版本号的位置显示“尚未创建”。提示内容为“每次保存都会创建不可变的新版本，历史佣金仍使用产生时的比例和解锁时间。首版仅支持直属一级返佣。”。
- 页面打开时，表单填入当前版本的配置；还没有保存过时，填入下表的默认值。
- 运营没有“编辑代理配置”权限时，所有字段不可修改，页面不显示 **删除**、**新增阶梯** 和 **保存并发布新版本**。
- 运营修改字段时，不符合校验的字段下方立即显示提示。

**基础设置** 卡片的说明为“配置返佣比例、领取时间以及运营时区。”，字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **配置名称** | 配置的名称，玩家端不显示 | 是 | “默认代理返佣” | 为空时提示“请输入配置名称”；保存时去掉首尾空格 |
| **运营时区** | 计算可领取时间所用的时区（R8） | 是 | 业务时区，目前为 `America/New_York` | 文本输入，填写 IANA 时区名称；页面不校验，系统拒绝空值和无效的时区（见下方校验顺序第 6 条） |
| **启用返佣** | 开关；关闭时不产生新佣金，已产生的佣金仍可领取 | 否 | 关闭 | 开或关 |
| **充值返佣比例（0～100%）** | 下级每笔充值的返佣比例（R6） | 是 | 0 | 0 至 100（含两端），最多 4 位小数；为空时提示“请输入充值返佣比例”，不是非负数字时提示“充值返佣比例须为非负的有效数字”，超过 4 位小数时提示“充值返佣比例最多 4 位小数”，超出范围时提示“充值返佣比例须在 0～100 之间” |
| **领取后流水倍数** | 领取佣金后生成打码要求的倍数（R10） | 是 | 0 | 不小于 0，最多 20 位整数、8 位小数；为空时提示“请输入领取后流水倍数”，不是非负数字时提示“领取后流水倍数须为非负的有效数字”，位数超出时提示“领取后流水倍数最多 20 位整数”或“领取后流水倍数最多 8 位小数” |
| **锁定完整天数** | 佣金产生后至少等待的整天数（R8） | 是 | 0 | 0 至 2147483647 的整数（含两端）；为空时提示“请输入锁定完整天数”，不符合时提示“锁定完整天数须为 0～2147483647 的整数” |
| **每日开放领取时间** | 每天开放领取的时刻（R8） | 是 | 03:00:00 | 时间选择器，精确到秒；清空后为 00:00:00 |

卡片底部说明为“锁定 1 天且 03:00 开放时，晚上 20:00 产生的佣金需要到隔日 03:00 才能领取。”，实际的计算方法见 R8。

**投注返佣阶梯** 卡片的说明为“按累计有效投注金额从上到下匹配返佣比例。”，阶梯的实际匹配方法见 R7。卡片规则如下：

- 每行一个阶梯，左侧显示“阶梯”和行号。默认一行，门槛和比例都为 0。
- 运营点击 **新增阶梯** 在末尾加一行，门槛和比例都为 0。只剩一行时 **删除** 不可点击。
- 保存时，阶梯按页面上从上到下的顺序编号。

每个阶梯的字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **累计有效投注门槛（USD）** | 下级累计有效投注达到此金额时适用本阶梯 | 是 | 0 | 不小于 0，最多 20 位整数、8 位小数，各阶梯的门槛不能相同；为空时提示“请输入累计有效投注门槛”，不是非负数字时提示“累计有效投注门槛须为非负的有效数字”，位数超出时提示“累计有效投注门槛最多 20 位整数”或“累计有效投注门槛最多 8 位小数” |
| **返佣比例（0～100%）** | 本阶梯的投注返佣比例 | 是 | 0 | 0 至 100（含两端），最多 4 位小数；为空时提示“请输入返佣比例”，不是非负数字时提示“返佣比例须为非负的有效数字”，超过 4 位小数时提示“返佣比例最多 4 位小数”，超出范围时提示“返佣比例须在 0～100 之间” |

**参与范围** 卡片的字段见 R4。

保存流程如下：

1. 运营点击 **保存并发布新版本**。还有字段提示时，页面不提交。
2. 提交期间按钮显示“保存中…”，不可点击。
3. 系统校验不通过时，页面提示系统返回的原因，当前版本不变。
4. 保存成功时提示“返佣配置已发布为新版本”，页面重新读取当前版本。

系统按以下顺序校验，遇到第一个不通过的条件即提示：

1. 配置名称为空：“配置名称不能为空”。
2. 充值返佣比例不在 0 至 100% 之间：“充值返佣比例必须在 0 到 1 之间”。
3. 领取后流水倍数小于 0：“流水倍数不能小于 0”。
4. 锁定完整天数不是非负整数：“锁定天数必须是非负整数”。
5. 每日开放领取时间不在一天之内：“每日开放时间必须在 00:00:00 到 23:59:59”。
6. 运营时区为空：“时区不能为空”；不是有效的时区名称：“时区须为有效的 IANA 时区，例如 America/New_York”。
7. 没有阶梯：“至少配置一个投注返佣阶梯”。
8. 关闭 **所有用户标签** 但没有选择标签：“请选择至少一个用户标签”。
9. 关闭 **所有渠道** 但没有选择渠道：“请选择至少一个渠道”。
10. 任一阶梯的门槛小于 0：“投注门槛不能小于 0”；比例不在 0 至 100% 之间：“阶梯返佣比例必须在 0 到 1 之间”；两个阶梯的门槛相同：“阶梯序号和投注门槛不能重复”。
11. 计入上限不是 1 至 2147483647 的整数：“{label}须为 1～2147483647 的整数，留空表示不限”，`{label}` 是字段名。

发布规则如下：

- 系统为每次保存创建一个新版本，版本号为上一个版本加 1。保存时没有修改任何字段，也创建新版本。
- 新版本保存后立即生效，之前的版本全部失效。新版本的 **启用返佣** 关闭时，系统不再产生佣金，推广页 **Rate & Rules** 显示“Commission is currently unavailable.”（R12）。
- 已产生的佣金保留产生时的返佣比例、领取后流水倍数和可领取时间，不随之后的版本变化。
- 保存时，系统按新的计入上限重新判断全部下级是否计入（R4）。
- 后台只显示当前版本，不显示历史版本和保存人。

### R4 参与范围和计入上限

运营按用户标签和推广渠道限定产生佣金的下级，并限制同一注册设备、同一注册 IP 计入的下级人数。

**参与范围** 卡片的说明为“关闭“所有”后，可以精确选择参与返佣的标签与渠道。保存后按下级第一次满足返佣条件的先后重新计算两项上限：超出的下级停止产生佣金，调高或清空后按先后恢复。”，字段如下：

| 字段 | 说明 | 必填 | 默认值 | 取值范围与校验 |
| --- | --- | --- | --- | --- |
| **所有用户标签** | 开关；打开时不按用户标签限制 | 否 | 打开 | 开或关 |
| **参与标签** | 关闭 **所有用户标签** 后显示；下级属于任意一个所选标签时才产生佣金 | 是 | 无 | 可搜索、多选，列出用户标签（包括已停用的），占位“选择标签”；没有选择时系统提示“请选择至少一个用户标签” |
| **所有渠道** | 开关；打开时不按推广渠道限制 | 否 | 打开 | 开或关 |
| **参与渠道** | 关闭 **所有渠道** 后显示；下级的推广渠道在所选渠道中时才产生佣金 | 是 | 无 | 可搜索、多选，占位“选择渠道”；没有选择时系统提示“请选择至少一个渠道” |
| **同一注册设备计数上限** | 字段下方说明“同一注册设备最多计入的人数，跨全部邀请人累计。留空表示不限；设置后，没有注册设备的不计入。” | 否 | 空 | 占位“不限”；1 至 2147483647 的整数，留空表示不限；只接受数字，全角数字自动转为半角，空格和逗号忽略；不符合时提示“同一注册设备计数上限须为 1～2147483647 的整数” |
| **同注册 IP 邀请人数上限** | 字段下方说明“同一邀请人名下，同一注册 IP 最多计入的人数。留空表示不限；设置后，没有注册 IP 的不计入。” | 否 | 空 | 规则同上；不符合时提示“同注册 IP 邀请人数上限须为 1～2147483647 的整数” |

范围规则如下：

- 系统计算每笔佣金时，按下级当时的推广渠道和用户标签判断：
  - 关闭 **所有渠道** 时，下级的推广渠道须在 **参与渠道** 中。
  - 关闭 **所有用户标签** 时，下级须属于任意一个所选标签，且这个标签没有停用。
- 不满足时，这笔充值或投注不产生佣金；之后满足时，新的充值和投注照常产生佣金。

计入上限规则如下：

- 下级第一次满足产生佣金的其他条件（R5）时，系统判断它是否计入：
  - **同一注册设备计数上限** 按下级的注册设备统计，跨全部代理累计。同一注册设备上已计入的下级达到上限时，新的下级不计入。
  - **同注册 IP 邀请人数上限** 按同一代理名下下级的注册 IP 统计。同一代理、同一注册 IP 已计入的下级达到上限时，新的下级不计入。
  - 设置了上限、但下级没有注册设备记录（或注册 IP 记录）时，该下级不计入。
- 计入的下级之后一直计入；不计入的下级不产生佣金，直到运营下次保存配置。
- 运营每次保存配置时，系统按新的上限重新判断全部下级：按下级第一次满足返佣条件的先后计入，超出上限的下级停止产生佣金；上限调高或清空后，之前超出的下级按先后恢复。
- 两项上限都为空时不限制。

### R5 佣金产生条件

下级的每笔充值和有效投注，满足下列全部条件时为其代理产生一笔佣金；不满足时不产生，之后修改配置也不补发。

系统按以下顺序判断：

1. 同一笔充值或投注已产生过佣金时，不再产生。
2. 下级有邀请关系，且不是测试账号。
3. 系统取生效时间不晚于产生时间（R6、R7）、没有失效且 **启用返佣** 打开的最新配置版本；没有时不产生。
4. 下级满足参与范围（R4）。
5. 系统确定返佣比例：充值佣金用 **充值返佣比例**，投注佣金用下级所在阶梯的比例（R7）；投注佣金没有适用的阶梯时不产生。
6. 佣金金额 = 计算基数（USD）× 返佣比例；金额不大于 0 时不产生。
7. 下级在计入上限内（R4）。
8. 系统生成佣金：受益人为下级的代理，币种为 USD，状态为待领取，并记下这时的返佣比例、领取后流水倍数和可领取时间（R8）。

补充规则如下：

- 运营每次保存配置都会让之前的版本失效。产生时间早于保存、但在保存之后才计算的佣金（例如投注结算后由系统计算的投注佣金、等待折合 USD 的充值）找不到可用的版本，不再产生（见[问题与结论](#问题与结论)）。
- 佣金只产生在直属代理名下，不向更上一级产生。
- 产生佣金不改变下级的余额。

### R6 充值佣金

下级每笔计入的充值折合 USD 后，系统按 **充值返佣比例** 为代理产生一笔充值佣金。

规则如下：

- 计入的充值包括链上充值、法币充值，以及运营在会员详情 **修改余额** 中打开 **是否计入充值** 的人工加款。充值规则见[充值](../../资金/充值/README.md)。
- 计算基数是充值净额折合的 USD：净额 = 到账本金 − 已成功冲正的金额，按这笔充值自己的折算汇率换算。
- 充值还没有折合 USD 时，系统先不计算，折算完成后再计算。净额不大于 0 时不产生。
- 佣金金额 = 计算基数 × 充值返佣比例。
- 产生时间是充值的业务发生时间：链上充值取入账时间，法币充值取支付时间，人工加款取入账时间。
- 每笔充值最多产生一笔充值佣金。
- 例如充值返佣比例为 2%，下级充值 100 USD，代理得到 2 USD 充值佣金。

### R7 投注佣金

下级每笔有效投注结算后，系统按下级累计有效投注所在的阶梯，为代理产生一笔投注佣金。

规则如下：

- 只计有效投注，即下级首次充值后下的投注，口径见[打码](../../资金/打码/README.md)。系统在投注最终结算后计算，未结算和已取消的投注不计。
- 每笔投注产生一笔佣金，计算基数是投注金额折合的 USD，不论输赢。投注没有 USD 折算金额时不产生。
- 阶梯按下级到计算时为止的累计有效投注金额（USD，含本笔）确定，这个金额与后台 **邀请用户** 列表的 **有效投注** 相同。系统在阶梯列表中从下往上找，取第一个门槛不大于累计金额的阶梯，即列表中最后一个达到门槛的阶梯；没有达到任何门槛时不产生。
- 佣金金额 = 投注金额（USD）× 阶梯的返佣比例。
- 产生时间是投注的结算时间。
- 例如阶梯 1 门槛为 0、比例为 0.5%，阶梯 2 门槛为 10000、比例为 1%：下级累计有效投注 9900 USD 时再投注 200 USD，累计达到 10100 USD，这笔投注按 1% 产生 2 USD 投注佣金。

### R8 可领取时间

每笔佣金在产生时确定可领取时间：从产生时间起等满锁定完整天数，再到下一个每日开放领取时间。

系统按以下步骤计算：

1. 产生时间加上 **锁定完整天数** × 24 小时。
2. 取这个时刻在 **运营时区** 中的日期，以这一天的 **每日开放领取时间** 作为可领取时间。
3. 这一天的开放时间早于第 1 步的时刻时，改用下一天的开放时间。

规则如下：

- 例如锁定 1 天、每日开放领取时间为 03:00:00：第 1 天 20:00 产生的佣金在第 2 天 20:00 满 1 天，这时第 2 天的 03:00:00 已过，可领取时间为第 3 天 03:00:00。
- 锁定 0 天时，产生时间不晚于当天 03:00:00 的佣金当天 03:00:00 可领取，晚于的次日 03:00:00 可领取。
- 可领取时间在佣金产生时确定，之后修改配置不影响。
- 到可领取时间前，佣金计入待解锁金额（邀请页“Unsettled”、推广页“Locked Commission”）；到达后计入可领取金额（邀请页“Claimable commission”、推广页“Available Commission”）。
- 到达可领取时间后，玩家须手动领取（R10）。佣金没有过期时间。

### R9 来源撤销

佣金的来源投注被取消或来源充值被冲正时，系统作废还没领取的佣金。

规则如下：

- 第三方游戏厂家取消已结算的投注时，这笔投注还没计算的佣金不再产生；已产生、还没领取的佣金变为已作废。
- 链上充值因区块回滚被冲正时（见[充值](../../资金/充值/README.md)），这笔充值还没领取的充值佣金变为已作废。
- 已作废的佣金不计入可领取金额和待解锁金额，不能领取。
- 已领取的佣金状态不变。

### R10 领取佣金

玩家一次领取全部已到可领取时间的佣金；系统把合计金额计入玩家 USD 钱包的彩金，并按每笔佣金的领取后流水倍数生成打码要求。

规则如下：

- 玩家在邀请页的 **History** 弹窗（R11）或推广页的 **My Rewards**（R12）点击 **Claim available commission** 领取。可领取金额为 0 时按钮不可点击。
- 每次领取全部已到可领取时间、还没领取的佣金，玩家不能只领其中几笔。
- 关闭 **启用返佣** 后，已产生的佣金到可领取时间后仍可领取。

系统按以下顺序处理：

1. 同一领取请求已处理过时，返回首次的领取结果，不重复入账；请求标识已被其他玩家使用时，拒绝本次领取。
2. 没有可领取的佣金，或可领取的合计不大于 0 时，拒绝本次领取。
3. 玩家没有 USD 钱包时，系统自动创建；USD 钱包已关闭时，拒绝本次领取。
4. 系统把合计金额计入 USD 钱包的彩金，记一笔账变。账变类型在后台为“佣金入账”，在玩家端为“Commission”，见[交易与投注记录](../../资金/交易与投注记录/README.md)。
5. 系统计算打码要求：每笔佣金金额 × 这笔佣金产生时的领取后流水倍数，逐笔相加。合计大于 0 时生成一条来源为“代理佣金领取”的打码要求，合计为 0 时不生成。打码要求的完成规则见[打码](../../资金/打码/README.md)。
6. 这些佣金变为已领取，代理的 **累计已领取佣金**（R14）增加合计金额。
7. 处理期间有佣金的状态发生变化（例如同时提交了另一次领取）时，拒绝本次领取，入账和打码要求都不生效。

玩家端表现如下：

- 邀请页：领取成功时提示“Claimed {amount} to your USD wallet”，`{amount}` 按 USD 格式显示，并刷新页面数据。被拒绝或出错时提示“Unable to claim commission. Please try again.”。没有得到成功结果时，玩家再次点击沿用同一请求，领取成功后才换新请求。
- 推广页：领取期间按钮显示“Claiming…”。领取成功时提示“Claimed {amount} USD bonus”，`{amount}` 保留 4 位小数，并刷新数据。被拒绝或出错时提示“Commission could not be claimed. Please try again.”。每次点击都是新的请求。
- 两个页面都不显示被拒绝的具体原因。

### R11 邀请页

邀请页 `/account/invite` 显示玩家的邀请链接、下级人数和佣金，玩家在这里复制链接和领取佣金。

页面规则如下：

- 玩家从账户页 `/account` 的 **Invite** 进入。页头有返回按钮和标题“Invite & commission”，页面不显示底部导航栏。返回按钮从其他页面进入时返回上一页，直接打开时返回账户页。
- 页面顶部的导航有两项：“Rewards”打开 Promotions 页 `/promotions`（见[活动中心](../../首页与内容/活动中心/README.md)），“Invite & commission”是当前页。
- 账号还在确定时（例如正在恢复会话或创建游客账号），链接、人数和金额显示骨架屏，**Copy**、**Direct invites** 和 **History** 不可点击。
- 游客账号创建失败、没有玩家账号时，页面顶部显示按钮“Log in to view your invitations and commission”，点击打开登录注册弹窗。点击 **Copy**、**Direct invites** 或 **History** 也打开登录注册弹窗。
- 数据读取失败时，页面顶部显示“Unable to load your commission data”和 **Retry**。玩家点击 **Retry** 重新读取，仍失败时提示“Unable to load your commission data”。读不到的链接、人数和金额显示“—”。

邀请卡片规则如下：

- 标题为“Invite a friend”，下方显示邀请链接（R1），过长时截断。
- 玩家点击 **Copy** 复制邀请链接，成功时提示“Invite link copied”，失败时提示“Unable to copy the invite link”。页面数据读取中，或推广信息没有读到时，**Copy** 不可点击。
- **Direct invites** 一行显示下级人数。玩家点击后打开下级列表弹窗：
  - 弹窗标题为“Direct invites”。
  - 每行显示下级的昵称（没有昵称时显示“—”）和邀请日期，日期按业务日显示，例如 4 Nov 2026。
  - 没有下级时显示“No direct invites yet”；读取中显示“Loading…”；读取失败时显示“Load failed”“Unable to load your commission data”和 **Retry**。

佣金区规则如下：

- 标题为“Claimable commission”，右侧是 **History**。
- 标题下方的大号金额是可领取金额：已到可领取时间、还没领取的佣金合计。
- “Unsettled”后显示待解锁金额：还没到可领取时间的佣金合计。
- 下方三行明细：
  - “Deposit commission”：可领取的充值佣金合计。
  - “Betting commission”：可领取的投注佣金合计。
  - “Today’s commission”：产生时间在当前业务日（美东时间 0 点至次日 0 点）的佣金合计，包括还没领取和已领取的；当天有计算中的佣金时显示“Pending”。
- 佣金区底部说明“Claim each settlement to your USD wallet.”。
- 金额按 USD 格式显示，例如 $12.34。

佣金记录弹窗规则如下：

- 玩家点击 **History** 打开弹窗，标题为“History”。
- 弹窗列出全部佣金，最新的在前。每条显示类型（“Deposit commission”或“Betting commission”）、金额、产生时间和状态；产生时间按美东时间显示日期和时分。状态的文案见 R16 的状态对照表。
- 没有佣金时显示“No commission records yet”；读取中和读取失败的表现与下级列表弹窗相同。
- 底部是 **Claim available commission**（R10），下方说明“Commission settles in USD. Your selected wallet is {currency}.”，`{currency}` 是玩家当前选择的钱包币种。

### R12 推广页

推广页 `/affiliate` 有三个页签：**Dashboard**（默认）、**My Rewards** 和 **Rate & Rules**，展示推广信息、佣金明细和当前返佣规则。

玩家从侧边栏菜单 **Affiliate** 进入。推广信息读取失败时，推广页提示“Referral details could not be loaded. Please try again.”。

**Dashboard** 规则如下：

- 标题区显示“Invite a friend to get”，后面是固定内容“xxx USD”“Referral Rewards”“25%”“Referral Rewards”，不随配置变化。
- **Referral Link** 只读显示邀请链接（R1），**Referral Code** 只读显示推广码；没有读到推广信息时都显示“-”。两者右侧各有 **Copy**：复制成功时提示“Copy success”，失败时提示“Could not copy. Please try again.”。
- “Share to”后显示 7 个社交平台图标（X、Facebook、Instagram、Reddit、Telegram、LinkedIn、Discord），点击没有反应。
- 玩家点击 **Referral Terms & Conditions** 打开推广条款弹窗（R13）。
- 统计卡片：“Total Rewards”“Referral Rewards”“Commission Rewards”都显示代理的累计已领取佣金加“ USD”，数字不做格式化；“Total Friends”显示下级人数。
- “Rewards Activities”表格每行是一个下级：“Username”是下级昵称，“Activity”固定为“Register”，“Reward”固定为“0 USD”，“Date”是邀请时间，按浏览器所在时区显示，格式为 YYYY-MM-DD HH:mm:ss。没有下级时表格只有表头。
- 页面下方显示 VIP 俱乐部页的“Live Rewards”和常见问题区块，内容见[文案](#文案)，与[VIP 俱乐部](../../活动/VIP%20俱乐部/README.md)相同。

**My Rewards** 规则如下：

- 三张卡片的金额都保留 4 位小数，后接“ USD”：
  - “Available Commission”：可领取金额，下方说明“Ready to claim now”。
  - “Locked Commission”：待解锁金额。下方显示“Next unlock {time}”，`{time}` 是最早一笔待解锁佣金的可领取时间；没有待解锁佣金时显示“No locked commission waiting for a scheduled unlock”。
  - “Total Claimed”：已领取的佣金合计，下方显示“{count} pending records”，`{count}` 是还没领取的佣金笔数（包括还没到可领取时间的），1 笔时为单数“pending record”。
- 玩家点击 “Available Commission” 或 “Locked Commission” 旁的信息图标，弹窗显示说明：“Commission whose configured unlock time has arrived.”或“Commission still waiting for its full lock days and the next daily opening time.”。
- **Claim available commission** 见 R10。
- 表格列出全部佣金，最新的在前，列为“Username”（下级昵称）、“Source”（“Deposit”或“Valid wager”）、“Commission”（4 位小数加 USD）、“Rate”（返佣比例，4 位小数加 %，没有时显示“-”）、“Available at”（可领取时间）、“Status”和“Created at”（产生记录的时间）。时间按浏览器所在时区显示，格式为 YYYY-MM-DD HH:mm:ss。状态的文案见 R16 的状态对照表，无法识别的状态显示“Unknown status”。
- 数据读取失败时提示“Rewards could not be loaded. Please try again.”。没有玩家账号时不读取数据，三张卡片都显示 0.0000 USD。

**Rate & Rules** 显示当前生效的配置版本：

- 读取中显示“Loading commission rules…”。读取失败时显示“Commission rules could not be loaded.”和 **Try again**，点击后重新读取。没有生效的配置（没有保存过，或当前版本关闭了 **启用返佣**）时显示“Commission is currently unavailable.”。
- “Commission Reward Rate”区块显示三项：“Deposit Commission”为充值返佣比例（4 位小数加 %）；“Full Lock Period”为锁定完整天数（“{count} days”，1 天时为单数“day”）；“Daily Claim Opening”为每日开放领取时间，只显示时和分，不显示时区。区块下方说明“Each commission keeps the rate and unlock schedule that applied when it was created. Reaching the unlock time makes it available; you still need to claim it manually.”。
- “Wager Commission Tiers”区块说明“The referred friend’s lifetime valid wager determines the rate applied to each new valid wager.”，表格列为“Tier”（“Tier {position}”）、“Lifetime Valid Wager”（门槛，4 位小数加 USD）和“Commission Rate”（4 位小数加 %）。
- “Commission Calculator”区块：
  - “Commission Type”可选“Deposit Commission”（默认）或“Valid wager commission”。
  - 选择“Valid wager commission”时显示“Wager Tier”，选项为“Tier {position} · {rate}%”，默认第一个阶梯；没有阶梯时显示“No tier available”，不可选择。
  - 金额输入框的标签为“Deposit Amount (USD)”或“Valid Wager Amount (USD)”，默认 1000，不小于 0。
  - 结果显示“Current configured rate”（所选类型或阶梯的比例）和“Estimated commission”（金额 × 比例，4 位小数加 USD）。
- “How Commission Works”区块依次显示四步：“Share”“Friend plays”“Wait for unlock”“Claim manually”，每步的说明见[文案](#文案)。

### R13 推广条款

玩家在推广页点击 **Referral Terms & Conditions** 打开推广条款弹窗，弹窗标题为“Referral Terms & Conditions”，内容是固定的英文推广协议。

规则如下：

- 协议中的站点名称按当前站点显示，站点网址显示为当前站点的主域名链接。
- 协议开头是一段充值奖励介绍和协议的接受条款，正文共 19 节，依次为：目的（Purpose）、接受推广合作方、资格条件、公司的责任、推广合作方的责任、付款（Payment）、终止、保证、赔偿、公司权利、佣金结构（Commission structure）、转让、不弃权、不可抗力、双方关系、可分割性与弃权、保密、协议变更、商标（Trademarks）。第 19 节之后是一段充值奖励介绍。
- 协议内容不随返佣配置变化。协议与系统实际规则不一致的地方见[问题与结论](#问题与结论)。

### R14 代理列表

运营在 **代理管理 > 代理列表** 查询代理，每行是一个代理。

列表规则如下：

- 列表包含所有有推广码的账号（R1），按成为代理的时间从新到旧排列。
- 运营修改筛选条件后点击 **查询** 才按新条件查询，点击 **清空筛选** 清除全部条件并重新查询。筛选条件不记录在页面地址中，刷新页面后清空。
- 每页默认 20 条，可选 20、50、100 条。列表、筛选、分页和复制的通用行为见[通用规则](../../通用规则/README.md)。

筛选条件如下：

| 筛选条件 | 类型 | 规则 |
| --- | --- | --- |
| **用户名称** | 文本 | 占位“搜索用户名称”；包含输入内容即匹配，不区分大小写，首尾空格不计 |
| **用户账号** | 文本 | 占位“搜索用户账号”；包含输入内容即匹配，不区分大小写 |
| **用户 ID** | 文本 | 占位“搜索用户 ID”；完全一致才匹配 |
| **推广码** | 文本 | 占位“搜索推广码”；包含输入内容即匹配，区分大小写 |

列表字段如下：

| 列表字段 | 内容 |
| --- | --- |
| **会员** | 会员账号，点击打开[会员详情](../../会员运营/会员详情/README.md)；下方是缩略显示的玩家 ID 和复制按钮 |
| **用户名称** | 会员昵称，没有时显示“-” |
| **推广码** | 推广码和复制按钮，复制成功时提示“推广码已复制” |
| **等级** | 代理等级，始终为 1 |
| **邀请人数** | 下级人数 |
| **累计已领取佣金** | 已领取的佣金合计，保留 8 位小数，带千分位，后接 USD |
| **待领取佣金** | 还没领取的佣金合计，包括还没到可领取时间的，格式同上 |
| **操作** | **详情**：打开会员详情弹窗的 **代理详情** 页签（R15） |

### R15 代理详情和邀请用户

运营在会员详情的 **代理详情** 页签查看一个代理的推广码、下级和佣金。

页签规则如下：

- 会员是代理时，会员详情弹窗显示 **代理详情** 页签；运营在代理列表点击 **详情** 时，弹窗直接打开这个页签。
- **代理信息** 卡片显示 **推广码** 和 **邀请人数**（“{n} 人”）。运营点击推广码时复制推广码，不显示提示。
- 卡片下方有两个子页签：**邀请用户** 和 **佣金记录**。
- **佣金记录** 子页签只列出这个代理的佣金，没有 **佣金受益人** 列和筛选，其余与 R16 相同。

**邀请用户** 列表每行是这个代理的一个下级，按邀请时间从新到旧排列，每页默认 20 条。筛选条件如下：

| 筛选条件 | 类型 | 规则 |
| --- | --- | --- |
| **用户 ID** | 文本 | 占位“搜索用户 ID”；完全一致才匹配；运营停止输入后自动查询 |

列表字段如下：

| 列表字段 | 内容 |
| --- | --- |
| **会员** | 下级的会员账号，点击打开会员详情；下方是缩略显示的玩家 ID 和复制按钮 |
| **邮箱** | 下级的邮箱 |
| **注册 IP** | 下级注册时的 IP，没有时显示“-” |
| **设备码** | 下级注册时的设备码，没有时显示“-” |
| **充值次数** | 下级的充值次数，没有时显示“-” |
| **充值金额**、**提现金额** | 折合 USD，保留 2 位小数，后接 USD；没有时显示“-” |
| **投注次数** | 下级的投注次数 |
| **投注金额** | 下级的累计投注金额，折合 USD，保留 2 位小数 |
| **有效投注** | 下级的累计有效投注金额，格式同上；表头的说明为“首充前的投注不计，代理返佣按它定档。” |
| **佣金金额** | 保留 8 位小数，后接 USD；新的下级始终为 0 |
| **邀请时间** | 建立邀请关系的时间，格式为 YYYY-MM-DD HH:mm:ss，按业务时区显示 |
| **注册时间** | 下级账号的创建时间，格式同上 |

**投注次数**、**投注金额** 和 **有效投注** 是下级全部时间的统计，不含已退款的投注。

后台另有一个独立的代理详情页 `/admin/agent/list/{id}`，没有界面入口，只能直接打开地址。页面标题为“代理详情”，带返回按钮；**基本信息** 卡片显示 **用户名称**、**推广码**（点击复制，不显示提示）、**邀请人数**（“{n} 人”）和 **备注**（为空时显示“-”），下方是同样的 **邀请用户** 和 **佣金记录** 子页签。读取中显示“加载中…”，读取失败时显示“加载失败”。

### R16 佣金记录

运营在 **代理管理 > 佣金记录** 查询每笔佣金，每行是一笔佣金。

列表规则如下：

- 列表包含所有代理的佣金，按产生记录的时间从新到旧排列，每页默认 20 条，可选 20、50、100 条。
- 运营有“查看会员列表”权限时，工具栏显示两个筛选条件和 **查询**、**清空筛选**；没有时只显示 **刷新**。
- 列表、筛选和分页的通用行为见[通用规则](../../通用规则/README.md)。

筛选条件如下：

| 筛选条件 | 类型 | 规则 |
| --- | --- | --- |
| **佣金受益人** | 会员选择 | 输入至少 3 个字符后按会员账号、用户名或玩家 ID 搜索，占位“搜索会员账号、用户名或会员 ID”；选中后只看这个代理的佣金 |
| **来源会员（下级）** | 会员选择 | 搜索方式同上；选中后只看这个下级产生的佣金 |

列表字段如下：

| 列表字段 | 内容 |
| --- | --- |
| **佣金受益人** | 得到佣金的代理，显示会员账号，没有账号时显示昵称，都没有时显示“-”，点击打开会员详情；下方是缩略显示的玩家 ID 和复制按钮 |
| **来源会员（下级）** | 产生佣金的下级，显示方式同上 |
| **类型** | “充值”或“下注” |
| **佣金金额** | 保留 8 位小数，带千分位，后接币种 USD |
| **返佣比例** | 佣金产生时的返佣比例，换算为百分数后保留 4 位小数，例如 0.5000%；没有时显示“-” |
| **产生时间** | 充值的业务发生时间或投注的结算时间（R6、R7） |
| **可领取时间** | R8 计算的可领取时间 |
| **状态** | 见下方状态对照表 |
| **创建时间** | 系统生成佣金记录的时间 |

时间格式均为 YYYY-MM-DD HH:mm:ss，按业务时区显示。**可领取时间** 按 **运营时区** 计算（R8）；运营时区与业务时区的 UTC 偏移不同时，按业务时区显示的时刻与 **每日开放领取时间** 的设置值不同。

状态对照表如下：

| 后台状态 | 邀请页 | 推广页 | 含义 |
| --- | --- | --- | --- |
| “待解锁/待领取” | “Pending” | “Pending” | 已产生、还没领取，不区分是否到了可领取时间 |
| “已领取” | “Claimed” | “Claimed” | 玩家已领取（R10） |
| “已作废” | “Voided” | “Voided” | 来源被撤销（R9） |
| “计算挂起” | “Calculating” | “Calculating” | 系统目前不产生这个状态 |
| “已冲正” | “Reversed” | “Reversed” | 系统目前不产生这个状态 |
| “旧版已结算” | “Settled” | “Settled (legacy)” | 旧版返佣留下的记录 |
| “旧版已取消” | “Cancelled” | “Cancelled (legacy)” | 旧版返佣留下的记录 |

## 交互与界面

### 页面与入口

| 页面或弹窗 | 入口 | 内容 |
| --- | --- | --- |
| 邀请页 `/account/invite` | 账户页 `/account` 的 **Invite**；也可以直接打开链接 | 邀请链接、下级人数、佣金汇总（R11） |
| 下级列表弹窗 | 邀请页的 **Direct invites** | 下级昵称和邀请日期（R11） |
| 佣金记录弹窗 | 邀请页的 **History** | 全部佣金和 **Claim available commission**（R10、R11） |
| 推广页 `/affiliate` | 侧边栏菜单 **Affiliate** | **Dashboard**、**My Rewards**、**Rate & Rules** 三个页签（R12） |
| 推广条款弹窗 | 推广页的 **Referral Terms & Conditions** | 推广协议（R13） |
| 佣金说明弹窗 | **My Rewards** 中 “Available Commission”“Locked Commission” 旁的信息图标 | 金额的含义（R12） |
| 侧边栏推广卡片 | 侧边栏打开且有玩家账号时显示在侧边栏顶部 | **Copy Link**（R1） |
| 登录注册弹窗 | 没有玩家账号时，邀请页的登录按钮、**Copy**、**Direct invites** 或 **History** | 登录或注册，见[注册与登录](../../账号/注册与登录/README.md) |
| Promotions 页 `/promotions` | 邀请页顶部的 **Rewards** 页签 | 见[活动中心](../../首页与内容/活动中心/README.md) |
| 代理列表 | **代理管理 > 代理列表** | 查询代理（R14） |
| 会员详情弹窗的 **代理详情** 页签 | 代理列表的 **详情** | 推广码、邀请用户和佣金记录（R15） |
| 会员详情弹窗 | 列表中点击会员账号 | 见[会员详情](../../会员运营/会员详情/README.md) |
| 代理详情页 `/admin/agent/list/{id}` | 没有界面入口，只能直接打开地址 | 与 **代理详情** 页签相同的内容（R15） |
| 佣金记录 | **代理管理 > 佣金记录** | 查询每笔佣金（R16） |
| 代理配置 | **代理管理 > 代理配置** | 返佣配置（R3、R4） |

### 状态

| 状态 | 出现条件 | 界面表现 |
| --- | --- | --- |
| 账号确定中 | 玩家端正在恢复会话或创建游客账号 | 邀请页的链接、人数和金额显示骨架屏，**Copy**、**Direct invites**、**History** 不可点击 |
| 没有玩家账号 | 游客账号创建失败 | 邀请页顶部显示“Log in to view your invitations and commission”，点击它或 **Copy**、**Direct invites**、**History** 打开登录注册弹窗；推广页的 **Referral Link** 和 **Referral Code** 显示“-”，**My Rewards** 的金额显示 0.0000 USD；侧边栏不显示推广卡片 |
| 读取中 | 邀请页读取推广信息和佣金数据 | 对应位置显示骨架屏；弹窗中显示“Loading…” |
| 邀请页读取失败 | 推广信息、佣金汇总或佣金记录读取失败 | 页面顶部显示“Unable to load your commission data”和 **Retry**，读不到的数字显示“—”；弹窗中显示“Load failed”“Unable to load your commission data”和 **Retry** |
| 推广页读取失败 | 推广信息或佣金数据读取失败 | 提示“Referral details could not be loaded. Please try again.”或“Rewards could not be loaded. Please try again.” |
| 没有下级 | 代理还没有下级 | 邀请页下级人数为 0，下级列表弹窗显示“No direct invites yet”；推广页“Total Friends”为 0，“Rewards Activities”只有表头 |
| 没有佣金 | 代理还没有佣金 | 邀请页金额为 0，佣金记录弹窗显示“No commission records yet”；**My Rewards** 表格只有表头 |
| 没有可领取的佣金 | 可领取金额为 0 | **Claim available commission** 不可点击 |
| 领取中 | 玩家点击 **Claim available commission** 后等待结果 | 邀请页按钮显示加载状态；推广页按钮显示“Claiming…”，不可点击 |
| 返佣未开放 | 没有保存过配置，或当前版本关闭了 **启用返佣** | **Rate & Rules** 显示“Commission is currently unavailable.”；邀请页和 **My Rewards** 照常显示已有的佣金，已产生的佣金照常领取 |
| 规则读取中 | 推广页读取当前配置 | **Rate & Rules** 显示“Loading commission rules…” |
| 规则读取失败 | 当前配置读取失败 | **Rate & Rules** 显示“Commission rules could not be loaded.”和 **Try again** |
| 后台列表加载中、为空或出错 | 打开页面、查询或翻页 | 加载中显示骨架屏；为空时显示“暂无数据”和“调整筛选条件后再试。”；出错时显示错误信息和 **重试**，见[通用规则](../../通用规则/README.md) |
| 代理配置读取失败 | 打开代理配置页时读取失败 | 表单显示默认值，版本号位置显示“尚未创建”（见[问题与结论](#问题与结论)） |
| 代理配置只读 | 运营没有“编辑代理配置”权限 | 所有字段不可修改，不显示 **保存并发布新版本** |

### 文案

| 位置 | 文案 | 出现条件 |
| --- | --- | --- |
| 侧边栏菜单 | “Affiliate” | 始终 |
| 侧边栏推广卡片 | “Refer Friends and Earn Commissions” | 侧边栏打开且有玩家账号 |
| 侧边栏推广卡片按钮 | “Copy Link” | 同上 |
| 复制提示 | “Copy success” | 点击 **Copy Link** 后，或推广页 **Copy** 复制成功 |
| 账户页快捷入口 | “Invite” | 始终 |
| 邀请页页头标题 | “Invite & commission” | 始终 |
| 邀请页顶部页签 | “Rewards”“Invite & commission” | 始终 |
| 邀请页登录按钮 | “Log in to view your invitations and commission” | 没有玩家账号 |
| 邀请页错误提示 | “Unable to load your commission data” | 数据读取失败；点击 **Retry** 后仍失败时也以提示框显示 |
| 邀请页重试按钮 | “Retry” | 数据读取失败 |
| 邀请卡片标题 | “Invite a friend” | 始终 |
| 邀请卡片按钮 | “Copy” | 始终 |
| 复制提示 | “Invite link copied” | 邀请页复制成功 |
| 复制提示 | “Unable to copy the invite link” | 邀请页复制失败 |
| 下级入口、下级列表弹窗标题 | “Direct invites” | 始终 |
| 佣金区标题 | “Claimable commission” | 始终 |
| 佣金记录入口、佣金记录弹窗标题 | “History” | 始终 |
| 待解锁金额标签 | “Unsettled” | 始终 |
| 佣金明细 | “Deposit commission”“Betting commission”“Today’s commission” | 始终 |
| 今日佣金 | “Pending” | 当天有计算中的佣金 |
| 佣金区说明 | “Claim each settlement to your USD wallet.” | 始终 |
| 弹窗关闭按钮的说明文字 | “Close” | 弹窗打开时 |
| 下级列表空状态 | “No direct invites yet” | 没有下级 |
| 佣金记录空状态 | “No commission records yet” | 没有佣金 |
| 弹窗读取中 | “Loading…” | 弹窗数据读取中 |
| 弹窗读取失败 | “Load failed” | 弹窗数据读取失败，同时显示“Unable to load your commission data”和 **Retry** |
| 佣金记录状态 | “Pending”“Claimed”“Voided”“Calculating”“Reversed”“Settled”“Cancelled” | 按佣金状态（R16） |
| 领取按钮 | “Claim available commission” | 佣金记录弹窗、**My Rewards** |
| 佣金记录弹窗说明 | “Commission settles in USD. Your selected wallet is {currency}.” | 佣金记录弹窗 |
| 领取成功提示 | “Claimed {amount} to your USD wallet” | 邀请页领取成功 |
| 领取失败提示 | “Unable to claim commission. Please try again.” | 邀请页领取被拒绝或出错 |
| 推广页页签 | “Dashboard”“My Rewards”“Rate & Rules” | 始终 |
| Dashboard 标题区 | “Invite a friend to get”“xxx USD”“Referral Rewards”“25%”“Referral Rewards” | 始终 |
| 推广链接和推广码 | “Referral Link”“Referral Code” | 始终 |
| 复制按钮 | “Copy” | 始终 |
| 复制失败提示 | “Could not copy. Please try again.” | 推广页复制失败 |
| 分享区 | “Share to” | 始终 |
| 条款入口、条款弹窗标题 | “Referral Terms & Conditions” | 始终 |
| 统计卡片 | “Total Rewards”“Total Friends”“Referral Rewards”“Commission Rewards” | 始终 |
| 下级表格标题 | “Rewards Activities” | 始终 |
| 下级表格列名 | “Username”“Activity”“Reward”“Date” | 始终 |
| 下级表格内容 | “Register”“0 USD” | 每行 |
| VIP 区块 | “Live Rewards”“Send Total Commission”“3,579,562.67 USDT” | 始终 |
| VIP 区块列表 | “Username1”至“Username8”，金额都为“1412.96 USDT” | 始终 |
| 常见问题标题 | “Frequently Asked Questions” | 始终 |
| 常见问题 1（默认展开） | “What is the {siteName} affiliate program?”；“{siteName} affiliates is a program where we offer you the opportunity to earn money every day, simply by giving us the chance to welcome more players.” | 始终，`{siteName}` 是站点名称 |
| 常见问题 2 | “How much does it cost to participate?”；“Absolutely nothing. It’s completely free.” | 始终 |
| 常见问题 3 | “How much do I earn?”；“As part of our affiliate network, you will be paid on a revenue share model. You earn more than 50% commission reward.”“Recommended > 100 people”“Commission: 5,000 USDT / Month”“1.Every time your recommended player places a bet, wins or loses, you will receive a different commission percentage.”“2.The system calculates commission every 3 minutes.” | 始终 |
| 常见问题 4 | “Can I get better benefits if I have more friends or followers?”；“Absolutely! If you have a significant social circle or a substantial online following, contact us for exclusive perks.” | 始终 |
| 推广信息读取失败 | “Referral details could not be loaded. Please try again.” | 推广信息读取失败 |
| My Rewards 卡片 | “Available Commission”“Ready to claim now” | 始终 |
| My Rewards 卡片 | “Locked Commission”“Next unlock {time}” | 有待解锁的佣金 |
| My Rewards 卡片 | “No locked commission waiting for a scheduled unlock” | 没有待解锁的佣金 |
| My Rewards 卡片 | “Total Claimed”“{count} pending records” | 始终；1 笔时为单数“pending record” |
| 可领取说明弹窗 | “Commission whose configured unlock time has arrived.” | 点击 “Available Commission” 旁的信息图标 |
| 待解锁说明弹窗 | “Commission still waiting for its full lock days and the next daily opening time.” | 点击 “Locked Commission” 旁的信息图标 |
| 领取中按钮 | “Claiming…” | 推广页领取中 |
| 领取成功提示 | “Claimed {amount} USD bonus” | 推广页领取成功 |
| 领取失败提示 | “Commission could not be claimed. Please try again.” | 推广页领取被拒绝或出错 |
| 佣金数据读取失败 | “Rewards could not be loaded. Please try again.” | **My Rewards** 数据读取失败 |
| 佣金表格列名 | “Username”“Source”“Commission”“Rate”“Available at”“Status”“Created at” | 始终 |
| 佣金来源 | “Deposit”“Valid wager” | 每行 |
| 佣金状态 | “Calculating”“Pending”“Claimed”“Voided”“Reversed”“Settled (legacy)”“Cancelled (legacy)”“Unknown status” | 按佣金状态（R16） |
| 规则读取中 | “Loading commission rules…” | 读取中 |
| 规则读取失败 | “Commission rules could not be loaded.”“Try again” | 读取失败 |
| 返佣未开放 | “Commission is currently unavailable.” | 没有生效的配置 |
| 返佣比例区块 | “Commission Reward Rate”“Deposit Commission”“Full Lock Period”“{count} days”“Daily Claim Opening” | 有生效的配置；锁定 1 天时为单数“day” |
| 返佣比例区块说明 | “Each commission keeps the rate and unlock schedule that applied when it was created. Reaching the unlock time makes it available; you still need to claim it manually.” | 有生效的配置 |
| 阶梯区块 | “Wager Commission Tiers”“The referred friend’s lifetime valid wager determines the rate applied to each new valid wager.” | 有生效的配置 |
| 阶梯表格 | “Tier”“Lifetime Valid Wager”“Commission Rate”“Tier {position}” | 有生效的配置 |
| 计算器 | “Commission Calculator”“Commission Type”“Deposit Commission”“Valid wager commission” | 有生效的配置 |
| 计算器 | “Wager Tier”“No tier available” | 选择“Valid wager commission”时；没有阶梯时显示后者 |
| 计算器 | “Deposit Amount (USD)”“Valid Wager Amount (USD)” | 按所选类型 |
| 计算器结果 | “Current configured rate”“Estimated commission” | 有生效的配置 |
| 步骤区块标题 | “How Commission Works” | 有生效的配置 |
| 第 1 步 | “Share”；“Share your referral link or code with a friend.” | 有生效的配置 |
| 第 2 步 | “Friend plays”；“Your friend deposits or places a valid wager.” | 有生效的配置 |
| 第 3 步 | “Wait for unlock”；“The commission waits {days}, then the next {time} opening.” | 有生效的配置；`{days}` 为天数加“full days”（1 天时为“full day”），`{time}` 为每日开放领取时间的时和分 |
| 第 4 步 | “Claim manually”；“Claim all available commission from My Rewards; USD is credited to your bonus balance.” | 有生效的配置 |

## 问题与结论

| 问题 | 结论 |
| --- | --- |
| 保存配置会让之前的版本全部失效。产生时间早于保存、但在保存后才计算的佣金（投注结算后由系统计算的投注佣金、等待折合 USD 的充值）找不到可用的版本，不再产生，与页面说明“历史佣金仍使用产生时的比例和解锁时间”不一致 | 未决定 |
| 代理配置读取失败时，页面显示默认值，版本号位置显示“尚未创建”；运营这时点击保存，会用默认值发布新版本 | 未决定 |
| 阶梯说明为“按累计有效投注金额从上到下匹配返佣比例。”，系统实际取列表中最后一个达到门槛的阶梯；后台不要求门槛从小到大排列，门槛乱序时下级可能适用较低的比例 | 未决定 |
| 后台说明“锁定 1 天且 03:00 开放时，晚上 20:00 产生的佣金需要到隔日 03:00 才能领取。”，按系统规则要到产生后第 3 天的 03:00（第 1 天 20:00 产生，第 3 天 03:00 可领取），“隔日”容易理解为第 2 天 | 未决定 |
| **参与标签** 列出已停用的标签；只选了已停用的标签时，所有下级都不产生佣金，页面没有提示 | 未决定 |
| 玩家端不显示领取后流水倍数，玩家领取前不知道佣金带打码要求；推广页的步骤说明只写“USD is credited to your bonus balance.” | 未决定 |
| 时间显示不一致：推广页“Daily Claim Opening”只显示时和分，不显示时区；推广页的“Available at”“Created at”“Next unlock {time}”和“Date”按浏览器所在时区显示，邀请页按美东时间显示 | 未决定 |
| 邀请页和推广页功能重叠，但表现不同：金额格式不同（邀请页按 USD 格式，推广页 4 位小数加 USD）；领取请求不同（邀请页没有成功前沿用同一请求，推广页每次点击都是新请求）；成功和失败提示的文案不同 | 未决定 |
| 推广页 **Dashboard** 有占位和固定内容：“xxx USD”“25%”；“Rewards Activities”的“Activity”固定为“Register”、“Reward”固定为“0 USD”；“Share to”的 7 个图标点击没有反应；“Total Rewards”“Referral Rewards”“Commission Rewards”显示同一个数，且没有按金额格式显示 | 未决定 |
| 推广页嵌入的 VIP 俱乐部区块是固定数据：“3,579,562.67 USDT”，以及 Username1 至 Username8 各“1412.96 USDT”。常见问题写“You earn more than 50% commission reward.”“Commission: 5,000 USDT / Month”“The system calculates commission every 3 minutes.”和“wins or loses”，与实际规则不符；本站佣金以 USD 计 | 未决定 |
| 条款开头介绍每月连续 4 次充值的奖励（“4 consecutive deposits every month”），称站点由预测平台支持、游戏包括 Crash 和 Classic Dice；第 19.1 节在“group of companies.ry deposit”处断开，接着是首充 180%（7 分钟内注册 300%）至第四次充值 360% 的奖励，并写“The deposit bonus you receive will be credited to Rakeback.”。本站没有这些充值奖励，也没有 Rakeback | 未决定 |
| 条款要求先申请并经审核（“An Agreement between the Company and the Affiliate comes into effect on the date the affiliate application is approved.”），并要求在注册表单勾选同意条款；实际每个账号自动获得推广码，没有申请、审核和同意条款的步骤 | 未决定 |
| 条款 1.3 写净游戏收入的定义见“Article 20”，协议只有 19 节，佣金也不按净游戏收入计算 | 未决定 |
| 条款第 6、11 节与系统规则不符：佣金只按投注金额（Game bet amount）计，新客户须“make bitcoin transfers”；“Users can withdraw commissions from the agent system at any time.”，佣金以数字货币提取到平台钱包，并在 Withdraw 页填写钱包地址。实际佣金分充值佣金和投注佣金，按 USD 计，到可领取时间后手动领取到 USD 钱包的彩金并带打码要求 | 未决定 |
| 条款 6.6 要求 7 天内“contact customer service through Telegram”提出异议，玩家端的客服入口是[在线客服](../../客服/在线客服/README.md)；6.7 的句子缺少主语（“May delay the Withdraw request through the agent for up to sixty (60) days”） | 未决定 |
| 玩家端读取推广信息时自动生成推广码，有玩家账号（包括游客账号）的访客打开任何使用主布局的页面（例如首页）就成为代理，**代理列表** 包含几乎全部账号 | 未决定 |
| **代理列表** 的 **等级** 始终为 1，系统没有设置或使用等级的规则 | 未决定 |
| **邀请用户** 的 **佣金金额** 系统不再更新，新的下级始终为 0 | 未决定 |
| 独立的代理详情页 `/admin/agent/list/{id}` 没有界面入口，内容与 **代理详情** 页签重复；页面中的 **备注** 没有设置入口 | 未决定 |
| **代理详情** 中点击推广码复制后没有提示，代理列表复制推广码时提示“推广码已复制” | 未决定 |
| 后台状态“计算挂起”和“已冲正”系统目前不会产生；“待解锁/待领取”把没到和已到可领取时间的佣金合成一种状态；佣金记录不提供按状态或类型筛选 | 未决定 |
| 后台 **待领取佣金** 包含还没到可领取时间的佣金，玩家端“Claimable commission”和“Available Commission”只含已到可领取时间的，两个说法含义不同 | 未决定 |
| 侧边栏的 **Copy Link** 在推广信息还没读到时复制空内容，推广页的 **Copy** 在没有推广码时复制“-”，都提示“Copy success” | 未决定 |
| 推广码和邀请链接的叫法不一致：后台叫推广码，推广页叫“Referral Code”和“Referral Link”，邀请页叫“Invite a friend”和 invite link（“Invite link copied”） | 未决定 |
| 系统保留了按推广商设置的旧版代理配置，后台没有入口，也不参与佣金计算 | 未决定 |

## 不做

- 只计直属一级，不为下级的下级产生佣金。
- 邀请关系建立后不能更换或解除，后台不提供修改邀请关系的操作。
- 玩家注册时不能手动填写推广码，推广码只能通过邀请链接带入。
- 玩家不能只领取部分佣金。
- 佣金只以 USD 计算和发放，不按玩家选择的钱包币种发放。
- 后台不提供手动发放、调整或作废佣金的操作，也不提供佣金导出。
- 后台不提供配置的历史版本查看和回滚。
- 玩家端不提供分享到社交平台的功能。
