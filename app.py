"""
Streamlit Web Chatbot - 엔트리 포인트
"""

import os

import streamlit as st
# from dotenv import load_dotenv

from src.llm import build_messages, get_client
from src.prompts import AVAILABLE_MODELS, DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE
from src.ui import render_messages, render_streaming_assistant, show_error

# load_dotenv()

# 페이지 설정: 제목, 아이콘, 레이아웃
st.set_page_config(
    page_title="Streamlit Web Chatbot",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 세션 상태 초기화
def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "system_prompt" not in st.session_state:
        st.session_state.system_prompt = os.getenv("DEFAULT_SYSTEM_PROMPT", "") or DEFAULT_SYSTEM_PROMPT
    if "model" not in st.session_state:
        st.session_state.model = os.getenv("DEFAULT_MODEL", "") or DEFAULT_MODEL
    if "temperature" not in st.session_state:
        st.session_state.temperature = DEFAULT_TEMPERATURE


init_session_state()

# 환경변수: API 키
api_key = os.getenv("OPENAI_API_KEY", "").strip()

# 사이드바
with st.sidebar:
    st.header("⚙️ 설정")

    # 모델 선택 (환경변수 기본값을 초기값으로)
    default_model = st.session_state.model
    model_index = next((i for i, m in enumerate(AVAILABLE_MODELS) if m == default_model), 0)
    st.session_state.model = st.selectbox(
        "모델",
        options=AVAILABLE_MODELS,
        index=model_index,
        key="sidebar_model",
    )

    # temperature 슬라이더 (0~1)
    st.session_state.temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=st.session_state.temperature,
        step=0.1,
        key="sidebar_temperature",
    )

    # 대화 초기화
    if st.button("대화 초기화", type="primary", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    # 시스템 프롬프트 보기/수정 (수정하면 세션에 반영)
    st.subheader("시스템 프롬프트")
    st.session_state.system_prompt = st.text_area(
        "시스템 프롬프트 (수정 시 세션에 반영)",
        value=st.session_state.system_prompt,
        height=160,
        key="sidebar_system_prompt",
        label_visibility="collapsed",
    )

# API 키 누락 시 안내
if not api_key:
    st.warning(
        "🔑 **OPENAI_API_KEY**가 설정되지 않았습니다. `.env` 파일에 API 키를 넣거나 "
        "환경 변수로 설정한 뒤 앱을 다시 실행해 주세요."
    )
    st.stop()

# 메인 영역: 기존 대화 메시지 렌더링
render_messages(st.session_state.messages)

# 입력창
if prompt := st.chat_input("메시지를 입력하세요"):
    # 사용자 메시지 즉시 화면에 반영
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 어시스턴트 응답: 스트리밍 + 로딩
    client = get_client(api_key)
    if not client:
        show_error("API 키를 읽을 수 없습니다. 환경 변수를 확인해 주세요.")
        st.stop()

    api_messages = build_messages(st.session_state.system_prompt, st.session_state.messages)

    def append_assistant(content: str):
        st.session_state.messages.append({"role": "assistant", "content": content})

    err_msg = render_streaming_assistant(
        client,
        api_messages,
        model=st.session_state.model,
        temperature=st.session_state.temperature,
        on_done=append_assistant,
    )
    if err_msg:
        show_error(err_msg)
    else:
        st.rerun()
