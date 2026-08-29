from src.graph import leave_graph


def main():
    print("Leave RAG Assistant")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        result = leave_graph.invoke({
            "question": question
        })

        print("\nAssistant:", result["answer"])


if __name__ == "__main__":
    main()