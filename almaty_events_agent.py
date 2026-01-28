"""
Almaty Events Agent - Main entry point.

Usage:
    python almaty_events_agent.py

Or import directly:
    from agent import AlmatyEventsAgent
    agent = AlmatyEventsAgent()
    response = agent.chat("Куда сходить на выходных?")
"""

from dotenv import load_dotenv

load_dotenv()

from agent import AlmatyEventsAgent


def main():
    """Interactive demo of the agent."""
    agent = AlmatyEventsAgent()

    print("=" * 60)
    print("ALMATY EVENTS AGENT (LangChain + Jina)")
    print("=" * 60)
    print("\nФетчинг данных в реальном времени с sxodim.com!")
    print("Введите 'quit' для выхода.\n")

    examples = [
        "Что интересного сегодня?",
        "Куда сходить на выходных?",
        "Какие джазовые концерты есть?",
        "Расскажи про места в Алматы",
    ]

    print("Примеры вопросов:")
    for i, q in enumerate(examples, 1):
        print(f"  {i}. {q}")
    print()

    while True:
        user_input = input("Вы: ").strip()

        if user_input.lower() in ['quit', 'exit', 'q', 'выход']:
            print("До свидания!")
            break

        if not user_input:
            continue

        print("\nОбработка...")

        # Get tool calls and response
        tool_calls, response = agent.get_tool_calls(user_input)

        # Show tool calls
        for tc in tool_calls:
            print(f"  [Инструмент: {tc['name']}]")

        print(f"\nАссистент: {response}\n")


if __name__ == "__main__":
    main()
