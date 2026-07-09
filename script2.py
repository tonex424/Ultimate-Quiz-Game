print("welcome to the ultimate quiz🥳🎉!".title())
name = input("enter your name🙂: ")
print("welcome😄 " + name)
score = 0
while True:
    question_1 = input("who is the fastest man on the planet🤔🏃? ( usain bolt or ishowspeed)? :")
    if question_1 == "usain bolt":
        print("correct👍".capitalize())

        score += 1
        print("score: " + str(score))
        break
    else:
        print("wrong!, try again".title())
        print("score: 0".capitalize())

while True:
    question_2 = input("which animal is more loyal to humans🤔🐕🐈 ( dogs or cats )? :")
    if question_2 == "dogs":
        print("correct🐕".capitalize())
        score += 1
        print("score: " + str(score))
        break
    else:
        print("wrong!, try again".title())
        print("score: 1".capitalize())

while True:
    question_3 = input("who has more subscribers on youtube🤔? ( leomessi or hxsain ) : ")
    if question_3 == "hxsain":
        print("correct📱".capitalize())
        score += 1
        print("score: " + str(score))
        break
    else:
        print("wrong!, try again".title())

while True:
    question_4 = input("which country is the most populous🤔🏙️? ( china or india ) : ")
    if question_4 == "india":
        print("correct🗿".capitalize())
        score += 1
        print("score: " + str(score))
        break
    else:
        print("wrong!, try again".title())

while True:
    question_5 = input("which metal is more ductile 🤔🪙🥈( property of being drawn into wires ) ( gold or silver ) : ")
    if question_5 == "gold":
        print("correct🪙".capitalize())
        print("achievement unlocked! 5 points milestone reached🥳🎉🎉🎉!".title())
        score += 1
        print("score: " + str(score))
        break
    else:
        print("wrong!, try again".title())








