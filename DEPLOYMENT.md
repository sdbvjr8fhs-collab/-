# 🚀 溫馨心靈角落心理測驗網站 - 上線部署指南

本專案採用前後端分離架構，您可以透過以下免費平台輕鬆將網站上線，讓全球的朋友都能透過瀏覽器或手機遊玩！

---

## 一、 後端部署 (FastAPI 雲端上線)
我們推薦使用 **Render** 或 **Railway**（提供免費額度）。本專案已備好 `render.yaml` 設定檔。

### 步驟 (以 Render 為例)：
1. 將本專案推送到您的 **GitHub** 倉庫。
2. 登入 [Render 官網](https://render.com/)，點擊 **New +** ➔ **Web Service**。
3. 連接您的 GitHub 倉庫，選擇本專案。
4. Render 會自動偵測 `render.yaml` 設定：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn backend.app:app --host 0.0.0.0 --port $PORT`
5. 點擊 **Create Web Service**，幾分鐘後即可取得後端 API 網址（例如 `https://your-backend.onrender.com`）。

---

## 二、 前端部署 (靜態網頁上線)
前端 `frontend/index.html` 可以免費部署到以下任何一個平台：

1. **GitHub Pages** (最推薦)：
   - 將專案推送到 GitHub。
   - 在倉庫的 **Settings** ➔ **Pages** 中，將 Source 設為 `main` 分支與 `/frontend` 資料夾，幾秒後即可上線。
2. **Vercel / Netlify**：
   - 註冊 Vercel，拖曳上傳 `frontend` 資料夾或連動 GitHub 即可免費一鍵上線。

> 💡 **小提醒**：當前端上線後，記得將 `frontend/index.html` 中的 `fetch('http://localhost:8000/api/quiz/submit')` 改為您在 Render 部署取得的正式後端 API 網址！
