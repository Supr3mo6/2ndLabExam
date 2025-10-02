def remove_common_letters(name1, name2):
    list1 = list(name1)
    list2 = list(name2)

    for ch in name1[:]:
        if ch in list2:
            list1.remove(ch)
            list2.remove(ch)
    return "".join(list1), "".join(list2)

def flames_result(total):
    flames = ["Friendship", "Love", "Affection", "Marriage", "Enemy", "Sister"]
    index = 0
    while len(flames) > 1:
        index = (index + total - 1) % len(flames)
        flames.pop(index)
    return flames[0]

# Main Program
print("=== FLAMES GAME ===")
name1 = input("Enter your name: ").lower().replace(" ", "")
name2 = input("Enter your crush's name: ").lower().replace(" ", "")

remaining1, remaining2 = remove_common_letters(name1, name2)
count1 = len(remaining1)
count2 = len(remaining2)
total = count1 + count2

print("\n--- FLAMES RESULT ---")
print("Your name remaining   :", remaining1)
print("Crush name remaining  :", remaining2)
print("Count remaining [you] :", count1)
print("Count remaining [crush]:", count2)
print("Sum                   :", total)

if total == 0:
    print("Relationship          : Not Compatible")
else:
    result = flames_result(total)
    print("Relationship          :", result)
