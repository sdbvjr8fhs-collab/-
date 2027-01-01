# AI 模型網頁系統

本專案提供了一個基本的 AI 網頁架構範例，包含 **FastAPI 後端** 與 **HTML 前端**。

## 專案結構
- `backend/app.py`: FastAPI 後端伺服器，負責載入模型與處理推理請求。
- `frontend/index.html`: 前端網頁介面，提供使用者輸入並與後端互動。
- `requirements.txt`: Python 依賴套件清單。

## 如何啟動

1. **安裝 Python 套件**：
   ```bash
   pip install -r requirements.txt
   ```

2. **啟動後端伺服器**：
   ```bash
   cd backend
   uvicorn app:app --reload
   ```
   後端將運行於 `http://localhost:8000`。您可以透過瀏覽器訪問 `http://localhost:8000/` 查看 API 狀態。

3. **開啟前端網頁**：
   直接用瀏覽器打開 `frontend/index.html` 檔案（或透過 Live Server 運行），即可輸入資料並與後端 AI 模型互動。

## 如何匯入模型
1. 將訓練好的模型檔案（如 `.pkl`, `.h5`, `.pth` 等）放入 `backend/` 目錄。
2. 在 `backend/app.py` 中引入對應的載入庫（如 `joblib`, `torch`, `tensorflow`）。
3. 在伺服器啟動時載入模型，並在 `/predict` API 中呼叫模型進行推理。
