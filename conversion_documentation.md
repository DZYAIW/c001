# ABAP Program ZSDR0047 到 SQL CTE 转换文档

## 概述

本文档描述了如何将ABAP程序ZSDR0047（出货明细查询报表）转换为使用通用表表达式（CTE）的完整SQL语句。转换遵循了ABAP程序的原始执行逻辑：`frm_get_data_copy` → `frm_get_data_modify_copy` → `i_data`。

## 转换策略

### 1. 预过滤表数据
按照用户要求，首先创建了所有表的预过滤CTE，使用`MANDT = '820'`来提高查询性能：

```sql
LIKP AS (
    SELECT *
    FROM SAPHANADB.LIKP
    WHERE MANDT = '820'
),
```

### 2. 核心数据提取
- **CORE_DELIVERY_DATA**: 对应ABAP中`frm_get_data_copy`的主要SELECT语句
- **DELIVERY_DATA_UNIQUE**: 实现ABAP中的去重逻辑（`SORT`和`DELETE ADJACENT DUPLICATES`）

### 3. 数据增强CTEs
根据`frm_get_data_modify_copy`中的业务逻辑，创建了多个专门的CTE：

- **EMPLOYEE_INFO**: 业务员信息查询
- **BILLING_INFO**: 发票信息
- **CUSTOMS_BILLING_INFO**: 报关发票信息
- **ORDER_ITEM_DETAILS**: 订单行项目详细信息（包括多角贸易）
- **ORDER_BUSINESS_DATA**: 订单业务数据
- **HIGH_TECH_INFO**: 高新技术代码信息
- **PRODUCT_HIERARCHY_INFO**: 产品层次结构信息
- **其他专门CTE**: 用于各种业务逻辑和数据增强

### 4. 最终结果集
**FINAL_RESULT**CTE合并所有数据并实现业务逻辑，产生与ABAP `i_data`内表等价的结果。

## 主要业务逻辑实现

### 1. 价格计算
```sql
-- 净价计算: netpr2 = netpr / kpein
CAST(COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1) AS DECIMAL(16,6)) as netpr2,

-- 净价值计算: netwr = (netpr / kpein) * lfimg
CAST((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg AS DECIMAL(15,2)) as netwr,

-- 税额计算: mwsbp = netwr * kbetr / 100
CAST(((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg) * COALESCE(tri.kbetr, 0) / 100 AS DECIMAL(13,2)) as mwsbp,

-- 含税金额计算: totalnetwr = netwr * (1 + kbetr/100)
CAST(((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg) * (1 + COALESCE(tri.kbetr, 0) / 100) AS DECIMAL(15,2)) as totalnetwr,
```

### 2. 多角贸易处理
支持STO1和STO2层级的订单追溯：

```sql
-- 直接订单
SELECT vbap.vbeln, vbap.posnr, '1' as source_level
FROM VBAP vbap ...

UNION ALL

-- STO1 层级
SELECT vbap.zzsto1 as vbeln, vbap.zzpos1 as posnr, '2' as source_level
FROM VBAP vbap ...
WHERE vbap.zzsto1 IS NOT NULL

UNION ALL

-- STO2 层级  
SELECT vbap.zzsto2 as vbeln, vbap.zzpos2 as posnr, '3' as source_level
FROM VBAP vbap ...
WHERE vbap.zzsto2 IS NOT NULL
```

### 3. 产品层次结构处理
实现5级产品层次结构的拆分和描述获取：

```sql
-- 产品层次结构1级
SUBSTRING(marc.prodh, 1, 5) as prodh1,
t179t1.vtext as vtext1_1,
-- 产品层次结构2级  
SUBSTRING(marc.prodh, 1, 8) as prodh2,
t179t2.vtext as vtext2_1,
-- ... 继续到5级
```

## 待完善功能

由于某些ABAP功能难以直接在SQL中实现，以下功能标记为待完善：

### 1. 文本读取功能
- **客户发票号码**: 需要实现`READ_TEXT`的等价逻辑（VBBP对象，Z002文本）
- **交货单抬头文本**: 需要实现`READ_TEXT`的等价逻辑（VBBK对象，0001/0002文本）
- **销售文本**: 需要实现`READ_TEXT`的等价逻辑（VBBP对象）

### 2. 货币转换
需要实现`CURRENCY_AMOUNT_SAP_TO_DISPLAY`的等价逻辑，目前使用原始金额。

### 3. 利润中心组信息
需要实现`zcl_fr_util=>get_prcgrp_info`的等价逻辑。

### 4. 外部数据库连接
- **海关数据**: 需要连接到`DB_EDC`数据库获取`SY_CUSTOMS_DN`表数据
- **财务数据**: 需要连接到`EDSAP`数据库获取`ZTFI0032B`表数据

### 5. 批次拆分逻辑
根据`p_chai_c`参数的批次拆分逻辑需要进一步实现。

## 使用说明

### 1. 参数替换
在WHERE子句中需要根据实际需求替换选择条件：

```sql
WHERE 1=1
    AND vbak.vkbur IN (...) -- 替换为实际的销售办公室范围
    AND vbak.vkgrp IN (...) -- 替换为实际的销售组范围  
    AND likp.vkorg IN (...) -- 替换为实际的销售组织范围
    -- ... 其他条件
```

### 2. 数据库连接配置
确保以下数据库连接可用：
- `SAPHANADB`: 主SAP HANA数据库
- `DB_EDC`: 海关数据库（用于获取监管方式等信息）
- `EDSAP`: 财务数据库（用于获取公司代码信息）

### 3. 性能优化建议
- 根据实际数据量调整WHERE条件，避免全表扫描
- 在高频查询字段上创建索引
- 考虑将常用的CTE结果物化为临时表

## 输出结构

最终输出包含超过100个字段，涵盖：
- 交货单基本信息（交货类型、交货单号、项次等）
- 客户信息（售达方、送达方、收款方等）
- 物料信息（物料编号、客户物料、描述等）
- 价格信息（单价、净价值、税额、含税金额等）
- 组织信息（销售组织、办公室、销售组等）
- 物流信息（重量、体积、装运条件等）
- 业务增强字段（高新技术代码、产品层次、利润中心等）

## 测试建议

1. **数据一致性测试**: 对比SQL输出与原ABAP程序输出
2. **性能测试**: 验证SQL查询性能是否满足业务要求
3. **边界条件测试**: 测试空值、异常数据等情况
4. **大数据量测试**: 验证在大数据量下的性能表现

## 维护说明

1. 当ABAP程序有功能更新时，需要同步更新SQL逻辑
2. 新增字段需要在相应的CTE中添加
3. 业务逻辑变更需要在FINAL_RESULT CTE中调整
4. 定期检查和优化查询性能

## 总结

本SQL CTE实现基本覆盖了ABAP程序ZSDR0047的核心功能，提供了高性能的数据查询能力。通过模块化的CTE设计，便于维护和扩展。对于标记为待完善的功能，建议根据实际业务需求逐步完善。