-- =====================================================================
-- ABAP Program ZSDR0047 转换为 SQL CTE
-- 出货明细查询报表 (Shipping Detail Inquiry Report)
-- 原始逻辑：frm_get_data_copy → frm_get_data_modify_copy → i_data
-- =====================================================================

WITH 
-- 预过滤所有表数据（MANDT=820），提高查询性能
-- =====================================================================

-- 核心交货相关表
LIKP AS (
    SELECT *
    FROM SAPHANADB.LIKP
    WHERE MANDT = '820'
),

LIPS AS (
    SELECT *
    FROM SAPHANADB.LIPS
    WHERE MANDT = '820'
),

-- 客户主数据表
KNA1 AS (
    SELECT *
    FROM SAPHANADB.KNA1
    WHERE MANDT = '820'
),

KNVP AS (
    SELECT *
    FROM SAPHANADB.KNVP
    WHERE MANDT = '820'
),

KNVV AS (
    SELECT *
    FROM SAPHANADB.KNVV
    WHERE MANDT = '820'
),

BUT000 AS (
    SELECT *
    FROM SAPHANADB.BUT000
    WHERE MANDT = '820'
),

-- 销售订单相关表
VBAK AS (
    SELECT *
    FROM SAPHANADB.VBAK
    WHERE MANDT = '820'
),

VBAP AS (
    SELECT *
    FROM SAPHANADB.VBAP
    WHERE MANDT = '820'
),

VBKD AS (
    SELECT *
    FROM SAPHANADB.VBKD
    WHERE MANDT = '820'
),

VBPA AS (
    SELECT *
    FROM SAPHANADB.VBPA
    WHERE MANDT = '820'
),

VBEP AS (
    SELECT *
    FROM SAPHANADB.VBEP
    WHERE MANDT = '820'
),

-- 发票相关表
VBRK AS (
    SELECT *
    FROM SAPHANADB.VBRK
    WHERE MANDT = '820'
),

VBRP AS (
    SELECT *
    FROM SAPHANADB.VBRP
    WHERE MANDT = '820'
),

-- 物料主数据表
MARA AS (
    SELECT *
    FROM SAPHANADB.MARA
    WHERE MANDT = '820'
),

MARC AS (
    SELECT *
    FROM SAPHANADB.MARC
    WHERE MANDT = '820'
),

MCHA AS (
    SELECT *
    FROM SAPHANADB.MCHA
    WHERE MANDT = '820'
),

-- 采购订单相关表
EKKO AS (
    SELECT *
    FROM SAPHANADB.EKKO
    WHERE MANDT = '820'
),

EKPO AS (
    SELECT *
    FROM SAPHANADB.EKPO
    WHERE MANDT = '820'
),

-- 定价条件表
A018 AS (
    SELECT *
    FROM SAPHANADB.A018
    WHERE MANDT = '820'
),

KONP AS (
    SELECT *
    FROM SAPHANADB.KONP
    WHERE MANDT = '820'
),

KONV AS (
    SELECT *
    FROM SAPHANADB.KONV
    WHERE MANDT = '820'
),

-- 组织结构表
T001L AS (
    SELECT *
    FROM SAPHANADB.T001L
    WHERE MANDT = '820'
),

TVKO AS (
    SELECT *
    FROM SAPHANADB.TVKO
    WHERE MANDT = '820'
),

-- 文本表
T156T AS (
    SELECT *
    FROM SAPHANADB.T156T
    WHERE MANDT = '820'
),

TVLKT AS (
    SELECT *
    FROM SAPHANADB.TVLKT
    WHERE MANDT = '820'
),

TVKBT AS (
    SELECT *
    FROM SAPHANADB.TVKBT
    WHERE MANDT = '820'
),

TVGRT AS (
    SELECT *
    FROM SAPHANADB.TVGRT
    WHERE MANDT = '820'
),

TVSBT AS (
    SELECT *
    FROM SAPHANADB.TVSBT
    WHERE MANDT = '820'
),

TVSAKT AS (
    SELECT *
    FROM SAPHANADB.TVSAKT
    WHERE MANDT = '820'
),

T179T AS (
    SELECT *
    FROM SAPHANADB.T179T
    WHERE MANDT = '820'
),

T005T AS (
    SELECT *
    FROM SAPHANADB.T005T
    WHERE MANDT = '820'
),

DD07T AS (
    SELECT *
    FROM SAPHANADB.DD07T
    WHERE MANDT = '820'
),

-- 人力资源相关表
PA0001 AS (
    SELECT *
    FROM SAPHANADB.PA0001
    WHERE MANDT = '820'
),

USR21 AS (
    SELECT *
    FROM SAPHANADB.USR21
    WHERE MANDT = '820'
),

ADRP AS (
    SELECT *
    FROM SAPHANADB.ADRP
    WHERE MANDT = '820'
),

ADRC AS (
    SELECT *
    FROM SAPHANADB.ADRC
    WHERE MANDT = '820'
),

-- 变更历史表
CDHDR AS (
    SELECT *
    FROM SAPHANADB.CDHDR
    WHERE MANDT = '820'
),

CDPOS AS (
    SELECT *
    FROM SAPHANADB.CDPOS
    WHERE MANDT = '820'
),

-- 特征值表
AUSP AS (
    SELECT *
    FROM SAPHANADB.AUSP
    WHERE MANDT = '820'
),

TKA02 AS (
    SELECT *
    FROM SAPHANADB.TKA02
    WHERE MANDT = '820'
),

-- 变量表
TVARVC AS (
    SELECT *
    FROM SAPHANADB.TVARVC
    WHERE MANDT = '820'
),

-- 自定义表
ZTMM0068 AS (
    SELECT *
    FROM SAPHANADB.ZTMM0068
    WHERE MANDT = '820'
),

ZTMM0068A AS (
    SELECT *
    FROM SAPHANADB.ZTMM0068A
    WHERE MANDT = '820'
),

ZTSD0117 AS (
    SELECT *
    FROM SAPHANADB.ZTSD0117
    WHERE MANDT = '820'
),

ZTSD0031D AS (
    SELECT *
    FROM SAPHANADB.ZTSD0031D
    WHERE MANDT = '820'
),

ZTSD0012 AS (
    SELECT *
    FROM SAPHANADB.ZTSD0012
    WHERE MANDT = '820'
),

ZTPP0431 AS (
    SELECT *
    FROM SAPHANADB.ZTPP0431
    WHERE MANDT = '820'
),

ZTSDR0047 AS (
    SELECT *
    FROM SAPHANADB.ZTSDR0047
    WHERE MANDT = '820'
),

ZTFI0057V AS (
    SELECT *
    FROM SAPHANADB.ZTFI0057V
    WHERE MANDT = '820'
),

ZTSD0008 AS (
    SELECT *
    FROM SAPHANADB.ZTSD0008
    WHERE MANDT = '820'
),

ZTSDOPERASTA AS (
    SELECT *
    FROM SAPHANADB.ZTSDOPERASTA
    WHERE MANDT = '820'
),

ZTMM0098 AS (
    SELECT *
    FROM SAPHANADB.ZTMM0098
    WHERE MANDT = '820'
),

ZTE_MARCPLM001 AS (
    SELECT *
    FROM SAPHANADB.ZTE_MARCPLM001
    WHERE MANDT = '820'
),

-- =====================================================================
-- 核心数据提取 CTE (对应 frm_get_data_copy)
-- =====================================================================

CORE_DELIVERY_DATA AS (
    SELECT 
        -- 交货单基本信息
        likp.lfart,                                           -- 交货类型
        likp.vbeln,                                          -- 外向交货
        lips.posnr,                                          -- 交货单项次
        likp.bldat,                                          -- 创建日期
        likp.wadat,                                          -- 计划交货时间
        likp.wadat_ist,                                      -- 实际扣账日期
        likp.wbstk,                                          -- 交货状态
        likp.vlstk,                                          -- EWM状态
        likp.vkorg,                                          -- 销售组织
        
        -- 客户信息
        likp.kunag,                                          -- 售达方
        kna1_sold.sortl AS sortl1,                           -- 售达方简称
        likp.kunnr,                                          -- 送达方
        kna1_ship.sortl AS sortl2,                           -- 送达方简称
        vbpa.kunnr AS kunnr2,                               -- 收款方
        kna1_bill.sortl AS sortl3,                           -- 收款方简称
        vbpa.pernr,                                          -- 业务员
        
        -- 销售组织信息
        vbak.vkbur,                                          -- 销售办公室
        vbak.vkgrp,                                          -- 销售组
        
        -- 订单信息
        lips.vgbel,                                          -- 订单
        lips.vgpos,                                          -- 订单项次
        
        -- 物料信息
        lips.matnr,                                          -- 物料编号
        lips.kdmat,                                          -- 客户物料
        lips.arktx,                                          -- 物料描述
        lips.lfimg,                                          -- 销售数量
        lips.vrkme,                                          -- 销售单位
        
        -- 基本业务信息
        vbak.waerk,                                          -- 币别
        vbak.augru,                                          -- 订单原因
        likp.lgnum,                                          -- 仓库
        lips.werks,                                          -- 工厂
        lips.lgort,                                          -- 存储位置
        lips.charg,                                          -- 批号
        
        -- 创建人员信息
        vbak.ernam AS ernam1,                               -- 订单创建者
        likp.ernam,                                          -- 出货单创建人员
        
        -- 重量体积信息
        lips.ntgew,                                          -- 净重
        lips.brgew,                                          -- 毛重
        lips.gewei,                                          -- 重量单位
        lips.volum,                                          -- 体积
        lips.voleh,                                          -- 体积单位
        
        -- 装运信息
        likp.vsbed,                                          -- 装运条件
        likp.pdstk,                                          -- POD状态
        tvlkt.vtext AS vtext1,                               -- 交货类型描述
        
        -- 特殊处理
        likp.sdabw,                                          -- 特殊处理标识
        lips.matkl,                                          -- 物料组
        marc.matgr,                                          -- 物料分组
        
        -- 关务信息
        likp.zzgw_complete,                                  -- 关务处理状态
        likp.zzmodel,                                        -- 报关模式
        marc.zzbaxh,                                         -- 备案序号
        kna1_ship.pson1,                                     -- 报关模式描述
        marc.zzhs_code,                                      -- HS CODE
        
        -- 存储位置描述
        t001l.lgobe,                                         -- 仓储地点描述
        
        -- 报关信息
        lips.zzprice,                                        -- 报关单价
        lips.uecha,                                          -- 上层项目批
        
        -- 利润中心和日期
        lips.prctr,                                          -- 利润中心
        likp.podat,                                          -- 交货证明日期
        
        -- 区域和商品分类代码
        mara.zzaregion,                                      -- 区域
        mara.zzcmcc,                                         -- 商品分类代码
        
        -- 台湾相关
        likp.ztw_sexport_num,                               -- 台湾税务出口报单号码
        likp.spe_wauhr_ist,                                 -- 实际扣账时间
        
        -- 移动类型
        lips.bwart,                                          -- 移动类型
        t156t.btext,                                         -- 移动类型描述
        
        -- 数量和基本单位
        lips.lgmng,                                          -- 数量
        lips.meins,                                          -- 物料基本单位
        
        -- 自定义字段
        ztpp0431.eeee,                                       -- EEEE字段
        likp.zzinnum,                                        -- 内部编号
        likp.zzfield3,                                       -- 核注清单
        ztsd0117.zzgoods_flow,                              -- 货物流向
        
        -- 添加排序和去重需要的字段
        ROW_NUMBER() OVER (PARTITION BY likp.vbeln, lips.posnr ORDER BY likp.vbeln, lips.posnr) as rn
        
    FROM LIKP likp
    INNER JOIN LIPS lips ON lips.vbeln = likp.vbeln
    LEFT JOIN KNA1 kna1_ship ON likp.kunnr = kna1_ship.kunnr AND likp.zzmodel = kna1_ship.zzmodel
    LEFT JOIN KNA1 kna1_sold ON likp.kunag = kna1_sold.kunnr 
    INNER JOIN VBAK vbak ON vbak.vbeln = lips.vgbel
    LEFT JOIN VBPA vbpa ON vbpa.vbeln = vbak.vbeln AND vbpa.parvw = 'RG'
    LEFT JOIN KNA1 kna1_bill ON vbpa.kunnr = kna1_bill.kunnr
    INNER JOIN TVARVC tvarvc ON likp.lfart = tvarvc.low AND tvarvc.name = 'ZSD_DNTYPE_REPORT'
    LEFT JOIN TVLKT tvlkt ON likp.lfart = tvlkt.lfart AND tvlkt.spras = '1'  -- 中文
    LEFT JOIN MARC marc ON lips.matnr = marc.matnr AND lips.werks = marc.werks
    LEFT JOIN MARA mara ON lips.matnr = mara.matnr
    LEFT JOIN T001L t001l ON lips.lgort = t001l.lgort AND lips.werks = t001l.werks
    LEFT JOIN T156T t156t ON lips.bwart = t156t.bwart 
                         AND lips.sobkz = t156t.sobkz 
                         AND lips.kzbew = t156t.kzbew 
                         AND lips.kzvbr = t156t.kzvbr 
                         AND t156t.spras = '1'  -- 中文
                         AND t156t.kzzug = ''
    LEFT JOIN ZTPP0431 ztpp0431 ON ztpp0431.plant = lips.werks AND ztpp0431.cust_pn = lips.kdmat
    LEFT JOIN ZTSD0117 ztsd0117 ON likp.vbeln = ztsd0117.vbeln
    
    WHERE 1=1
        -- 这里需要根据实际的选择条件来替换，在ABAP中这些是通过SELECT-OPTIONS传入的参数
        -- AND vbak.vkbur IN (...) -- s_vkbur
        -- AND vbak.vkgrp IN (...) -- s_vkgrp  
        -- AND likp.ernam IN (...) -- s_ernam
        -- AND likp.vkorg IN (...) -- s_vkorg
        -- AND likp.lfart IN (...) -- s_lfart
        -- AND likp.sdabw IN (...) -- s_sdabw
        -- AND likp.pdstk IN (...) -- s_pdstk
        -- AND likp.wbstk IN (...) -- s_wbstk
        -- AND likp.vbeln IN (...) -- s_vbeln
        -- AND likp.bldat IN (...) -- s_bldat
        -- AND lips.posnr IN (...) -- s_posnr
        -- AND likp.wadat IN (...) -- s_wadat
        -- AND likp.wadat_ist IN (...) -- s_datist
        -- AND likp.kunag IN (...) -- s_kunag
        -- AND likp.kunnr IN (...) -- s_kunnr
        -- AND lips.vgbel IN (...) -- s_vgbel
        -- AND lips.vgpos IN (...) -- s_vgpos
        -- AND lips.matnr IN (...) -- s_matnr
        -- AND lips.kdmat IN (...) -- s_kdmat
        -- AND lips.arktx IN (...) -- s_arktx
        -- AND lips.werks IN (...) -- s_werks
        -- AND lips.lgort IN (...) -- s_lgort
        -- AND lips.prctr IN (...) -- s_prctr
        -- AND likp.zzgw_complete IN (...) -- p_gwzy
),

-- 去除重复数据 (对应ABAP中的 SORT 和 DELETE ADJACENT DUPLICATES)
DELIVERY_DATA_UNIQUE AS (
    SELECT *
    FROM CORE_DELIVERY_DATA
    WHERE rn = 1  -- 保留每个 vbeln+posnr 的第一条记录
),

-- =====================================================================
-- 数据增强 CTE (对应 frm_get_data_modify_copy)
-- =====================================================================

-- 业务员信息查询
EMPLOYEE_INFO AS (
    SELECT DISTINCT
        vbak.ernam,
        usr21.bname,
        adrp.persnumber,
        adrp.name_last AS sname
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBAK vbak ON vbak.vbeln = du.vgbel
    INNER JOIN USR21 usr21 ON vbak.ernam = usr21.bname
    INNER JOIN ADRP adrp ON usr21.persnumber = adrp.persnumber
    
    UNION ALL
    
    SELECT DISTINCT
        likp.ernam,
        usr21.bname,
        adrp.persnumber,
        adrp.name_last AS sname
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN LIKP likp ON likp.vbeln = du.vbeln
    INNER JOIN USR21 usr21 ON likp.ernam = usr21.bname
    INNER JOIN ADRP adrp ON usr21.persnumber = adrp.persnumber
),

-- 发票信息
BILLING_INFO AS (
    SELECT 
        vbrp.vgbel,
        vbrp.vgpos,
        lips.uecha,
        vbrk.vbeln,
        vbrk.fkart,
        vbrk.xblnr,  -- 三联式发票
        vbrk.land1,
        vbrk.fkdat,  -- 开票日期
        vbrp.autyp,
        vbrp.aubel,
        vbrp.aupos,
        ROW_NUMBER() OVER (PARTITION BY vbrp.vgbel, vbrp.vgpos ORDER BY vbrk.vbeln) as rn
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBRP vbrp ON vbrp.vgbel = du.vbeln AND vbrp.vgpos = du.posnr
    INNER JOIN VBRK vbrk ON vbrk.vbeln = vbrp.vbeln
    LEFT JOIN LIPS lips ON vbrp.vgbel = lips.vbeln AND vbrp.vgpos = lips.posnr
    WHERE vbrk.fkart <> 'ZF8'
      AND vbrk.fksto <> 'X'  -- 非取消
      AND vbrk.sfakn = ''    -- 有效发票
      AND vbrp.fkimg <> 0
),

-- 报关发票信息
CUSTOMS_BILLING_INFO AS (
    SELECT 
        vbrp.vgbel,
        vbrp.vgpos,
        lips.uecha,
        vbrk.vbeln,
        vbrk.fkart,
        vbrk.belnr,  -- 报关发票
        vbrk.land1,
        vbrp.autyp,
        vbrp.aubel,
        vbrp.aupos,
        ROW_NUMBER() OVER (PARTITION BY vbrp.vgbel, vbrp.vgpos ORDER BY vbrk.vbeln) as rn
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBRP vbrp ON vbrp.vgbel = du.vbeln AND vbrp.vgpos = du.posnr
    INNER JOIN VBRK vbrk ON vbrk.vbeln = vbrp.vbeln
    LEFT JOIN LIPS lips ON vbrp.vgbel = lips.vbeln AND vbrp.vgpos = lips.posnr
    WHERE vbrk.fkart = 'ZF8'
),

-- 订单行项目详细信息（包括多角贸易订单）
ORDER_ITEM_DETAILS AS (
    SELECT 
        du.vgbel as base_vbeln,
        du.vgpos as base_posnr,
        vbap.vbeln,
        vbap.posnr,
        vbap.waerk,
        vbap.posex,  -- 客户采购单项次
        vbap.kdmat,  -- 客户物料
        vbap.netpr,  -- 单价
        vbap.kpein,  -- 定价基数
        vbap.kmein,  -- 定价单位
        vbap.zzkunnr_e, -- 终端客户
        '1' as source_level  -- 直接订单
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBAP vbap ON vbap.vbeln = du.vgbel AND vbap.posnr = du.vgpos
    
    UNION ALL
    
    -- STO1 层级
    SELECT 
        du.vgbel as base_vbeln,
        du.vgpos as base_posnr,
        vbap.zzsto1 as vbeln,
        vbap.zzpos1 as posnr,
        vbap.waerk,
        vbap.posex,
        vbap.kdmat,
        vbap.netpr,
        vbap.kpein,
        vbap.kmein,
        vbap.zzkunnr_e,
        '2' as source_level  -- STO1
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBAP vbap ON vbap.vbeln = du.vgbel AND vbap.posnr = du.vgpos
    WHERE vbap.zzsto1 IS NOT NULL AND vbap.zzsto1 <> ''
    
    UNION ALL
    
    -- STO2 层级
    SELECT 
        du.vgbel as base_vbeln,
        du.vgpos as base_posnr,
        vbap.zzsto2 as vbeln,
        vbap.zzpos2 as posnr,
        vbap.waerk,
        vbap.posex,
        vbap.kdmat,
        vbap.netpr,
        vbap.kpein,
        vbap.kmein,
        vbap.zzkunnr_e,
        '3' as source_level  -- STO2
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBAP vbap ON vbap.vbeln = du.vgbel AND vbap.posnr = du.vgpos
    WHERE vbap.zzsto2 IS NOT NULL AND vbap.zzsto2 <> ''
),

-- 订单业务数据
ORDER_BUSINESS_DATA AS (
    SELECT DISTINCT
        du.vgbel,
        vbkd.posnr,
        vbkd.bstkd,  -- 客户采购编号
        vbkd.zterm,  -- 付款条件
        vbkd.kursk,  -- 汇率
        vbkd.ihrez   -- 您的参考
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBKD vbkd ON vbkd.vbeln = du.vgbel
),

-- 采购订单信息
PURCHASE_ORDER_INFO AS (
    SELECT DISTINCT
        ekpo.ebeln,
        ekpo.ebelp,
        ekko.waers,
        ekpo.matnr,
        ekpo.netpr,
        ekpo.peinh,
        ekpo.bprme,
        ekko.unsez,  -- 来源订单号
        ekko.wkurs,  -- 汇率
        ekko.ernam   -- 采购单创建人
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN EKPO ekpo ON 1=1  -- 这里需要根据实际业务逻辑来连接
    INNER JOIN EKKO ekko ON ekpo.ebeln = ekko.ebeln
),

-- 终端客户信息（从ZTSD0012获取）
END_CUSTOMER_INFO AS (
    SELECT DISTINCT
        du.vgbel,
        du.vgpos,
        ztsd0012.kunnr_e,
        ztsd0012.postx  -- 客户物料描述
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBAK vbak ON vbak.vbeln = du.vgbel
    INNER JOIN ZTSD0012 ztsd0012 ON ztsd0012.vkorg = vbak.vkorg 
                                AND ztsd0012.kunnr = vbak.kunnr 
                                AND ztsd0012.matnr = du.matnr 
                                AND ztsd0012.kdmat = du.kdmat
),

-- 客户业务伙伴信息
CUSTOMER_PARTNER_INFO AS (
    SELECT DISTINCT
        knvp.kunnr,
        knvp.kunn2,
        knvp.parvw,
        knvp.pernr,
        but000.bu_sort1 as sortl
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN KNVP knvp ON knvp.kunnr = du.kunag OR knvp.kunnr = du.kunnr
    LEFT JOIN BUT000 but000 ON knvp.kunn2 = but000.partner
),

-- 地址信息（送达方相关）
ADDRESS_INFO AS (
    SELECT DISTINCT
        vbpa.vbeln,
        vbpa.kunnr,
        vbpa.parvw,
        vbpa.pernr,
        vbpa.adrnr,
        but000.bu_sort1 as sortl,
        adrc.name1,
        adrc.street,
        adrc.str_suppl1 as street2,
        adrc.str_suppl2 as street3,
        adrc.str_suppl3 as street4,
        adrc.location as street5,
        adrc.city1,
        adrc.home_city,
        adrc.city2,
        adrc.country,
        t005t.landx
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBPA vbpa ON vbpa.vbeln = du.vgbel
    LEFT JOIN BUT000 but000 ON vbpa.kunnr = but000.partner
    LEFT JOIN ADRC adrc ON vbpa.adrnr = adrc.addrnumber
    LEFT JOIN T005T t005t ON adrc.country = t005t.land1 AND t005t.spras = '1'
),

-- 装运条件描述
SHIPPING_CONDITION_DESC AS (
    SELECT DISTINCT
        du.vsbed,
        tvsbt.vtext
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN TVSBT tvsbt ON du.vsbed = tvsbt.vsbed
),

-- 特殊处理标识描述
SPECIAL_HANDLING_DESC AS (
    SELECT DISTINCT
        du.sdabw,
        tvsakt.bezei
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN TVSAKT tvsakt ON du.sdabw = tvsakt.sdabw
),

-- 物流托运单信息
LOGISTICS_INFO AS (
    SELECT DISTINCT
        ztsd0031d.zdnvbeln,
        ztsd0031d.zdnposnr,
        ztsd0031d.vbeln as logistics_vbeln
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN ZTSD0031D ztsd0031d ON ztsd0031d.zdnvbeln = du.vbeln 
                                  AND ztsd0031d.zdnposnr = du.posnr
),

-- 税率信息
TAX_RATE_INFO AS (
    SELECT DISTINCT
        konv.vbeln,
        konv.kbetr
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN KONV konv ON konv.vbeln = du.vgbel
    WHERE konv.kschl = 'MWST'  -- 增值税条件类型
),

-- 销售办公室和销售组描述
SALES_ORG_DESC AS (
    SELECT DISTINCT
        tvkbt.vkbur,
        tvkbt.bezei as office_desc,
        tvgrt.vkgrp,
        tvgrt.bezei as group_desc
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN TVKBT tvkbt ON du.vkbur = tvkbt.vkbur
    LEFT JOIN TVGRT tvgrt ON du.vkgrp = tvgrt.vkgrp
),

-- =====================================================================
-- 高新技术代码和产品层次结构信息
-- =====================================================================

-- 高新技术代码信息
HIGH_TECH_INFO AS (
    SELECT DISTINCT
        du.wadat_ist,
        du.matnr,
        ztmm0068.ht_code,
        ztmm0068.ht_txt01,
        ztmm0068.ht_txt,
        ztmm0068a.ht_code as ht_code_a,
        ztmm0068a.ht_txt01 as ht_txt01_a,
        ztmm0068a.ht_txt as ht_txt_a
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN ZTMM0068A ztmm0068a ON ztmm0068a.matnr = du.matnr 
                                 AND du.wadat_ist BETWEEN ztmm0068a.datum_ab AND ztmm0068a.datum_bis
    LEFT JOIN ZTMM0068 ztmm0068 ON ztmm0068a.ht_code = ztmm0068.ht_code
),

-- 产品层次结构信息
PRODUCT_HIERARCHY_INFO AS (
    SELECT DISTINCT
        du.prctr,
        du.matnr,
        marc.prodh,
        -- 产品层次结构1级
        SUBSTRING(marc.prodh, 1, 5) as prodh1,
        t179t1.vtext as vtext1_1,
        -- 产品层次结构2级  
        SUBSTRING(marc.prodh, 1, 8) as prodh2,
        t179t2.vtext as vtext2_1,
        -- 产品层次结构3级
        SUBSTRING(marc.prodh, 1, 11) as prodh3,
        t179t3.vtext as vtext3_1,
        -- 产品层次结构4级
        SUBSTRING(marc.prodh, 1, 14) as prodh4,
        t179t4.vtext as vtext4_1,
        -- 产品层次结构5级
        SUBSTRING(marc.prodh, 1, 17) as prodh5,
        t179t5.vtext as vtext5_1
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN MARC marc ON marc.matnr = du.matnr AND marc.werks = du.werks
    LEFT JOIN T179T t179t1 ON t179t1.prodh = SUBSTRING(marc.prodh, 1, 5) AND t179t1.spras = '1'
    LEFT JOIN T179T t179t2 ON t179t2.prodh = SUBSTRING(marc.prodh, 1, 8) AND t179t2.spras = '1'
    LEFT JOIN T179T t179t3 ON t179t3.prodh = SUBSTRING(marc.prodh, 1, 11) AND t179t3.spras = '1'
    LEFT JOIN T179T t179t4 ON t179t4.prodh = SUBSTRING(marc.prodh, 1, 14) AND t179t4.spras = '1'
    LEFT JOIN T179T t179t5 ON t179t5.prodh = SUBSTRING(marc.prodh, 1, 17) AND t179t5.spras = '1'
),

-- 利润中心信息
PROFIT_CENTER_INFO AS (
    SELECT DISTINCT
        du.prctr,
        -- 这里需要调用 zcl_fr_util=>get_prcgrp_info 的等价逻辑
        -- 暂时用空值代替，需要根据实际业务逻辑补充
        CAST(NULL AS VARCHAR(10)) as khinr,
        CAST(NULL AS VARCHAR(20)) as hitxt
    FROM DELIVERY_DATA_UNIQUE du
),

-- 特征值信息（包装方式等）
CHARACTERISTIC_INFO AS (
    SELECT DISTINCT
        ausp.objek,
        ausp.atinn,
        ausp.atwrt
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN MCHA mcha ON mcha.matnr = du.matnr 
                        AND mcha.werks = du.werks 
                        AND mcha.charg = du.charg
    INNER JOIN AUSP ausp ON ausp.objek = mcha.cuobj_bm
    WHERE ausp.atinn = '0000000014'  -- 包装方式特征
),

-- 批次数量汇总（用于批次拆分逻辑）
BATCH_QUANTITY_SUMMARY AS (
    SELECT 
        du.vbeln,
        du.matnr,
        du.uecha,
        SUM(du.lfimg) as total_lfimg,
        SUM(du.ntgew) as total_ntgew,
        SUM(du.brgew) as total_brgew,
        SUM(du.volum) as total_volum
    FROM DELIVERY_DATA_UNIQUE du
    WHERE du.uecha IS NOT NULL AND du.uecha <> ''
    GROUP BY du.vbeln, du.matnr, du.uecha
),

-- 客户发票号码信息 (通过TEXT读取)
CUSTOMER_INVOICE_INFO AS (
    SELECT DISTINCT
        du.vbeln,
        du.posnr,
        -- 这里需要实现READ_TEXT的等价逻辑
        -- 暂时用空值代替，实际应该读取VBBP对象的Z002文本
        CAST(NULL AS VARCHAR(40)) as customer_invoice_text
    FROM DELIVERY_DATA_UNIQUE du
),

-- 交货单抬头文本信息
DELIVERY_HEADER_TEXT AS (
    SELECT DISTINCT
        du.vbeln,
        -- 这里需要实现READ_TEXT的等价逻辑
        -- 暂时用空值代替，实际应该读取VBBK对象的0001,0002文本
        CAST(NULL AS VARCHAR(500)) as header_txt1
    FROM DELIVERY_DATA_UNIQUE du
),

-- 两角贸易境外保留利润信息
INTERCOMPANY_PROFIT_INFO AS (
    SELECT DISTINCT
        du.vgbel,
        du.vgpos,
        ztsd0008.orp
    FROM DELIVERY_DATA_UNIQUE du
    INNER JOIN VBAP vbap ON vbap.vbeln = du.vgbel AND vbap.posnr = du.vgpos
    LEFT JOIN ZTSD0008 ztsd0008 ON ztsd0008.vkorg = du.vkorg 
                               AND ztsd0008.vtweg = vbap.vtweg
                               AND ztsd0008.kunag = du.kunag
                               AND ztsd0008.kunnr = du.kunnr
    WHERE vbap.zzknumh IS NOT NULL AND vbap.zzknumh <> ''  -- 多角代码不为空
),

-- 销售文本信息
SALES_TEXT_INFO AS (
    SELECT DISTINCT
        du.vgbel,
        du.vgpos,
        -- 这里需要实现READ_TEXT的等价逻辑
        -- 暂时用空值代替，实际应该读取VBBP对象的销售文本
        CAST(NULL AS VARCHAR(500)) as sale_txt
    FROM DELIVERY_DATA_UNIQUE du
),

-- 货物流向文本信息
GOODS_FLOW_TEXT AS (
    SELECT DISTINCT
        du.zzgoods_flow,
        dd07t.ddtext
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN DD07T dd07t ON dd07t.domname = 'ZSD_GOODS_FLOW'
                         AND dd07t.domvalue_l = du.zzgoods_flow
                         AND dd07t.ddlanguage = '1'
    WHERE du.zzgoods_flow IS NOT NULL
),

-- 集团客户信息
GROUP_CUSTOMER_INFO AS (
    SELECT DISTINCT
        du.kunag,
        kna1.zzkunnr4 as kunag_group,
        kna1_grp.name1 as kunag_group_name1,
        but000.name_org1 as kunag_name
    FROM DELIVERY_DATA_UNIQUE du
    LEFT JOIN KNA1 kna1 ON kna1.kunnr = du.kunag
    LEFT JOIN KNA1 kna1_grp ON kna1_grp.kunnr = kna1.zzkunnr4
    LEFT JOIN BUT000 but000 ON but000.partner = du.kunag
),

-- =====================================================================
-- 最终结果集合并 CTE (对应 i_data 内表结构)
-- =====================================================================

FINAL_RESULT AS (
    SELECT 
        -- 基本交货信息
        du.lfart,
        du.vbeln,
        du.posnr,
        du.bldat,
        du.wadat,
        du.wadat_ist,
        du.wbstk,
        du.vlstk,
        du.vkorg,
        
        -- 客户信息
        du.kunag,
        du.sortl1,
        du.kunnr,
        du.sortl2,
        du.kunnr2,
        du.sortl3,
        du.pernr,
        
        -- 业务员姓名
        COALESCE(emp_order.sname, emp_delivery.sname) as sname1,  -- 业务员名称
        COALESCE(emp_order_creator.sname, '') as sname2,          -- 订单创建者名称  
        COALESCE(emp_delivery_creator.sname, '') as sname3,       -- 出货单创建人员名称
        
        -- 销售组织信息
        du.vkbur,
        COALESCE(sod.office_desc, '') as bezei1,  -- 销售办公室描述
        du.vkgrp,
        COALESCE(sod.group_desc, '') as bezei,    -- 销售组名称
        
        -- 订单信息
        du.vgbel,
        du.vgpos,
        COALESCE(obd.bstkd, '') as bstkd,         -- 客户采购编号
        COALESCE(oid.posex, '') as posex,         -- 客户采购单项次
        
        -- 物料信息
        du.matnr,
        du.kdmat,
        du.arktx,
        du.lfimg,
        du.vrkme,
        
        -- 价格信息 (需要实现货币转换逻辑)
        CAST(COALESCE(oid.netpr, 0) AS DECIMAL(15,2)) as netpr,           -- 单价
        COALESCE(oid.kpein, 1) as kpein,                                  -- 定价基数
        
        -- 计算净价 (netpr2) = netpr / kpein
        CAST(COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1) AS DECIMAL(16,6)) as netpr2,
        COALESCE(oid.kpein, 1) as kpein2,                                 -- 净价基数
        COALESCE(oid.kmein, '') as kmein,                                 -- 定价单位
        
        -- 计算净价值 (netwr) = (netpr / kpein) * lfimg
        CAST((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg AS DECIMAL(15,2)) as netwr,
        
        -- 含税标识 (需要根据业务逻辑确定)
        CASE 
            WHEN COALESCE(tri.kbetr, 0) > 0 THEN 'Y'
            ELSE 'N'
        END as tax,
        
        -- 税率
        COALESCE(tri.kbetr, 0) as kbetr,
        
        -- 计算税额 (mwsbp) = netwr * kbetr / 100
        CAST(((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg) * COALESCE(tri.kbetr, 0) / 100 AS DECIMAL(13,2)) as mwsbp,
        
        -- 计算含税金额 (totalnetwr) = netwr + mwsbp
        CAST(((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg) * (1 + COALESCE(tri.kbetr, 0) / 100) AS DECIMAL(15,2)) as totalnetwr,
        
        -- 币别和业务信息
        COALESCE(oid.waerk, du.waerk) as waerk,
        du.augru,
        
        -- 发票信息
        COALESCE(bi.vbeln, '') as vbeln2,                   -- 发票号码
        COALESCE(cii.customer_invoice_text, '') as vbeln3,  -- 客户发票资料
        COALESCE(cbi.vbeln, '') as vbeln4,                  -- 报关发票
        COALESCE(bi.xblnr, '') as vbeln5,                   -- 三联式发票
        
        -- 付款条件和汇率
        COALESCE(obd.zterm, '') as zterm,
        COALESCE(obd.kursk, 0) as kursk,
        
        -- 仓储信息
        du.lgnum,
        du.werks,
        du.lgort,
        du.charg,
        
        -- 创建人员
        du.ernam1,
        du.ernam,
        
        -- 重量体积
        du.ntgew,
        du.brgew,
        du.vsbed,
        COALESCE(scd.vtext, '') as vtext,           -- 装运条件描述
        COALESCE(li.logistics_vbeln, '') as vbeln6, -- 物流托运单
        du.pdstk,
        du.vtext1,
        
        -- 接单中心信息 (需要根据业务逻辑补充)
        du.kunag as kunag1,
        du.sortl1 as sortl4,
        du.kunnr as kunnr1,
        du.sortl2 as sortl5,
        du.kunnr as kunnr3,   -- SB特别合作伙伴
        du.sortl2 as sortl6,
        
        -- CNY金额 (需要实现汇率转换逻辑)
        CAST(((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg) AS DECIMAL(15,2)) as cnynetwr,
        
        -- 重量体积单位
        du.gewei,
        du.volum,
        du.voleh,
        
        -- 终端客户
        COALESCE(eci.kunnr_e, oid.zzkunnr_e, '') as kunnr_e,
        '' as sortl7,  -- 终端客户简称 (需要从BUT000获取)
        
        -- 特殊处理
        du.sdabw,
        COALESCE(shd.bezei, '') as bezei2,  -- 标识描述
        
        -- 物料分组
        du.matkl,
        du.matgr,
        
        -- 关务信息
        du.zzgw_complete,
        du.zzmodel,
        du.zzbaxh,
        CASE 
            WHEN COALESCE(tri.kbetr, 0) > 0 THEN 'Y'
            ELSE 'N'
        END as bs,  -- 含税否
        du.pson1,
        du.zzhs_code,
        du.lgobe,
        
        -- 自定义字段
        COALESCE(ci.atwrt, '') as aufnr,     -- 内部订单
        '' as zcase,                         -- 专案名称 (从ZTSD0012获取)
        '' as zmodel,                        -- 机型 (从ZTSD0012获取)
        COALESCE(ci.atwrt, '') as atwrt,     -- 包装方式
        du.zzissue_type,
        du.zzvbeln,
        COALESCE(eci.postx, '') as zzsppm,   -- 商品品名
        du.bolnr,
        du.sgt_scat,
        
        -- 报关单价和金额
        du.zzprice,
        CAST(du.zzprice * du.lfimg AS DECIMAL(15,2)) as totalzzprice,
        
        -- 接单中心销售组织
        du.vkorg as vkorg1,
        du.uecha,
        
        -- 利润中心和产品层次
        COALESCE(pci.khinr, '') as khinr,
        COALESCE(pci.hitxt, '') as hitxt,
        COALESCE(phi.prodh, '') as prodh,
        COALESCE(phi.vtext1_1, '') as vtext_1,
        phi.prodh1,
        COALESCE(phi.vtext1_1, '') as vtext1_1,
        phi.prodh2,
        COALESCE(phi.vtext2_1, '') as vtext2_1,
        phi.prodh3,
        COALESCE(phi.vtext3_1, '') as vtext3_1,
        phi.prodh4,
        COALESCE(phi.vtext4_1, '') as vtext4_1,
        phi.prodh5,
        COALESCE(phi.vtext5_1, '') as vtext5_1,
        
        -- 高新技术代码
        COALESCE(hti.ht_code_a, hti.ht_code, '') as ht_code,
        COALESCE(hti.ht_txt01_a, hti.ht_txt01, '') as ht_txt01,
        COALESCE(hti.ht_txt_a, hti.ht_txt, '') as ht_txt,
        
        du.prctr,
        du.podat,
        
        -- CNY未税总金额
        CAST(((COALESCE(oid.netpr, 0) / COALESCE(oid.kpein, 1)) * du.lfimg) AS DECIMAL(15,2)) as cnynotax,
        
        -- 其他字段
        du.zzaregion as werks2,
        '' as butext,        -- 需要从相关表获取
        du.zzaregion,
        du.zzcmcc,
        '' as zzknumh,       -- 多角代码
        COALESCE(ipi.orp, 0) as orp,  -- 境外保留利润
        du.ztw_sexport_num,
        du.spe_wauhr_ist,
        du.bwart,
        du.btext,
        '' as ship_txt,      -- 运输方式
        COALESCE(dht.header_txt1, '') as header_txt1,
        
        -- 利润中心相关 (收货方)
        '' as prctr1,        -- 收货利润中心
        '' as khinr1,        -- 收货利润中心组
        '' as hitxt1,        -- 收货利润中心组描述
        '' as exclude,       -- 出货方是否合并冲销
        '' as exclude1,      -- 收货方是否合并冲销
        
        COALESCE(obd.ihrez, '') as ihrez,  -- 您的参考
        
        -- ALV相关字段
        '' as sel,           -- 选择标识
        '' as mes,           -- 消息
        0 as num_push_down,  -- 下推数量
        du.posnr as posnr_old,
        '' as vbeln_push_down,
        NULL as color,       -- 颜色信息
        
        -- 开票日期
        COALESCE(bi.fkdat, CAST('1900-01-01' AS DATE)) as fkdat,
        
        -- 客户物料描述
        COALESCE(eci.postx, '') as postx,
        
        -- 监管和成交方式 (从外部数据库获取，暂时为空)
        '' as supv_modenm,   -- 监管方式名称
        '' as trans_mode,    -- 成交方式代码
        
        -- 工单号
        '' as aufnr1,        -- 工单号
        COALESCE(obd.bstkd, '') as ztra_po,  -- 多角订单客户PO
        
        -- 日期和标记
        CAST('1900-01-01' AS DATE) as zdate,  -- 最后修改日
        '' as zflag,         -- 删除标记
        
        -- 地址信息
        COALESCE(sti.sale_txt, '') as sale_txt,
        COALESCE(ai.name1, '') as name1,
        COALESCE(ai.street, '') as street,
        COALESCE(ai.street2, '') as street2,
        COALESCE(ai.street3, '') as street3,
        COALESCE(ai.street4, '') as street4,
        COALESCE(ai.street5, '') as street5,
        COALESCE(ai.city1, '') as city1,
        COALESCE(ai.home_city, '') as home_city,
        COALESCE(ai.city2, '') as city2,
        COALESCE(ai.country, '') as country,
        
        -- 数量和基本单位
        du.lgmng,
        du.meins,
        
        -- 首个日期 (需要从VBEP获取)
        CAST('1900-01-01' AS DATE) as edatu,
        
        -- 出货类型描述
        du.pson1 as pson2,
        
        -- 立臻相关字段
        0 as zpr2,
        0 as zprs,
        0 as zpr2_je,
        0 as zprs_je,
        '' as zzwbzq,
        '' as zzmbzq,
        du.zzinnum,
        du.zzfield3,
        du.eeee,
        
        -- 客户信息
        COALESCE(gci.kunag_name, '') as kunag_name,
        du.zzgoods_flow,
        COALESCE(gft.ddtext, '') as ddtext,
        COALESCE(gci.kunag_group, '') as kunag_group,
        COALESCE(gci.kunag_group_name1, '') as kunag_group_name1
        
    FROM DELIVERY_DATA_UNIQUE du
    
    -- 关联各种增强信息
    LEFT JOIN EMPLOYEE_INFO emp_order ON emp_order.ernam = du.ernam1
    LEFT JOIN EMPLOYEE_INFO emp_delivery ON emp_delivery.ernam = du.ernam
    LEFT JOIN EMPLOYEE_INFO emp_order_creator ON emp_order_creator.ernam = du.ernam1
    LEFT JOIN EMPLOYEE_INFO emp_delivery_creator ON emp_delivery_creator.ernam = du.ernam
    
    LEFT JOIN BILLING_INFO bi ON bi.vgbel = du.vbeln AND bi.vgpos = du.posnr AND bi.rn = 1
    LEFT JOIN CUSTOMS_BILLING_INFO cbi ON cbi.vgbel = du.vbeln AND cbi.vgpos = du.posnr AND cbi.rn = 1
    
    LEFT JOIN ORDER_ITEM_DETAILS oid ON oid.base_vbeln = du.vgbel AND oid.base_posnr = du.vgpos AND oid.source_level = '1'
    LEFT JOIN ORDER_BUSINESS_DATA obd ON obd.vbeln = du.vgbel
    
    LEFT JOIN END_CUSTOMER_INFO eci ON eci.vgbel = du.vgbel AND eci.vgpos = du.vgpos
    LEFT JOIN CUSTOMER_PARTNER_INFO cpi ON cpi.kunnr = du.kunag
    LEFT JOIN ADDRESS_INFO ai ON ai.vbeln = du.vgbel
    
    LEFT JOIN SHIPPING_CONDITION_DESC scd ON scd.vsbed = du.vsbed
    LEFT JOIN SPECIAL_HANDLING_DESC shd ON shd.sdabw = du.sdabw
    LEFT JOIN LOGISTICS_INFO li ON li.zdnvbeln = du.vbeln AND li.zdnposnr = du.posnr
    
    LEFT JOIN TAX_RATE_INFO tri ON tri.vbeln = du.vgbel
    LEFT JOIN SALES_ORG_DESC sod ON sod.vkbur = du.vkbur AND sod.vkgrp = du.vkgrp
    
    LEFT JOIN HIGH_TECH_INFO hti ON hti.wadat_ist = du.wadat_ist AND hti.matnr = du.matnr
    LEFT JOIN PRODUCT_HIERARCHY_INFO phi ON phi.prctr = du.prctr AND phi.matnr = du.matnr
    LEFT JOIN PROFIT_CENTER_INFO pci ON pci.prctr = du.prctr
    LEFT JOIN CHARACTERISTIC_INFO ci ON ci.objek IS NOT NULL
    
    LEFT JOIN CUSTOMER_INVOICE_INFO cii ON cii.vbeln = du.vbeln AND cii.posnr = du.posnr
    LEFT JOIN DELIVERY_HEADER_TEXT dht ON dht.vbeln = du.vbeln
    LEFT JOIN INTERCOMPANY_PROFIT_INFO ipi ON ipi.vgbel = du.vgbel AND ipi.vgpos = du.vgpos
    LEFT JOIN SALES_TEXT_INFO sti ON sti.vgbel = du.vgbel AND sti.vgpos = du.vgpos
    LEFT JOIN GOODS_FLOW_TEXT gft ON gft.zzgoods_flow = du.zzgoods_flow
    LEFT JOIN GROUP_CUSTOMER_INFO gci ON gci.kunag = du.kunag
)

-- 最终选择所有字段，对应ABAP的i_data内表
SELECT * FROM FINAL_RESULT
ORDER BY vbeln, posnr;