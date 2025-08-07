#!/usr/bin/env python3
"""
SOLAPI Flask 서버 테스트 스크립트
"""

import requests
import json

BASE_URL = "http://localhost:5001"

def test_home():
    """홈페이지 테스트"""
    print("=== 홈페이지 테스트 ===")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Error: {e}")
    print()

def test_health():
    """헬스 체크 테스트"""
    print("=== 헬스 체크 테스트 ===")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Error: {e}")
    print()

def test_balance():
    """잔액 조회 테스트"""
    print("=== 잔액 조회 테스트 ===")
    try:
        response = requests.get(f"{BASE_URL}/balance")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Error: {e}")
    print()

def test_sms():
    """SMS 발송 테스트"""
    print("=== SMS 발송 테스트 ===")
    
    # 테스트 데이터 (실제 사용 시 수정 필요)
    sms_data = {
        "to": "01012345678",  # 수신번호 (실제 번호로 변경)
        "from": "발신번호",    # 발신번호 (SOLAPI에 등록된 번호로 변경)
        "text": "안녕하세요! SOLAPI Flask 서버에서 보낸 SMS 테스트입니다."
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/send-sms",
            headers={"Content-Type": "application/json"},
            json=sms_data
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Error: {e}")
    print()

def test_kakao_alimtalk():
    """카카오톡 알림톡 발송 테스트"""
    print("=== 카카오톡 알림톡 발송 테스트 ===")
    
    # 테스트 데이터 (실제 사용 시 수정 필요)
    alimtalk_data = {
        "to": "01012345678",  # 수신번호 (실제 번호로 변경)
        "template_id": "템플릿ID",  # SOLAPI에 등록된 템플릿 ID로 변경
        "variables": {
            "name": "홍길동",
            "company": "테스트회사",
            "date": "2024-01-01"
        }
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/send-kakao-alimtalk",
            headers={"Content-Type": "application/json"},
            json=alimtalk_data
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Error: {e}")
    print()

def test_invalid_request():
    """잘못된 요청 테스트"""
    print("=== 잘못된 요청 테스트 ===")
    
    # 필수 필드가 누락된 SMS 요청
    invalid_sms_data = {
        "to": "01012345678"
        # "from"과 "text" 필드 누락
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/send-sms",
            headers={"Content-Type": "application/json"},
            json=invalid_sms_data
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except Exception as e:
        print(f"Error: {e}")
    print()

def main():
    """메인 테스트 함수"""
    print("SOLAPI Flask 서버 테스트 시작\n")
    
    # 기본 테스트
    test_home()
    test_health()
    test_balance()
    
    # SMS 테스트 (실제 API 키가 설정된 경우에만 실행)
    print("SMS 테스트를 실행하시겠습니까? (y/n): ", end="")
    if input().lower() == 'y':
        test_sms()
    
    # 카카오톡 알림톡 테스트 (실제 API 키가 설정된 경우에만 실행)
    print("카카오톡 알림톡 테스트를 실행하시겠습니까? (y/n): ", end="")
    if input().lower() == 'y':
        test_kakao_alimtalk()
    
    # 에러 테스트
    test_invalid_request()
    
    print("테스트 완료!")

if __name__ == "__main__":
    main() 