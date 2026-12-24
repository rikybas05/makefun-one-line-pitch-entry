import os

LINE = "It reads the brief, writes the code, wins the bounty - you just wake up to the payout."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)




