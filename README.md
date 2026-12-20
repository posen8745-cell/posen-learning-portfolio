# 張博程｜高中學習歷程與 AI 協作專題

基隆私立二信高中普通科數理班的學習歷程與 AI 協作專題紀錄網站，整理 Python／APCS 練習、競賽參與、專題與學習成果及反思。這份網站也作為申請入學的學習歷程展示；網頁專題為 AI 協作，不列為獨立完成的程式作品，自己完成的部分以 Python 練習、課程程式與報告為準。

## 網站導覽

- [首頁與六項 AI 協作專題](https://posen8745-cell.github.io/posen-learning-portfolio/#projects)
- [單字工具的學習演進](https://posen8745-cell.github.io/posen-learning-portfolio/#vocabulary-growth)
- [學習及競賽紀錄](https://posen8745-cell.github.io/posen-learning-portfolio/#journey)
- [成果與證明文件](https://posen8745-cell.github.io/posen-learning-portfolio/#evidence)
- [跨領域學習探索](https://posen8745-cell.github.io/posen-learning-portfolio/#electrical)

## 專題方向

從日常學習與生活觀察出發，製作單字練習工具、T 字路口交通號誌模擬、坡地雨量警戒模擬、慢箋領藥日期試算、三同藥品資料查詢及家庭分路用電監測原型。

各專題以專案頁面中的 README、操作頁面和可查閱資料，區分已完成的軟體功能及尚未進行的實體硬體驗證。交通、雨量、家庭配電箱等模擬皆非實際安全監測或控制設備；藥品查詢與領藥日期工具亦不能替代藥師的專業核對。

### 交通號誌與順向坡監測的 Python 學習練習

完整網頁由我提出構想與需求、請 AI 協助製作；我另外請 AI 整理符合目前程度的 Python 簡化模型，作為自己重新撰寫 APCS 實作題的練習。相關簡化結果與原網頁模擬數據分開呈現。

- [T 字路口科技交警簡化模型](https://github.com/posen8745-cell/Technology-Enabled-Traffic-Police-System/blob/main/traffic_logic_verify.py)
- [雨量觸發式順向坡智慧位移監測簡化模型](https://github.com/posen8745-cell/slope-displacement-monitor/blob/main/slope_logic_verify.py)

### 慢箋領藥日計算

這個作品從領藥日期試算延伸到藥局的查找與提醒流程。選擇儲存時，姓名、生日與領藥輸入會加密存在目前的瀏覽器。解鎖後輸入生日，再選姓名，就能帶入上次的輸入。試算後可印出 50 × 30 mm 的提醒標籤，包含姓名、生日與下次試算領藥日期。展示與測試使用虛構資料。

[專題介紹](https://posen8745-cell.github.io/posen-learning-portfolio/#medication-project) · [操作頁面](https://posen8745-cell.github.io/Medication-collection-date-calculation/) · [慢箋專案 README](https://github.com/posen8745-cell/Medication-collection-date-calculation#readme)

## 網站部署

這是靜態網站。GitHub Pages 可設定為 `main` 分支的 `/(root)`，以根目錄 `index.html` 作為入口。`batch-1/evidence`、`batch-2/evidence`、`batch-3/evidence` 等資料夾保存網站所引用的原始證據。上傳或移動附件時，應保留相對路徑。

- 正式網站：<https://posen8745-cell.github.io/posen-learning-portfolio/>
- 專案原始碼：<https://github.com/posen8745-cell/posen-learning-portfolio>

## 資料呈現原則

競賽團體成果與個人成果分開標示；軟體模擬不宣稱為實體感測或工程驗證。成績、證書與參與情形以對應佐證為準。未公開的草稿與素材整理紀錄不放入正式作品網站。
