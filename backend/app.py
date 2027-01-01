from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI(title="20種人格特質心理測驗 API", description="包含20種動物與物品人格特質的無付費API心理測驗系統")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuizSubmission(BaseModel):
    answers: List[int]

PERSONALITIES = {
    "Lion": {
        "title": "🦁 獅子（王者領袖）",
        "description": "天生具有領導魅力，自信果斷，喜歡掌控全局，在團體中總是自然成為主導者與精神支柱。",
        "traits": ["王者風範", "自信果斷", "掌控全局", "領袖魅力"]
    },
    "Owl": {
        "title": "🦉 貓頭鷹（睿智學者）",
        "description": "冷靜觀察，博學多聞，追求真理與深度思考。不輕易盲從，總能在關鍵時刻給出最深刻的見解。",
        "traits": ["博學多聞", "冷靜觀察", "深度思考", "追求真理"]
    },
    "Wolf": {
        "title": "🐺 孤狼（獨立策略家）",
        "description": "擁有極強的獨立性與戰術思維，不隨波逐流。享受獨處，習慣靠自己的實力解決所有難題。",
        "traits": ["獨立自主", "戰術思維", "享受獨處", "堅毅不撓"]
    },
    "Dolphin": {
        "title": "🐬 海豚（社交發電機）",
        "description": "熱情開朗，擅長人際互動，充滿同理心與幽默感，總是能輕易炒熱氣氛，為周遭帶來無盡歡樂。",
        "traits": ["熱情開朗", "社交達人", "充滿同理", "歡樂泉源"]
    },
    "Fox": {
        "title": "🦊 狐狸（機智謀略家）",
        "description": "反應極快，應變能力一流，充滿智慧與彈性。擅長察言觀色，總能用最巧妙的方式化解危機。",
        "traits": ["機智靈敏", "應變力強", "充滿彈性", "聰明過人"]
    },
    "Bear": {
        "title": "🐻 棕熊（穩重守護者）",
        "description": "踏實可靠，保護欲強，給人無比的安全感。外表看似溫和，但在關鍵時刻展現出驚人的力量與擔當。",
        "traits": ["踏實可靠", "保護欲強", "穩重踏實", "強大擔當"]
    },
    "Cat": {
        "title": "🐱 貓咪（優雅神祕者）",
        "description": "保有強烈的好奇心與個人空間，優雅、自主且帶有一點神祕感。懂得享受生活，活得隨性而精緻。",
        "traits": ["優雅自主", "神祕感", "好奇心強", "享受生活"]
    },
    "Eagle": {
        "title": "🦅 老鷹（高瞻遠矚者）",
        "description": "視野宏觀，目標明確，具備強大的執行力與決心。不拘泥於小節，專注於宏大的願景與未來。",
        "traits": ["視野宏觀", "目標明確", "執行力強", "高瞻遠矚"]
    },
    "Rabbit": {
        "title": "🐰 兔子（敏銳觀察者）",
        "description": "心思細膩，對周遭環境變化極度敏感，溫和善良。擅長傾聽，總能察覺到別人忽略的小細節。",
        "traits": ["心思細膩", "敏銳觀察", "溫和善良", "善於傾聽"]
    },
    "Turtle": {
        "title": "🐢 烏龜（堅毅耐心者）",
        "description": "大智若愚，毅力驚人，不受外界雜音干擾，一步一腳印穩健地朝目標前進，最終達成大業。",
        "traits": ["堅毅不拔", "耐心十足", "穩健踏實", "大智若愚"]
    },
    "Diamond": {
        "title": "💎 鑽石（堅韌永恆者）",
        "description": "內心強大，抗壓性極高。經過無數壓力的淬鍊後，散發出無與倫比的光芒與堅不可摧的意志。",
        "traits": ["內心強大", "極高抗壓", "璀璨耀眼", "意志堅定"]
    },
    "Hourglass": {
        "title": "⏳ 沙漏（時間管理者）",
        "description": "重視效率與規律，善於規劃，對節奏掌控精準。認為時間就是資源，絕不浪費每一分每一秒。",
        "traits": ["重視效率", "生活規律", "精準掌控", "條理分明"]
    },
    "Compass": {
        "title": "🧭 指南針（堅定方向者）",
        "description": "原則性強，內心有明確的價值觀與底線。在人生十字路口時從不迷失方向，是眾人信賴的燈塔。",
        "traits": ["原則性強", "方向明確", "堅守底線", "指引迷津"]
    },
    "Lantern": {
        "title": "🏮 紅燈籠（溫暖療癒者）",
        "description": "充滿同理心與溫暖，總是默默照亮黑暗，給予身邊受挫的人心靈上的慰藉與勇氣。",
        "traits": ["溫暖療癒", "充滿同理", "默默奉獻", "心靈避風港"]
    },
    "Anchor": {
        "title": "⚓ 船錨（定海神針者）",
        "description": "在混亂與危機中保持絕對的鎮定。當大家慌亂時，你的存在就是穩定全場的定海神針。",
        "traits": ["絕對鎮定", "穩定全場", "臨危不亂", "強大支柱"]
    },
    "Lightning": {
        "title": "⚡ 閃電（行動派先鋒）",
        "description": "雷厲風行，效率極高，討厭拖泥帶水。只要有想法就會立刻付諸行動，追求瞬間爆發的成果。",
        "traits": ["雷厲風行", "極高效率", "說做就做", "爆發力強"]
    },
    "Piano": {
        "title": "🎹 鋼琴（感性藝術家）",
        "description": "情感豐富，對美學與藝術有極高感知力。彈奏出生活的喜怒哀樂，浪漫且細膩地看待這個世界。",
        "traits": ["情感豐富", "美學感知", "浪漫細膩", "藝術靈魂"]
    },
    "Shield": {
        "title": "🛡️ 盾牌（忠誠庇護者）",
        "description": "極具防衛心與忠誠度。對於自己重視的家人、朋友或價值，誓死捍衛到底，絕不允許他人侵犯。",
        "traits": ["極度忠誠", "堅決捍衛", "強大防衛", "可靠保護"]
    },
    "Key": {
        "title": "🗝️ 金鑰匙（破局智多星）",
        "description": "擅長解開各種複雜難題。總能從刁鑽的角度切入，在絕境中找到通往成功的關鍵解法。",
        "traits": ["解題高手", "破局思維", "刁鑽角度", "關鍵鑰匙"]
    },
    "Vine": {
        "title": "🌿 綠藤蔓（強韌適應者）",
        "description": "生命力極強，隨遇而安。無論環境多麼惡劣貧瘠，都能找到縫隙不斷向上攀爬與生長。",
        "traits": ["極強生命力", "隨遇而安", "不斷生長", "韌性十足"]
    }
}

@app.get("/")
def read_root():
    return {"message": "20種人格特質心理測驗 API 運行中！"}

@app.post("/api/quiz/submit")
def submit_quiz(submission: QuizSubmission):
    answers = submission.answers
    total_score = sum(answers) * 7 + len(answers) * 3
    personality_keys = list(PERSONALITIES.keys())
    matched_key = personality_keys[total_score % len(personality_keys)]
    result = PERSONALITIES[matched_key]
    return {
        "status": "success",
        "personality_type": matched_key,
        "result": result
    }
