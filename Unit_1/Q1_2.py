# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 1
# Question: 1.2

import re

text = input("Enter paragraph: ")
password = input("Enter password: ")

words = re.findall(r"\b\w+\b", text)

print("Word count:", len(words))
print("Sentence count:", len(re.findall(r"[.!?]", text)))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", text.count(" "))

pal = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]

print("Palindrome words:", pal)
print("Reversed words:", [w[::-1] for w in words])

print("Masked preview:",
      re.sub(r"(\d{2})\d+(\d{2})", r"\1****\2", text))

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]

print("\nPassword Rules:")
for r in rules:
    print("PASS" if r else "FAIL")

print("Strength Score:", sum(rules), "/5")