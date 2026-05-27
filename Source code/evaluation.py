import pandas as pd
import matplotlib.pyplot as plt

from environment import Environment

from bfs import bfs
from dfs import dfs
from astar import astar
from genetic import genetic_algorithm


def evaluate_algorithms():

    env = Environment()

    results = []

    bfs_result = bfs(env)

    results.append({
        "Algorithm": "BFS",
        "Path Length": bfs_result["path_length"],
        "Execution Time": bfs_result["execution_time"],
        "Nodes Expanded": bfs_result["nodes_expanded"]
    })

    dfs_result = dfs(env)

    results.append({
        "Algorithm": "DFS",
        "Path Length": dfs_result["path_length"],
        "Execution Time": dfs_result["execution_time"],
        "Nodes Expanded": dfs_result["nodes_expanded"]
    })

    astar_result = astar(env)

    results.append({
        "Algorithm": "A*",
        "Path Length": astar_result["path_length"],
        "Execution Time": astar_result["execution_time"],
        "Nodes Expanded": astar_result["nodes_expanded"]
    })

    ga_result = genetic_algorithm(env)

    results.append({
        "Algorithm": "Genetic",
        "Path Length": len(ga_result["path"]),
        "Execution Time": ga_result["execution_time"],
        "Nodes Expanded": "N/A"
    })

    df = pd.DataFrame(results)

    print(df)

    return df, ga_result["fitness_history"]


def plot_results(df, fitness_history):

    plt.figure(figsize=(10, 5))

    plt.bar(
        df["Algorithm"],
        df["Execution Time"]
    )

    plt.title("Execution Time Comparison")
    plt.ylabel("Time (seconds)")

    plt.show()

    plt.figure(figsize=(10, 5))

    nodes = []

    for value in df["Nodes Expanded"]:

        if value == "N/A":
            nodes.append(0)
        else:
            nodes.append(value)

    plt.bar(
        df["Algorithm"],
        nodes
    )

    plt.title("Nodes Expanded Comparison")
    plt.ylabel("Nodes")

    plt.show()

    plt.figure(figsize=(10, 5))

    plt.plot(fitness_history)

    plt.title("Genetic Algorithm Convergence")
    plt.xlabel("Generation")
    plt.ylabel("Best Fitness")

    plt.show()