import sqlite3

def getConnectionToDB():
    connection = sqlite3.connect("chatbot.db")
    cursor = connection.cursor()
    return connection, cursor


def createTables():
    connection, cursor = getConnectionToDB()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id INTEGER,
            text TEXT,
            rating INTEGER DEFAULT 1,
            FOREIGN KEY(question_id) REFERENCES Questions(id)
        );
    """)

    connection.commit()
    connection.close()


def getQuestionByText(text):
    connection, cursor = getConnectionToDB()
    cursor.execute("SELECT id FROM Questions WHERE text = ?", (text,))
    row = cursor.fetchone()
    connection.close()

    if row:
        return row[0]
    return None


def createQuestion(text):
    connection, cursor = getConnectionToDB()
    cursor.execute("INSERT INTO Questions (text) VALUES (?)", (text,))
    connection.commit()
    newID = cursor.lastrowid
    connection.close()
    return newID


def createAnswer(questionID, text, rating=1):
    connection, cursor = getConnectionToDB()
    cursor.execute(
        "INSERT INTO Answers (question_id, text, rating) VALUES (?, ?, ?)",
        (questionID, text, rating)
    )
    connection.commit()
    newID = cursor.lastrowid
    connection.close()
    return newID


def getBestAnswer(questionID):
    connection, cursor = getConnectionToDB()
    cursor.execute("""
        SELECT id, text, rating
        FROM Answers
        WHERE question_id = ?
        ORDER BY rating DESC
        LIMIT 1
    """, (questionID,))
    
    row = cursor.fetchone()
    connection.close()

    if row:
        return {"id": row[0], "text": row[1], "rating": row[2]}
    return None


def updateAnswerRating(answerID, delta):
    connection, cursor = getConnectionToDB()
    cursor.execute(
        "UPDATE Answers SET rating = rating + ? WHERE id = ?",
        (delta, answerID)
    )
    connection.commit()
    connection.close()
