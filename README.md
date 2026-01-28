# Streamlit Web Chatbot

Streamlit 기반 웹 챗봇. OpenAI API(gpt-4o-mini)를 사용하며, 스트리밍 응답과 대화 히스토리 유지를 지원합니다.

## 요구사항

- Python 3.11+
- OpenAI API 키

## 설치

```bash
pip install -r requirements.txt
```

## 환경 변수 설정

1. `.env.example`을 복사하여 `.env` 파일 생성:
   ```bash
   cp .env.example .env
   ```
2. `.env`에서 `OPENAI_API_KEY`를 본인의 API 키로 설정:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key
   DEFAULT_MODEL=gpt-4o-mini   # 선택 사항
   ```

## 실행 방법

```bash
streamlit run app.py
```

브라우저에서 `http://localhost:8501` 로 접속합니다.

## 프로젝트 구조

```
.
├── app.py              # Streamlit 엔트리
├── requirements.txt
├── .env.example
├── README.md
└── src/
    ├── llm.py          # OpenAI 호출/스트리밍
    ├── prompts.py      # 시스템 프롬프트/기본 설정
    ├── ui.py           # 채팅 UI 렌더링
    └── utils.py        # 공통 유틸(로깅, 예외 포맷)
```

## 기능

- **대화 히스토리**: `st.session_state`로 유지, 새로고침 전까지 보존
- **스트리밍**: 어시스턴트 응답을 토큰 단위로 점진 표시
- **사이드바**: 모델 선택, temperature 슬라이더, 대화 초기화, 시스템 프롬프트 편집
- **에러 처리**: API 키 누락, rate limit, 네트워크 오류 등 구분 후 안내

## 배포 팁

- **Streamlit Cloud**: GitHub 연동 후 `app.py` 경로 지정, Secrets에 `OPENAI_API_KEY` 등록
- **Docker**: `streamlit run app.py --server.port 8501` 로 실행하는 Dockerfile 작성
- **환경 변수**: 배포 환경에서는 `.env` 대신 플랫폼 Secrets/환경 변수 사용 권장
