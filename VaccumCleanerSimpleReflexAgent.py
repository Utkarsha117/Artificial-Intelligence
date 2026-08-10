def getAction(state):
    position = state[0]
    rooms = state[1]

    if position == 'R' and rooms[1] == 1:
        return "SUCK"

    elif position == 'L' and rooms[0] == 1:
        return "SUCK"

    elif position == 'R' and rooms[1] == 0:
        return "MOVELEFT"

    elif position == 'L' and rooms[0] == 0:
        return "MOVERIGHT"


def updateState(state, action):

    position = state[0]
    rooms = state[1]

    if action == "SUCK":
        if position == 'R':
            rooms[1] = 0
        else:
            rooms[0] = 0

    elif action == "MOVELEFT":
        position = 'L'

    elif action == "MOVERIGHT":
        position = 'R'

    return [position, rooms]


def allClean(state):
    return state[1][0] == 0 and state[1][1] == 0


def run_vacuum(state):

    while not allClean(state):

        action = getAction(state)

        print("State:", state)
        print("Action:", action)

        state = updateState(state, action)

    print("State:", state)
    print("All rooms are clean!")


def main():

    # Start from Right room
    print("Starting from R")
    run_vacuum(['R', [1, 1]])

    print()

    # Start from Left room
    print("Starting from L")
    run_vacuum(['L', [1, 1]])


if __name__ == "__main__":
    main()