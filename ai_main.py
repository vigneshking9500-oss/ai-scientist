from brain import think

print("AI Scientist ready Bro!")
while True:
    text = input("Neenga: ")
    if text.lower() == "exit":
        print("AI: Seri Bro, apram paakalaam.")
        break
    print("AI:", think(text))