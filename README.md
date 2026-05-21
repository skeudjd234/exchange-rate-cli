# Exchange Rate CLI

ExchangeRate API를 사용해서 기준 통화와 변환할 통화를 입력받고, 금액을 환산해주는 파이썬 CLI 프로그램입니다. (연습용)

## 기능
- 기준 통화 입력
- 변환할 통화 입력
- 실시간 환율 조회
- 금액 입력 후 환산 결과 출력
- 잘못된 통화 처리
- 숫자가 아닌 금액 입력 처리
- 네트워크/API 요청 실패 예외 처리
- timeout 설정
- 환산 결과 소수점 2자리 출력

## 사용 기술
- Python
- requests

## 사용법

- 라이브러리 설치
```bat
pip install requests
```

- 실행
```bat
python start.py
```