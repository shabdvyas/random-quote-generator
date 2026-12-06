"""Random Quote Generator — by Shabd Vyas."""
import random

QUOTES = [
    ("The best way to predict the future is to invent it.", "Alan Kay"),
    ("Code is like humor. When you have to explain it, it is bad.", "Cory House"),
    ("First, solve the problem. Then, write the code.", "John Johnson"),
    ("Simplicity is the soul of efficiency.", "Austin Freeman"),
    ("Make it work, make it right, make it fast.", "Kent Beck"),
    ("Dream big, work hard, stay focused.", "Unknown"),
]

if __name__ == "__main__":
    quote, author = random.choice(QUOTES)
    print(f'"{quote}" — {author}')
