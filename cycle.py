text = input().lower()
char_count = {}

for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

most_common = sorted(char_count.items(), key=lambda x: x[1], reverse=True)[:3]

print("Количество каждого символа:")
for char, count in char_count.items():
    print(f"'{char}': {count}")

print("\n3 самых частых символа:")
for char, count in most_common:
    print(f"'{char}': {count}")