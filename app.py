from langchain_core.messages import HumanMessage

from graph import graph
from logger import logger


def extract_text(message) -> str:
    """
    Extract readable text from an AIMessage.
    Supports both string and structured content blocks.
    """
    content = message.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                text_parts.append(block.get("text", ""))

        return "\n".join(text_parts)

    return str(content)


def main() -> None:
    logger.info("Weather AI Assistant started.")

    config = {
        "configurable": {
            "thread_id": "user_1"
        }
    }

    print("=" * 60)
    print("🌤️  AI Weather Assistant")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit"}:
            print("\nGoodbye!")
            logger.info("Application closed.")
            break

        try:

            response = graph.invoke(
                {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                },
                config=config
            )

            final_message = response["messages"][-1]

            print("\nAssistant:")
            print(extract_text(final_message))

        except KeyboardInterrupt:
            print("\n\nInterrupted by user.")
            logger.info("Application interrupted.")
            break

        except Exception:
            logger.exception("Unexpected application error.")
            print("\nSomething went wrong. Please try again.")


if __name__ == "__main__":
    main()