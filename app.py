from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from datetime import datetime
from solapi import SolapiMessageService
from solapi.model.request.message import Message

# 환경변수 로드
load_dotenv()

app = Flask(__name__)
CORS(app)

# SOLAPI 설정
SOLAPI_API_KEY = os.getenv('SOLAPI_API_KEY')
SOLAPI_API_SECRET = os.getenv('SOLAPI_API_SECRET')

# SOLAPI 메시지 서비스 초기화
message_service = SolapiMessageService(
    api_key=SOLAPI_API_KEY,
    api_secret=SOLAPI_API_SECRET
)

@app.route('/')
def home():
    """홈페이지"""
    return jsonify({
        "message": "SOLAPI 카카오톡 알림톡 & SMS 서버",
        "endpoints": {
            "sms": "/send-sms",
            "kakao_alimtalk": "/send-kakao-alimtalk",
            "balance": "/balance"
        }
    })

@app.route('/send-sms', methods=['POST'])
def send_sms():
    """SMS 발송 API"""
    try:
        data = request.get_json()
        
        # 필수 필드 검증
        required_fields = ['to', 'from', 'text']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"필수 필드가 누락되었습니다: {field}"}), 400
        
        # Message 객체 생성
        message = Message(
            to=data['to'],
            from_=data['from'],
            text=data['text']
        )
        
        # SMS 발송
        response = message_service.send(message)
        
        return jsonify({
            "message": "SMS 발송 성공",
            "result": {
                "status": "success",
                "response": str(response)
            }
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/send-kakao-alimtalk', methods=['POST'])
def send_kakao_alimtalk():
    """카카오톡 알림톡 발송 API"""
    try:
        data = request.get_json()
        
        # 필수 필드 검증
        required_fields = ['to', 'template_id']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"필수 필드가 누락되었습니다: {field}"}), 400
        
        # 카카오톡 알림톡 Message 객체 생성
        message = Message(
            to=data['to'],
            from_=data.get('from', '01038749300'),  # 기본 발신번호
            kakaoOptions={
                "pfId": data['template_id'],
                "variables": data.get('variables', {})
            }
        )
        
        # 카카오톡 알림톡 발송
        response = message_service.send(message)
        
        return jsonify({
            "message": "카카오톡 알림톡 발송 성공",
            "result": {
                "status": "success",
                "response": str(response)
            }
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/balance', methods=['GET'])
def get_balance():
    """잔액 조회 API"""
    try:
        response = message_service.get_balance()
        
        return jsonify({
            "message": "잔액 조회 성공",
            "balance": {
                "response": str(response)
            }
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """헬스 체크"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001) 