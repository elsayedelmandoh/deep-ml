"""The Minion Game
HackerRank - python track
"""

def minion_game(s):
    player_1 = "Kevin"
    player_2 = "Stuart"
    kevin_score = 0
    stuart_score = 0
    ln_s = len(s)
    for i in range(len(s)):
        if s[i] in "AEIOU":
            kevin_score += ln_s - i
        else:
            stuart_score +=ln_s - i
    
    if kevin_score > stuart_score:
        print(f"{player_1} {kevin_score}")
    elif stuart_score > kevin_score:
        print(f"{player_2} {stuart_score}")
    elif stuart_score == kevin_score:
        print("Draw")
    else:
        print("Draw")
        
