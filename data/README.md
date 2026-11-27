# 数据说明

所有数据均为合成资料。每张表的首行为字段名。

金额和价格均为人民币十进制值，股数用整数。申报占款按未成交股数乘限价，加每股 0.10 元的最高费用。交易窗口按北京时间。撤改申请 legs 是委托累计成交与剩余合计的目标额度，原券商委托和替代委托属于同一笔组合，从 replace_ok 起使用回报中的新券商号。成交分配按各计划未用数量依 legs 顺序占用，费用按该笔成交各计划股数占比分摊到分，费用分差归成交中排在最后的计划。重复的来源身份必须内容相同，冲突记录需要业务人员确认。更正适用原成交所依据的委托和交易日授权，交收日字段可以随更正改变。未获券商确认的撤单不释放未成交额度，cancel_ok 只终止余量。可从 CSV 中导入新的时点记录，同一到达时间先处理更早的交易所或银行来源序号，跨来源同一时刻按券商、银行、台内请求排序。数据日期仅用于本地业务演练。

## mandates

- `plan` 计划
- `issuer` 共享上限主体
- `security` 证券标识
- `from_day` 首个交易日
- `through_day` 末个交易日
- `price_cap` 最高申报价
- `share_cap` 计划股数上限
- `fund` 资金账户

## windows

- `issuer` 上限主体
- `day` 交易日
- `start` 允许开始
- `end` 允许结束，不含端点
- `share_cap` 授权期内同一发行人累计共享股数上限

## cash_accounts

- `fund` 资金账户
- `type` loan 为专项贷款，own 为自有
- `issuer` 贷款用途对应的发行人，空表示自有
- `start` 可划款起日
- `end` 可划款末日
- `opening` 期初实际可用资金

## order_intent

- `id` 委托或撤改申请号
- `previous` 被撤改申请号
- `received_at` 交易台收到时间
- `security` 申报证券
- `limit` 委托限价
- `legs` 按分配优先排好的计划及股数，多个用竖线连接
- `kind` new、replace 或 cancel。cancel 的 previous 引用要撤的申请，限价和分配留空。

## broker_feed

- `seq` 同一交易台回报事实顺序
- `id` 回报身份
- `arrived` 可用时间
- `broker_order` 券商委托号
- `intent` 申请号，可空
- `kind` accept、replace_ok、cancel_ok、fill、bust 或 correct
- `prior` 被撤回或更正的成交回报号
- `quantity` 成交股数，更正为替代事实
- `price` 成交单价
- `fee` 成交费用
- `due` 交收日
- `batch` 券商交收批次

## bank_feed

- `bank_ref` 银行流水号
- `arrived` 可用时间
- `batch` 被清算批次
- `fund` 实际扣款账户
- `kind` submitted、debited 或 refunded
- `amount` 金额
- `payment_id` 同一划款请求标识
