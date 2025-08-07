# SOLAPI 카카오톡 알림톡 & SMS 서버

SOLAPI를 통해 카카오톡 알림톡과 SMS를 발송할 수 있는 Flask 서버입니다.

## 기능

- SMS 발송
- 카카오톡 알림톡 발송
- 잔액 조회
- 헬스 체크

## 설치 및 실행

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. 환경변수 설정

`env_example.txt` 파일을 참고하여 `.env` 파일을 생성하고 SOLAPI API 키를 설정하세요.

```bash
cp env_example.txt .env
```

`.env` 파일을 편집하여 실제 SOLAPI API 키를 입력하세요:

```
SOLAPI_API_KEY=your_actual_api_key
SOLAPI_API_SECRET=your_actual_api_secret
```

### 3. 서버 실행

```bash
python app.py
```

서버는 `http://localhost:5000`에서 실행됩니다.

## API 엔드포인트

### 1. 홈페이지
- **GET** `/`
- 서버 정보와 사용 가능한 엔드포인트 목록을 반환합니다.

### 2. SMS 발송
- **POST** `/send-sms`
- 요청 본문:
```json
{
    "to": "01012345678",
    "from": "발신번호",
    "text": "SMS 내용"
}
```

### 3. 카카오톡 알림톡 발송
- **POST** `/send-kakao-alimtalk`
- 요청 본문:
```json
{
    "to": "01012345678",
    "template_id": "템플릿ID",
    "variables": {
        "변수명": "값"
    }
}
```

### 4. 잔액 조회
- **GET** `/balance`
- SOLAPI 계정의 잔액을 조회합니다.

### 5. 헬스 체크
- **GET** `/health`
- 서버 상태를 확인합니다.

## 사용 예시

### cURL을 사용한 SMS 발송

```bash
curl -X POST http://localhost:5000/send-sms \
  -H "Content-Type: application/json" \
  -d '{
    "to": "01012345678",
    "from": "발신번호",
    "text": "안녕하세요! SMS 테스트입니다."
  }'
```

### cURL을 사용한 카카오톡 알림톡 발송

```bash
curl -X POST http://localhost:5000/send-kakao-alimtalk \
  -H "Content-Type: application/json" \
  -d '{
    "to": "01012345678",
    "template_id": "템플릿ID",
    "variables": {
      "name": "홍길동",
      "company": "테스트회사"
    }
  }'
```

## 주의사항

1. SOLAPI 계정이 필요하며, API 키와 시크릿을 발급받아야 합니다.
2. 카카오톡 알림톡을 사용하려면 SOLAPI에서 알림톡 템플릿을 등록해야 합니다.
3. 발신번호는 SOLAPI에서 등록된 번호만 사용할 수 있습니다.
4. 실제 운영 환경에서는 보안을 위해 HTTPS를 사용하세요.

## 에러 처리

서버는 다음과 같은 에러 상황을 처리합니다:

- 필수 필드 누락 (400 Bad Request)
- SOLAPI API 호출 실패 (500 Internal Server Error)
- 잘못된 요청 형식 (400 Bad Request)

## 개발 환경

- Python 3.7+
- Flask 2.3.3
- requests 2.31.0
- python-dotenv 1.0.0
- flask-cors 4.0.0 