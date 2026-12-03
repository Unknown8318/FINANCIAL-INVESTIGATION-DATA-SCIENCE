"""Offline classroom simulator. Threshold is not a reporting rule."""
amounts = [1200, 300, 5000, 200, 7300]
while True:
    try:
        threshold = int(input("Review threshold in whole USD: "))
        if threshold < 0:
            raise ValueError("Use nonnegative amount")
        break
    except ValueError:
        print("Enter a nonnegative whole number.")
flagged = [a for a in amounts if a >= threshold]
print(f"Flagged {len(flagged)}/{len(amounts)}; volume ${sum(flagged):,}")
print(f"Count rate: {len(flagged)/len(amounts):.2%}; volume rate: {sum(flagged)/sum(amounts):.2%}")
