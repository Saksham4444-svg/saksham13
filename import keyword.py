invoice_no = 7
customer_name = "john doe"
amount = 199.90

print("==============================")
print("INVOICE".center(30))
print(f"Invoice No: INV-{str(invoice_no).rjust(5,"0")}".center(28))
print(f"customer:{customer_name.title()}".center(30))
print(f"Amount:${amount}".center(32))
print("==============================")