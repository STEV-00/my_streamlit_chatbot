"""채팅 UI 렌더링: 메시지 목록, 입력창, 스트리밍 표시."""

from typing import Callable, Optional

import streamlit as st

from src.llm import stream_chat
from src.utils import format_openai_error, logger


def render_message(role: str, content: str) -> None:
    """role별로 한 메시지 렌더링 (user / assistant)."""
    with st.chat_message(role):
        st.markdown(content)


def render_messages(messages: list[dict]) -> None:
    """기존 대화 메시지 전체를 role별로 렌더링."""
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        if role == "system":
            continue
        render_message(role, content)


def render_streaming_assistant(
    client,
    messages: list[dict],
    model: str,
    temperature: float,
    on_done: Optional[Callable[[str], None]] = None,
) -> Optional[str]:
    """
    어시스턴트 응답을 스트리밍으로 표시.
    placeholder에 점진 갱신, 완료 시 전체 내용을 반환하고 on_done(전체텍스트) 호출.
    실패 시 에러 메시지 반환.
    """
    try:
        full_content: list[str] = []
        place = st.empty()
        with place.container():
            with st.chat_message("assistant"):
                content_placeholder = st.empty()
                with st.status("응답 생성 중...", state="running") as status:
                    try:
                        for chunk in stream_chat(client, messages, model, temperature):
                            full_content.append(chunk)
                            content_placeholder.markdown("".join(full_content))
                        status.update(label="완료", state="complete")
                    except Exception as e:
                        status.update(label="오류", state="error")
                        raise e

        result = "".join(full_content)
        if on_done:
            on_done(result)
        return None
    except Exception as e:
        logger.exception("Streaming error")
        err_msg = format_openai_error(e)
        return err_msg


def show_error(message: str) -> None:
    """에러 메시지를 st.error로 표시."""
    st.error(message)
