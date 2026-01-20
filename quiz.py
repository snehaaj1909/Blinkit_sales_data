import pymysql
import random

con = pymysql.connect(host="localhost", user="root",
                      password="Sneha@1909", database="quizdb")
print('success')
c = con.cursor()

def play_quiz():
    username = input("Enter your name: ")
    score = 0
    
    c.execute("SELECT * FROM questions ORDER BY RAND() LIMIT 5")
    questions = c.fetchall()
    
    for q in questions:
        print(f"\n{q[1]}")
        print(f"1. {q[2]}\n2. {q[3]}\n3. {q[4]}\n4. {q[5]}")
        try:
            ans = int(input("Your answer (1-4): "))
            if ans == q[6]:
                print("Correct!")
                score += 1
            else:
                options = [q[2], q[3], q[4], q[5]]
                print(f" Wrong! Correct answer: {options[q[6]-1]}")
        except ValueError:
            print("Invalid input! Skipping question.")
    
   
    c.execute(
        "INSERT INTO scores (username, score, date_taken) VALUES (%s, %s, NOW())",
        (username, score))
    con.commit()
    print("Your score has been saved!")

def show_leaderboard():
    print("\nLeaderboard:")
    c.execute("SELECT username, score, date_taken FROM scores ORDER BY score DESC LIMIT 5")
    results = c.fetchall()
    for row in results:
        print(f"{row[0]} - {row[1]} points on {row[2]}")

if __name__ == "__main__":
    while True:
        print("\n--- Quiz Menu ---")
        print("1. Play Quiz")
        print("2. Leaderboard")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            play_quiz()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Thankyou Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

            
			   



