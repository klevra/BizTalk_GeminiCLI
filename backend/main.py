from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.routers import convert
import os

app = FastAPI()

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 실무 배포 시 특정 도메인으로 제한 필요
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(convert.router, prefix="/api")

# Health Check
@app.get("/health")
async def health_check():
    return {"status": "ok"}

# 정적 파일 서빙 (프론트엔드)
# frontend 디렉토리가 루트에 있으므로 이를 마운트합니다.
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
