import random

def get_teams():
    team1 = input('enter your team ')
    team2 = input('enetr your friends team')
    return team1,team2

def match_score():
    score1 = random.randint(0,9)
    score2 = random.randint(0,9)
    return score1,score2


def show_result (team1,team2,score1,score2):
    print('match result')
    print(f'{team1}{score1} - {score2}  {team2} ')


    if score1 > score2:
        print(f'{team1} wins ')
    elif score2 > score1:
        print(f'{team2} wins')

    else:
        print('draw')


def main():
    team1,team2 = get_teams()
    score1,score2 = match_score()
    show_result (team1,team2,score1,score2)


main()

    