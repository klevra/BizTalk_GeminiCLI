# GEMINI.md - 업무 말투 변환기 (Business Tone Converter)

이 파일은 **업무 말투 변환기** 프로젝트의 아키텍처, 개발 원칙 및 워크플로우를 정의하는 가이드입니다. Gemini CLI 어시스턴트는 모든 작업 시 이 지침을 최우선으로 준수해야 합니다.

---

## 🚀 프로젝트 개요 (Project Overview)

본 프로젝트는 사용자가 입력한 일상적인 말투를 수신 대상(상사, 동료, 고객 등)에 적합한 **비즈니스 전문 어조로 변환**해주는 웹 서비스입니다.

- **핵심 기술**: Python (FastAPI), LangChain, Upstage Solar-Pro2 (LLM), Vanilla JavaScript
- **목표**: "완벽한 서비스"보다 "작동하는 핵심 기능"을 빠르게 구현하는 One Day 프로젝트

---

## 🛠️ 기술 스택 (Tech Stack)

| 영역 | 기술 |
| :--- | :--- |
| **Backend** | Python 3.11+, FastAPI, Uvicorn |
| **AI 연동** | LangChain, `langchain-upstage` (Solar-Pro2) |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Deployment** | Vercel |

---

## 📜 바이브 코딩 3원칙 (Development Principles)

효율적이고 정확한 개발을 위해 다음 3원칙을 엄격히 따릅니다.

### 1. 완료 기준 선행 정의 (Definition of Done First)
- 구현 전 "무엇을 만들면 끝인지" 체크리스트를 명확히 합니다.
- 불필요한 기능 확장을 지양하고 핵심 범위(MVP)에 집중합니다.

### 2. 조사 선행, 구현 후행 (Research First, Implement Later)
- 외부 API 연동이나 새로운 라이브러리 사용 전, 최신 문법과 사용법을 먼저 확인합니다.
- 코드를 작성하기 전에 논리적 흐름과 패키지 호환성을 검증합니다.

### 3. 버그 분석 선행, 수정 후행 (Analyze First, Fix Later)
- 에러 발생 시 즉시 코드를 수정하지 않고, 발생 원인을 먼저 분석하여 보고합니다.
- 근본적인 원인을 파악한 후에 해결책을 제시하고 실행합니다.

---

## 📁 계획된 디렉토리 구조 (Directory Structure)

```text
biztalk_gemini-cli/
├── backend/            # FastAPI 백엔드
│   ├── main.py         # 앱 진입점 및 CORS 설정
│   ├── routers/        # API 라우터 (convert.py)
│   ├── services/       # AI 변환 로직 (tone_converter.py)
│   ├── prompts/        # 프롬프트 템플릿 (templates.py)
│   └── models/         # Pydantic 스키마 (schemas.py)
├── frontend/           # 정적 프론트엔드
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
└── .env                # 환경 변수 (UPSTAGE_API_KEY) - Git 제외 대상
```

---

## ⌨️ 주요 실행 명령어 (Key Commands)

### 백엔드 실행
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 패키지 설치
```bash
pip install fastapi uvicorn langchain langchain-upstage python-dotenv
```

---

## ⚠️ 주의 사항 (Important Notes)

- **보안**: `.env` 파일은 절대 Git에 포함하지 않으며, API 키 노출에 각별히 주의합니다.
- **의존성**: `requirements.txt`에 필요한 패키지와 버전을 명확히 명시합니다.
- **CORS**: 프론트엔드에서 백엔드 호출 시 CORS 설정을 누락하지 않도록 주의합니다.

---

### @PRD_업무말투변환기.md 문서와 GEMINI.md 항상 최신화하기
* 모든 변경사항이 발생하면 (예를 들어 Source Code가 변경되거나 라이브러리 버전이 변경되면) md 문서도 반드시 같이 업데이트 합니다. 
* 구현이 완료된 사항들은 `완료 체크리스트`에 모두 체크표시를 해서 완료되었음을 반드시 표시하세요.
* `8. 단계별 구현 순서`에서 Step 별로 구현이 완료되면 체크표시를 해서 완료되었음을 반드시 표시하세요.

> 📌 **참고 문서**: 
> - `개요서_업무말투변환기.md`: 서비스 기획 배경 및 비즈니스 가치
> - `PRD_업무말투변환기.md`: 상세 기능 요구사항 및 구현 가이드

