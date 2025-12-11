import db
import logic

def main():
    print("Welcome to ChatBot!")
    db.createTables()

    while True:
        userQuestion = input("Type your question: ").strip()

        if userQuestion.lower() == "exit":
            print("Bye!")
            break

        status, answerText, answerID, questionID = logic.processUserQuestion(userQuestion)
        
        if status == "known":
            print(f"\nОтвет: {answerText}\n")

            ratingInput = input("Rate the answer from 1 to 5: ").strip()
            rating = int(ratingInput)
            logic.rateAnswer(answerID, rating)

            alternative = input("How would you answer? (Enter to skip): ").strip()
            if alternative:
                logic.saveAlternativeAnswer(questionID, alternative)

        else:
            print("I don't know this question yet.")
            correctAnswer = input("How should I answer next time? ").strip()
            ratingInput = input("Rate your answer from 1 to 5: ").strip()
            rating = int(ratingInput)

            logic.saveNewAnswer(questionID, correctAnswer, rating)


if __name__ == "__main__":
    main()
