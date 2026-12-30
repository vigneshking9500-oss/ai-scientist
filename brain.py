from actions import run_action

def think(text):
    answer = run_action(text)
    return answer if answer else "Puriyudhu Bro, indha action innum kathukala."