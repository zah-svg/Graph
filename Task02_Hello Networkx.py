import networkx as nx
import matplotlib.pyplot as plt

def main():
    while True:
        print("=== GRAF ===")
        print("1. Graf Sederhana/Simple Graph")
        print("2. Graf Ganda/Multigraph")
        print("3. Graf Semu/Pseudograph")
        print("4. Graf Berarah/Digraph")
        print("5. Graf Ganda Berarah/Multi Directed Graph")
        print("6. Keluar")
        command = input("Menu: ")

        match command:
            case "1":
                G1()
            case "2":
                G2()
            case "3":
                G3()
            case "4":
                G4()
            case "5":
                G5()
            case "6":
                exit()


def G1():
    # inisiasi graf G1
    G1 = nx.Graph()
    
    # menambahkan nodes
    nodes_G1 = ['a', 'b', 'c', 'd']
    G1.add_nodes_from(nodes_G1)
    
    print(G1)
    
    edges_G1 = [('a', 'b'), ('a', 'c'), ('a', 'd'), ('b', 'c'), ('c', 'd')]
    G1.add_edges_from(edges_G1)
    
    print(G1)
    
    # Menghitung dan menampilkan properti graf
    print("--- Analisis Graf G1 ---")
    print(f"Jumlah nodes: {G1.number_of_nodes()}")
    print(f"Jumlah edges: {G1.number_of_edges()}")
    print("Derajat setiap node:")
    for node in G1.nodes():
        print(f"  - Nodes '{node}': {G1.degree[node]}")
    
    # Memvisualisasikan graf
    plt.figure(figsize=(6, 6))
    pos = {'a': (0, 1), 'b': (1, 1), 'c': (1, 0), 'd': (0, 0)} # Posisi simpul agar rapi
    nx.draw(G1, pos=pos, with_labels=True, node_color='lightblue', font_weight='bold', font_size=12, node_size=700)
    plt.title("Visualisasi Graf Sederhana G1")
    plt.show()

def G2():
    # Membuat objek multigraf
    G2 = nx.MultiGraph()

    # Menambahkan simpul dan sisi
    G2.add_nodes_from(['a', 'b', 'c', 'd'])
    edges_g2 = [('a', 'b', 'e1'), ('b', 'c', 'e2'), ('a', 'c', 'e3'), ('c', 'd', 'e4'), ('c', 'd', 'e5'), ('a', 'd', 'e6'), ('a', 'd', 'e7')]

    #Masukkan edge ke graph
    for u, v, label in edges_g2:
        G2.add_edge(u, v, label=label)

    #Posisi Node
    pos = {'a' : (0, 0), 'b' : (-1, 1), 'c' : (0, 2), 'd' : (1, 1)}
    
    #Gambar & label node
    nx.draw_networkx_nodes(G2, pos, node_color='white', edgecolors='black', node_size=1000)
    nx.draw_networkx_labels(G2, pos, font_weight='bold')

    #Gambar edge dengan radius berbeda
    for i, (u, v, data) in enumerate(G2.edges(data=True)):
        rad = 0.2 * (i % 2) if (u, v) in [(e[0], e[1]) for e in edges_g2] else 0.0
        nx.draw_networkx_edges(G2, pos, edgelist=[(u, v)], connectionstyle=f"arc3, rad={rad}")

    #Tambahkan label edge
    edge_labels = {(u, v): data['label'] for u, v, data in G2.edges(data=True)}
    nx.draw_networkx_edge_labels(G2, pos, edge_labels=edge_labels)

    plt.title("Visualisasi Graf Ganda (G2)")
    plt.axis('off')
    plt.show()

    # Menghitung dan menampilkan properti graf
    print("--- Analisis Graf Ganda G2 ---")
    print(f"Jumlah simpul: {G2.number_of_nodes()}")
    print(f"Jumlah sisi: {G2.number_of_edges()}")
    print("Derajat setiap simpul:")
    for node in G2.nodes():
        print(f"  - Simpul '{node}': {G2.degree[node]}")

def G3():
    # Membuat objek graf semu (multigraf)
    G3 = nx.MultiGraph()

    # Menambahkan simpul-simpul
    G3.add_nodes_from(['a', 'b', 'c', 'd'])

    # Menambahkan sisi-sisi. Sisi ganda dan gelang bisa ditambahkan.
    edges_G3 = [('a', 'b', 'e1'), ('b', 'c', 'e2'), ('a', 'c', 'e3'), ('c', 'd', 'e4'), ('c', 'd', 'e5'), ('a', 'd', 'e6'), ('a', 'd', 'e7'), ('b', 'b', 'e8')]
    for u, v, k in edges_G3:
        G3.add_edge(u, v, key=k, label=k)

    # Posisi simpul
    pos = {'a' : (0, 0), 'b' : (-1, 1), 'c' : (0, 2), 'd' : (1, 1)}
    plt.figure(figsize=(6,6))

    #Node dan label node
    nx.draw_networkx_nodes(G3, pos, node_color='white', edgecolors='black', node_size=1100)
    nx.draw_networkx_labels(G3, pos, font_weight='bold')

    #Gambar edge dengan radius sesuai kebutuhan
    def draw_edge(u, v, rad=0.0):
        nx.draw_networkx_edges(G3, pos, edgelist=[(u, v)], connectionstyle=f"arc3, rad={rad}", width=2, edge_color='black')

    #Visualisasi Graf
    draw_edge('a', 'b', 0.0)
    draw_edge('b', 'c', 0.0)
    draw_edge('a', 'c', 0.0)
    draw_edge('c', 'd', 0.25)
    draw_edge('c', 'd', -0.25)
    draw_edge('a', 'd', 0.25)
    draw_edge('a', 'd', -0.25)
    draw_edge('b', 'b', 0.35)

    #Label edge 
    edge_labels = {(u, v, k): k for u, v, k in G3.edges(keys=True)}
    nx.draw_networkx_edge_labels(G3, pos, edge_labels=edge_labels, font_size=10, rotate=False)

    plt.title("Graf Semu (G3)")
    plt.axis('off')
    plt.tight_layout()
    plt.show()        

    # Menghitung dan menampilkan properti graf
    print("--- Analisis Graf Semu G3 ---")
    print(f"Jumlah simpul: {G3.number_of_nodes()}")
    print(f"Jumlah sisi: {G3.number_of_edges()}")
    print("Derajat setiap simpul:")
    for node in G3.nodes():
        print(f"  - Simpul '{node}': {G3.degree[node]}")

def G4():
    G4 = nx.DiGraph()
    G4.add_nodes_from(['a', 'b', 'c', 'd'])

    print(G4)

    edges_G4 = [('a', 'b'), ('b', 'c'), ('a', 'c'), ('d', 'c'), ('d', 'a')]
    G4.add_edges_from(edges_G4)
    print(G4)

    # Menghitung dan menampilkan properti graf
    print("--- Analisis Graf Berarah G4 ---")
    print(f"Jumlah nodes: {G4.number_of_nodes()}")
    print(f"Jumlah edges: {G4.number_of_edges()}")
    print("Derajat setiap node:")
    for node in G4.nodes():
        print(f"  - Nodes '{node}': {G4.degree[node]}")

    #Visualisasi graf
    plt.figure(figsize=(6, 6))
    pos = {'a' : (2,0), 'b' : (1, 1), 'c' : (2, 2), 'd' : (3, 1)}
    nx.draw(G4, pos=pos, with_labels=True, node_color='lightblue', font_size=12, node_size=700)
    plt.title("Graf Berarah G4")
    plt.show()

def G5():
    G5 = nx.DiGraph()
    G5.add_nodes_from(['a', 'b', 'c', 'd'])

    edges_G5 = [('a', 'b', 'e1'), ('b', 'c', 'e2'), ('a', 'c', 'e3'), ('d', 'c', 'e4'), ('d', 'c', 'e5'), ('a', 'd', 'e6'), ('d', 'a', 'e7'), ('b', 'b', 'e8')]
    for u, v, data in edges_G5:
        G5.add_edge(u, v, key=data, label=data)

    # Posisi simpul
    pos = {'a' : (0, 0), 'b' : (-1, 1), 'c' : (0, 2), 'd' : (1, 1)}
    plt.figure(figsize=(6,6))

    #Node dan label node
    nx.draw_networkx_nodes(G5, pos, node_color='white', edgecolors='black', node_size=1100)
    nx.draw_networkx_labels(G5, pos, font_weight='bold')

    #Gambar edge dengan radius sesuai kebutuhan
    def draw_edge(u, v, rad=0.0):
        nx.draw_networkx_edges(G5, pos, edgelist=[(u, v)], arrows=True, arrowsize=35, connectionstyle=f"arc3, rad={rad}", width=2, edge_color='black')

    #Visualisasi Graf
    draw_edge('a', 'b', 0.0)
    draw_edge('b', 'c', 0.0)
    draw_edge('a', 'c', 0.0)
    draw_edge('c', 'd', 0.25)
    draw_edge('c', 'd', -0.25)
    draw_edge('a', 'd', 0.25)
    draw_edge('a', 'd', -0.25)
    draw_edge('b', 'b', 0.35)

    #Label edge 
    edge_labels = {(u, v): data['label'] for u, v, data in G5.edges(data=True)}
    nx.draw_networkx_edge_labels(G5, pos, edge_labels=edge_labels, font_size=10, rotate=False)

    plt.title("Graf G5")
    plt.axis('off')
    plt.tight_layout()
    plt.show()        

    # Menghitung dan menampilkan properti graf
    print("--- Analisis Graf Ganda Berarah G5 ---")
    print(f"Jumlah simpul: {G5.number_of_nodes()}")
    print(f"Jumlah sisi: {G5.number_of_edges()}")
    print("Derajat setiap simpul:")
    for node in G5.nodes():
        print(f"  - Simpul '{node}': {G5.degree[node]}")



if __name__ == "__main__":
    main()
