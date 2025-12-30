# Validating Credit Card Numbers
import re

n = int(input().strip())

pattern = re.compile(r'^(4|5|6)\d{3}(-?\d{4}){3}$')

for _ in range(n):
    card = input().strip()
    
    if not pattern.match(card):
        print("Invalid")
    else:
        digits = card.replace('-', '')
        if re.search(r'(\d)\1{3,}', digits):
            print("Invalid")
        else:
            print("Valid")
