reminders = set()
for _ in range(10):
    reminders.add(int(input())%42)
print(len(reminders))