import requests

def get_rate(from_cur, to_cur):
    url = "https://api.frankfurter.dev/v1/latest"
    params = {"from": from_cur, "to": to_cur}
    response = requests.get(url, params=params, timeout=10)
    if response.status_code != 200:
        return None
    data = response.json()
    return data['rates'][to_cur]

def convert(amount, rate):
    conv_amount = amount*rate
    return conv_amount

def main():
    while True:
        amount_text = input("Amount (or q to quit): ")
        if amount_text.lower() == "q":
            break
        try:
            amount = float(amount_text)
        except ValueError:
            print("Please type a number, like 50 or 12.5")
            continue
        from_cur = input("From: ").upper()
        to_cur = input("To: ").upper()
        rate = get_rate(from_cur, to_cur)
        if rate is None:
            print("Unknown currency. Try codes like USD, IDR, JPY, EUR.")
            print()
            continue
        conv_amount = convert(amount, rate)
        print(f"{amount} {from_cur} = {conv_amount:,.2f} {to_cur}")
        print(f"Exchange rate: 1 {from_cur} = {rate} {to_cur}")
        print()
    print("Bye! 👋")
    
main()