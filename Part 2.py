import turtle
import random
import time
book_and_chapters = [
   "Genesis:50",
    "Exodus:40",
    "Leviticus:27",
    "Numbers:36",
    "Deuteronomy:34",
    "Joshua:24",
    "Judges:21",
    "Ruth:4",
    "1 Samuel:31",
    "2 Samuel:24",
    "1 Kings:22",
    "2 Kings:25",
    "1 Chronicles:29",
    "2 Chronicles:36",
    "Ezra:10",
    "Nehemiah:13",
    "Esther:10",
    "Job:42",
    "Psalms:150",
    "Provebs:31",
    "Ecclesiastes:12",
    "Song of Solomon:8",
    "Isaiah:66",
    "Jeremiah:52",
    "Lamentations:5",
    "Ezekiel:48",
    "Daniel:12",
    "Hosea:14",
    "Joel:3",
    "Amos:9",
    "Obadiah:1",
    "Jonah:4",
    "Micah:7",
    "Nahum:3",
    "Habakkuk:3",
    "Zepaniah:3",
    "Haggai:2",
    "Zechariah:14",
    "Malachi:4",
    "Matthew:28",
    "Mark:16",
    "Luke:24",
    "John:21",
    "Act:28",
    "Romans:16",
    "1 Corintians:16",
    "2 Corintians:13",
    "Galatians:6",
    "Epesians:6",
    "Pilippians:4",
    "Colossians:4",
    "1 Thessalonians:5",
    "2 Thessalonians:3",
    "1 Timothy:",
    "2 Timothy:4",
    "Titus:3",
    "Philemon:1",
    "Hebrews:13",
    "James:5",
    "1 Peter:5",
    "2 Peter:3",
    "1 John:5",
    "2 John:1",
    "3 John:1",
    "Revelation:22"
]
def wrote(words,turtle):
       turtle.write(words ,font=("Times New Roman",60, "normal"),align = 'center')
def setup_turtle(x,y,turtled):
    turtled = turtle.Turtle()
    turtled.penup()
    turtled.speed(0)
    turtled.hideturtle()
    turtled.goto(x,y)
    return turtled
screen = turtle.Screen()
screen.setup(297,210)
question = setup_turtle(0,0,"question")
book = setup_turtle(21,-100,"book")
score = setup_turtle(455,222,"score")
l = setup_turtle(-470,200,"l")
answer = setup_turtle(0,-20,"answer")
t = setup_turtle(0,0,"t")
name = input("What is Your Name: ")
print("Hello", name, "This is a quiz to help you learn the nubmer of chapters in different books of the bible.")
print("A book of the bible will appear on the screen and you just type in your guess. You only can make three mistakes though. Good luck!")
def o(x,y):
  print(x)
  print(y)
screen.onscreenclick(o)
screen.listen()

#t.hideturtle()
lives = 3
scored = 0



while True:
    wrote("Lives: "+str(lives) , l)
    wrote("Score:" + str(scored), score)
 

    book.clear()
    answer.clear()
    if lives < 1:
        wrote("Game Over", book)
        break
 
    book.clear()
    random_numb = random.randint(0,65)
    random_book = book_and_chapters[random_numb]
    random_book_split = random_book.split(":")
    thing = random_book_split[0]
    wrote("How many chapters are in?",question)
    book.penup()
    wrote(thing,book)
    user = input("")
    if user == random_book_split[1]:
       scored +=1
       book.clear()
       question.clear()
       wrote("Correct", answer)
       score.clear()
       wrote("Score:" + str(scored), score)
       screen.delay(50)
    else:
        lives -= 1
        book.clear()
        question.clear()
        wrote("Incorrect", answer)
        l.clear()
        wrote("Lives: "+str(lives) , l)
        screen.delay(50)
    

        
        



turtle.done()