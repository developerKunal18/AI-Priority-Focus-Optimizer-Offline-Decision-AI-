print("🧠 AI Priority & Focus Optimizer \n")

energy = int(input("Current energy level (1–5): "))
n = int(input("Number of tasks: "))

tasks = []

for i in range(n):
    print(f"\nTask {i+1}")
    name = input("Task name: ")
    importance = int(input("Importance (1–5): "))
    urgency = int(input("Urgency (1–5): "))
    effort = float(input("Estimated effort (hours): "))

    # Priority formula
    score = (importance * 0.4 + urgency * 0.4) * (energy / 5) / max(effort, 0.5)
    tasks.append((name, score))

tasks.sort(key=lambda x: x[1], reverse=True)

print("\n📊 PRIORITY RANKING")
for i, (name, score) in enumerate(tasks, 1):
    print(f"{i}. {name} → Priority Score: {score:.2f}")

print("\n🧭 AI Focus Advice")
if energy <= 2:
    print("• Focus on light or urgent tasks only")
elif energy >= 4:
    print("• Tackle high-impact tasks now")
else:
    print("• Mix moderate and important tasks")
