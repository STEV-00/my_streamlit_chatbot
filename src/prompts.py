"""시스템 프롬프트 및 기본 설정."""

DEFAULT_SYSTEM_PROMPT = """당신은 친절하고 유용한 AI 어시스턴트입니다.
사용자의 질문에 정확하고 이해하기 쉽게 답변해 주세요.
한국어로 답변합니다."""

DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_TEMPERATURE = 0.7

# 선택 가능한 모델 목록 (사이드바용)
AVAILABLE_MODELS = [
    "gpt-4o-mini",
    "gpt-4o",
    "gpt-4-turbo",
    "gpt-3.5-turbo",
]
