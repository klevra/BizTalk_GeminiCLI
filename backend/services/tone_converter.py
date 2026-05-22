import os
import logging
from dotenv import load_dotenv
from openai import OpenAI
from backend.prompts.templates import PROMPTS

# .env 파일을 강제로 다시 로드합니다 (기존 환경 변수 덮어쓰기)
load_dotenv(override=True)

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ToneConverter:
    def __init__(self):
        api_key = os.getenv("UPSTAGE_API_KEY")
        
        if not api_key:
            logger.error("UPSTAGE_API_KEY가 설정되지 않았습니다.")
        else:
            # 보안을 위해 키의 일부만 로그에 출력하여 확인
            logger.info(f"API Key loaded: {api_key[:10]}...{api_key[-5:]}")

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.upstage.ai/v1"
        )
        self.model = "solar-pro"

    async def convert(self, text: str, target_audience: str) -> str:
        system_prompt = PROMPTS.get(target_audience, PROMPTS["boss"])
        
        try:
            # API 키가 유효한지 다시 한번 확인
            if not self.client.api_key:
                raise Exception("API 키가 로드되지 않았습니다. .env 파일을 확인해주세요.")
                
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": text}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"LLM 호출 중 오류 발생: {str(e)}")
            raise Exception(f"LLM 호출 중 오류 발생: {str(e)}")
