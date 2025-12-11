import db

def processUserQuestion(userQuestion: str):
    questionID = db.getQuestionByText(userQuestion)

    if questionID is not None:
        bestAnswer = db.getBestAnswer(questionID)
        
        if bestAnswer is not None:
            return (
                "known",
                bestAnswer["text"],
                bestAnswer["id"],
                questionID
            )
        else:
            return ("unknown", None, None, questionID)

    else:
        newQuestionID = db.createQuestion(userQuestion)
        return ("unknown", None, None, newQuestionID)


def saveNewAnswer(questionID: int, answerText: str, rating: int):
    return db.createAnswer(questionID, answerText, rating)


def rateAnswer(answerID: int, rating: int):
    db.updateAnswerRating(answerID, rating)


def saveAlternativeAnswer(questionID: int, answerText: str):
    if answerText.strip() == "":
        return None
    return db.createAnswer(questionID, answerText)
