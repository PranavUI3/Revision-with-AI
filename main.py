from services.ingestion import build_database
from services.rag import ask, make_quiz

PLAYLIST_URL = (
    "https://youtube.com/playlist?list=PLW4OpyGE0RdY&si=OJBaKO08qcgIQaYG"
)

if __name__ == "__main__":

    print("Building playlist database...")

    build_database(PLAYLIST_URL)

    print("\nDatabase ready!")

    while True:

        print("\n1. Ask a question")
        print("2. Generate a quiz")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":

            question = input("Enter your question: ")

            print(ask(question))

        elif choice == "2":

            topic = input("Enter topic: ")

            print(make_quiz(topic))

        elif choice == "3":

            break