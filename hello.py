#Maryjane Owen - Data Scientist
print("Hello, I am a Data Scientist")
#A Simple fraud detection logic
transactions = [5000,12000,980,450000,3200]
total = sum(transactions)
print(f"Total transaction value: {total}")
#Flag suspicious transactions
for amount in transactions:
    if amount > 100000:
        print(f"Suspicious transaction flagged: {amount}")
