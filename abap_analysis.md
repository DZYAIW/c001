# ABAP Program ZSDR0047 Analysis

## Program Overview
- **Purpose**: 出货明细查询报表 (Shipping Detail Inquiry Report)
- **Main Execution Flow**: frm_get_data_copy → frm_get_data_modify_copy
- **Target**: Convert to SQL CTE format producing equivalent of `i_data` internal table

## Core SELECT Statements

### 1. frm_get_data_copy (Primary Data Extraction)
Two main SELECT statements based on conditions:
- First SELECT: When s_vkgrp OR s_vkbur are not initial
- Second SELECT: When both s_vkgrp AND s_vkbur are initial (more inclusive)

**Core Tables in Main SELECT:**
- LIKP (Delivery Header)
- LIPS (Delivery Items) 
- KNA1 (Customer Master)
- VBAK (Sales Document Header)
- VBPA (Sales Document Partners)
- TVARVC (Table Variables)
- TVLKT (Delivery Types)
- MARC (Plant/Material Status)
- MARA (Material Master)
- T001L (Storage Locations)
- T156T (Movement Type Texts)
- ZTPP0431 (Custom table)
- ZTSD0117 (Custom table)

### 2. frm_get_data_modify_copy (Data Enrichment)
Multiple SELECT statements for additional data:
- Business partner information (BUT000)
- Sales organization data (TVKO)
- Order data (VBAP, VBKD)
- Billing data (VBRK, VBRP)
- Purchase order data (EKPO, EKKO)
- Various master data tables

## Tables Requiring Pre-filtering CTEs (MANDT='820')

### Standard SAP Tables:
- LIKP, LIPS, KNA1, KNVP, VBAK, VBAP, VBKD
- BUT000, KNVV, T156T, A018, KONP, VBRK, VBPA
- TVLKT, MARC, T001L, CDHDR, CDPOS, MARA
- TVKO, TVSBT, KONV, ZTSD0031D, MCHA, AUSP
- TKA02, T179T, TVARVC, EKPO, EKKO, VBEP
- PA0001, TVKBT, TVGRT, ADRP, USR21, ADRC
- T005T, VBRP, ZTMM0098, ZTE_MARCPLM001, DD07T

### Custom Tables:
- ZTMM0068, ZTMM0068A, ZTSD0117, ZTSD0031D
- ZTSD0012, ZTPP0431, ZTSDR0047, ZTFI0057V
- ZTSD0008, ZTSDOPERASTA

## Output Structure (st_data)
Over 100 fields including:
- Delivery information (vbeln, posnr, lfart, etc.)
- Customer data (kunag, kunnr, sortl, etc.)
- Material data (matnr, kdmat, arktx, etc.)
- Financial data (netpr, netwr, mwsbp, etc.)
- Various calculated and enriched fields