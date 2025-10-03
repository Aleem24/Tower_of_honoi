def tower_of_honoi(n, source, helper, target):

    if n == 1:
        print(f"Move disk {n} and {source} to {target}")
        return
    
    tower_of_honoi(n-1, source, target, helper)

    print(f"Move disk {n} and {source} to {target}")

    tower_of_honoi(n-1, helper, source, target)

tower_of_honoi(3, "A", "B", "C")
