def calculate_bill(bill_text):
    bill=bill_text.split('\n')
    subtotal=0
    tip=0
    voucher=0
    for line in bill:
        line=line.strip()
        if "TIP:" in line:
            line=line.split(":")[1]
            tip=float(line.replace("%","").strip())
        elif "VOUCHER:" in line:
            voucher=float(line.split("$")[1].replace("$","").strip())
        elif "#" and "$" in line:
            part=line.split()
            quantity=float(part[2])
            price=float(part[4].replace("$","").strip())
            subtotal+=quantity*price
    final_price=(subtotal-voucher)*(1+tip/100)
    return  (f"${final_price:.2f}")
bill1 = """Burger # 2 @ $12.50
Fries # 2 @ $4.00
TIP: 15%
VOUCHER: $5.00"""
print(calculate_bill(bill1))

bill2 = """Steak # 1 @ $30.00
Wine # 1 @ $10.00
TIP: 20%"""
print(calculate_bill(bill2))

bill3 = """Pizza # 1 @ $18.00
Soda # 2 @ $2.50
VOUCHER: $3.00
TIP: 0%"""
print(calculate_bill(bill3))