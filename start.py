import requests

base_currency = input("기준 통화: ").strip().upper()
target_currency = input("변환할 통화: ").strip().upper()

try:
    response = requests.get(f"https://open.er-api.com/v6/latest/{base_currency}", timeout=5)
    if response.status_code == 200:
        data = response.json()
        try:
            rate = data["rates"][target_currency]
            print(f"1 {base_currency} = {rate} {target_currency}")
            try:
                amount = float(input("금액을 입력하세요:"))
            except ValueError:
                print("숫자를 입력하세요.")
            else:
                display_currency = amount * rate
                print(f"{amount} {base_currency} = {display_currency:.2f} {target_currency}")
        except KeyError:
            print("변환할 화폐를 올바르게 입력하세요.")
    elif response.status_code == 404:
        print("올바른 기준 화폐를 입력하세요.")
    else:
        print(f"요청 실패. 오류 코드: {response.status_code}")
except requests.exceptions.RequestException:
    print("네트워크 또는 API 요청 에러 발생.")