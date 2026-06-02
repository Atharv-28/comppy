from collections import defaultdict


def process_contest(logs):
    teams = {}

    for team, prob, time, result in logs:

        if team not in teams:
            teams[team] = {
                "solved": set(),
                "penalty": defaultdict(int),
                "wrong": defaultdict(int)
            }

        data = teams[team]

        if prob in data["solved"]:
            continue

        if result == "C":
            data["solved"].add(prob)
            data["penalty"][prob] = time + data["wrong"][prob] * 20

        elif result == "I":
            data["wrong"][prob] += 1

    scoreboard = []

    for team in teams:
        solved_count = len(teams[team]["solved"])
        penalty_time = sum(teams[team]["penalty"].values())
        scoreboard.append((-solved_count, penalty_time, team))

    scoreboard.sort()
    return scoreboard


def main():
    print("Enter submissions (team problem time result). Type END to stop:")

    logs = []

    while True:
        line = input().strip()

        if line == "END":
            break

        parts = line.split()

        team = int(parts[0])
        problem = int(parts[1])
        time = int(parts[2])
        result = parts[3]

        logs.append((team, problem, time, result))

    result = process_contest(logs)

    print("\nFinal Ranking:")

    rank = 1

    for solved, penalty, team in result:
        print(f"{rank}. Team {team} | Solved: {-solved} | Penalty: {penalty}")
        rank += 1


if __name__ == "__main__":
    main()
