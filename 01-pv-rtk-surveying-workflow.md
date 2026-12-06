# PV RTK Surveying & Layout Workflow | 光伏 RTK 测量与桩位工作流

**Status / 状态：** Workflow design and prototype direction / 工作流设计与原型方向

## English

### Objective
Create a repeatable workflow for organizing PV pile-point data collected during RTK surveying and preparing it for field layout and map review.

### Scope
- Import and inspect point-coordinate datasets.
- Check coordinate order, units, projection, and obvious outliers.
- Organize pile points into rows and a defined traversal sequence.
- Support serpentine (back-and-forth) row ordering where appropriate.
- Export review data for CAD/GIS/Google Earth workflows, including KML where coordinate reference information is known.

### Practical context
The workflow is informed by field experience using Hi-Target (中海达) RTK equipment on PV sites. The intended tool direction includes reusable spreadsheet templates and a future surveying assistant.

### Important limitations
- A coordinate reference system and zone must be confirmed before transformation.
- No coordinate transformation should be guessed from a filename alone.
- Point order and row spacing must be checked against approved drawings and field conditions.
- This repository currently documents the workflow and intended capabilities; it does not claim that a finished commercial application has been released.

## 中文

### 目标
建立可重复使用的光伏桩位数据处理流程，将 RTK 测量点整理为便于现场放样、复核和地图查看的数据。

### 工作范围
- 导入并检查桩位坐标数据。
- 核对坐标顺序、单位、投影信息及明显异常点。
- 按阵列行组织桩位，并建立明确的遍历顺序。
- 在适用情况下实现蛇形（往返式）行排序。
- 在坐标参考信息明确的前提下，输出供 CAD/GIS/Google Earth 使用的数据，包括 KML。

### 实际背景
该工作流来自使用中海达 RTK 设备参与光伏场址测量的工程实践，后续工具方向包括可复用的 Excel 模板和测量辅助程序。

### 重要边界
- 坐标转换前必须确认坐标参考系及分带。
- 不能仅凭文件名猜测坐标转换参数。
- 桩位顺序和排距必须依据批准图纸及现场情况复核。
- 本仓库目前记录的是工作流和拟开发能力，不宣称已经发布成熟商业软件。
