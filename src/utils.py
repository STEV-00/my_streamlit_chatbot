"""공통 유틸: 로깅, 예외 메시지 포맷 등."""

import logging
from typing import Optional

# 앱 로거
logger = logging.getLogger("streamlit_chatbot")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
    logger.addHandler(handler)


def format_openai_error(exc: BaseException) -> str:
    """
    OpenAI 관련 예외를 사용자 친화적 메시지로 변환.
    - API 키 누락/잘못됨
    - Rate limit
    - 네트워크/타임아웃
    - 기타
    """
    err_str = str(exc).lower()
    err_type = type(exc).__name__

    if "api_key" in err_str or "authentication" in err_str or "invalid" in err_str and "key" in err_str:
        return (
            "🔑 **API 키 문제**\n\n"
            "OpenAI API 키가 없거나 잘못되었습니다. `.env` 파일에 `OPENAI_API_KEY`를 설정했는지 확인해 주세요."
        )
    if "rate" in err_str or "limit" in err_str or "quota" in err_str:
        return (
            "⏱️ **사용량 제한**\n\n"
            "요청이 너무 많거나 사용 한도를 초과했습니다. 잠시 후 다시 시도해 주세요."
        )
    if "timeout" in err_str or "connection" in err_str or "network" in err_str:
        return (
            "🌐 **네트워크 오류**\n\n"
            "연결이 끊어졌거나 시간이 초과되었습니다. 인터넷 연결을 확인한 뒤 다시 시도해 주세요."
        )
    if "context_length" in err_str or "token" in err_str and "maximum" in err_str:
        return (
            "📏 **토큰 제한**\n\n"
            "대화가 너무 길어서 모델이 처리할 수 없습니다. '대화 초기화'로 새로 시작해 보세요."
        )

    # 기본: 원본 메시지 요약
    short = str(exc).split("\n")[0][:200]
    return f"❌ **오류** ({err_type})\n\n{short}"
