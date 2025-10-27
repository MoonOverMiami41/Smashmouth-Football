class Player:
    def __init__(self, Person, playerPosition):
        self.Person = Person
        self.playerPosition = playerPosition

class NFLTeam:
    def __init__(self, teamName, Player):
        self.teamName = teamName
        self.Player = Player

    def printMe(self):
        return self.Person, self.playerPosition

Joe = Player("Joe Montana","Quarterback")
Barry = Player("Barry Sanders","Running Back")
Jerry = Player("Jerry Rice","Wide Receiver")
Graham = Player("Graham Gano","Kicker")

player1 = input("Please enter the first player's first name\n")
player2 = input("Please enter the second player's first name\n")
player3 = input("Please enter the third player's first name\n")
player4 = input("Please enter the fourth player's first name\n")

playerList = NFLTeam("Tampa Buccaneers", "Joe Montana")

footballPlayer1 = Player("Joe Montana", "Quarterback")
footballPlayer2 = Player("Barry Sanders", "Running Back")
footballPlayer3 = Player("Jerry Rice", "Wide Receiver")
footballPlayer4 = Player("Graham Gano", "Kicker")
print("┌──────────────────┐")
print("│", playerList.teamName, "│")
print("└──────────────────┘")
print(footballPlayer1.Person, ":",footballPlayer1.playerPosition)
print(footballPlayer2.Person, ":",footballPlayer2.playerPosition)
print(footballPlayer3.Person, ":",footballPlayer3.playerPosition)
print(footballPlayer4.Person, ":",footballPlayer4.playerPosition)