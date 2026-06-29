from agent import Agent

agent = Agent()

print("=" * 40)
print("🤖 AI Notes Agent Started")
print("=" * 40)

while True:

    user = input("\nYou : ")

    if user.lower() == "exit":
        print("Good Bye 👋")
        break

    answer = agent.run(user)

    print("\nAgent :")
    print(answer)