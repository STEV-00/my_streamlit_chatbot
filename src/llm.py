"""OpenAI API 호출 및 스트리밍 처리."""

from typing import Any, Generator, Optional

from openai import OpenAI

from src.utils import format_openai_error


def get_client(api_key: Optional[str]) -> Optional[OpenAI]:
    """API 키가 있으면 OpenAI 클라이언트 반환, 없으면 None."""
    if not api_key or not api_key.strip():
        return None
    return OpenAI(api_key=api_key.strip())


def build_messages(system_prompt: str, history: list[dict[str, str]]) -> list[dict[str, str]]:
    """
    API 전송용 메시지 리스트 생성.
    system + (user/assistant) 히스토리.
    """
    messages: list[dict[str, Any]] = []
    if system_prompt and system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt.strip()})
    for msg in history:
        role = msg.get("role")
        content = msg.get("content", "")
        if role in ("user", "assistant", "system") and content is not None:
            messages.append({"role": role, "content": content})
    return messages


def stream_chat(
    client: OpenAI,
    messages: list[dict[str, str]],
    model: str,
    temperature: float,
) -> Generator[str, None, None]:
    """
    스트리밍 채팅 완료 호출. 청크 델타 텍스트를 yield.
    """
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        stream=True,
    )
    for chunk in stream:
        if chunk.choices and len(chunk.choices) > 0:
            delta = chunk.choices[0].delta
            if delta and delta.content:
                yield delta.content


def chat_completion(
    client: OpenAI,
    messages: list[dict[str, str]],
    model: str,
    temperature: float,
) -> str:
    """비스트리밍 한 번에 응답 (에러 시 폴백/테스트용)."""
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        stream=False,
    )
    if resp.choices and resp.choices[0].message:
        return resp.choices[0].message.content or ""
    return ""
