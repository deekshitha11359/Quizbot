fruits=["apple","banana","cherry"]
print(fruits)
print(fruits[0])
print(fruits[1])
fruits.append("orange")
print(fruits)
print("Number of fruits:",len(fruits))

questions = ["What is 2+2?","what colour is the sky?"]
for q in questions:
    answer = input(q+" ")
    print("You said:", answer)

capital = {"France":"paris","Japan":"Tokyo"}
print(capital["France"])
print(capital["Japan"])
q1={"question":"what is 2+2?","answer":"4"}
print(q1["question"])
print("correct answer is:",q1["answer"])

questions = [
     {"question":"what is 2+2?","answer":"4"},
     {"question":"capital of japan?","answer":"tokyo"},
     {"question":"how many days ina week?","answer":"7"},
 ]    
print("first question:",questions[0]["question"])
print("it's answer is:",questions[0]["answer"]) 
score = 0
for item in questions:
    user_answer = input(item["question"] + " ")
    if user_answer == item["answer"]:
        print("correct!")
        score = score+1
    else:
        print("wrong, the answer was",item["answer"])
print("quiz over! you scored", score,"out of",len(questions)) 
if score == len(questions):
    print("perfect score! amazing!")
elif score >= len (questions)/2:
    print("good job!")
else:
    print("keep practising - you will get there!")     
file=open("scores.txt","w")
file.write("Sam scored 3\n")
file.close()
print("Saved!")

file = open("scores.txt", "a")
file.write("A new score line\n")
file.close()
player = input("what is your name?")
file = open("scores.txt","a")
file.write(player + "scored" + str(score) + "\n")
file.close()
print("your score was saved!")

quiz_bank = {
    "Maths":[
        {"question": "2+2?","answer": "4"},
        {"question": "10-3?","answer": "7"},
    ],
    "geography":[
        {"question": "capital of japan?", "answer": "Tokyo"}
    ]
}
print("categories available:")
for name in quiz_bank:
    print("-",name)
    
    
