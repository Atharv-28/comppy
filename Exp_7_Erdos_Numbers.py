from collections import defaultdict, deque


def compute_erdos(papers):
    graph = defaultdict(set)

    for authors in papers:
        for i in range(len(authors)):
            for j in range(i + 1, len(authors)):
                a = authors[i]
                b = authors[j]

                graph[a].add(b)
                graph[b].add(a)

    start = "Erdos, P."

    distance = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)

    return distance, graph


def main():
    print("Enter number of papers:")
    n = int(input())

    papers = []

    print("Enter each paper authors (comma + space separated):")

    for _ in range(n):
        line = input().strip()

        line = line.replace("Erdos, P.", "Erdos_P")

        authors = [a.strip().replace("Erdos_P", "Erdos, P.")
                   for a in line.split(", ")
                   if a.strip()]

        papers.append(authors)

    erdos_numbers, graph = compute_erdos(papers)

    all_authors = set(graph.keys())

    print("\nErdos Numbers:")

    for author in sorted(all_authors):
        if author in erdos_numbers:
            print(f"{author} : {erdos_numbers[author]}")
        else:
            print(f"{author} : infinity")


if __name__ == "__main__":
    main()
