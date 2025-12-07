def hanoi_recursive(n, source, destination, auxiliary, state, move_count):
    if n == 1:

        disk = state[source].pop()
        state[destination].append(disk)
        move_count[0] += 1
        print(f"Move disk {disk} from {source} to {destination}")
        print(f"Intermediate state: {state}")
        return
    
    hanoi_recursive(n - 1, source, auxiliary, destination, state, move_count)
    
    disk = state[source].pop()
    state[destination].append(disk)
    move_count[0] += 1
    print(f"Move disk {disk} from {source} to {destination}")
    print(f"Intermediate state: {state}")
    
    hanoi_recursive(n - 1, auxiliary, destination, source, state, move_count)


def solve_hanoi(n):

    if n <= 0:
        print("Error: Number of disks must be positive")
        return
    
    state = {
        'A': list(range(n, 0, -1)),  # [n, n-1, ..., 2, 1]
        'B': [],
        'C': []
    }
    
    move_count = [0]  # Use list to make it mutable across recursion
    
    print("=" * 60)
    print(f"TOWER OF HANOI - {n} DISK(S)")
    print("=" * 60)
    print(f"\nInitial state: {state}")
    print()
    
    hanoi_recursive(n, 'A', 'C', 'B', state, move_count)
    
    print(f"\nFinal state: {state}")
    print("=" * 60)
    print(f"Total moves: {move_count[0]}")
    print(f"Minimum moves required: {2**n - 1}")
    print("=" * 60)


def main():

    print("╔════════════════════════════════════════════════════════════╗")
    print("║              TOWER OF HANOI PUZZLE SOLVER                  ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print()
    print("Rules:")
    print("1. Only one disk can be moved at a time")
    print("2. A disk can only be placed on a larger disk or empty rod")
    print("3. Goal: Move all disks from rod A to rod C using rod B")
    print()
    
    try:
        n = int(input("Enter the number of disks (n): "))
        
        if n <= 0:
            print("\nError: Number of disks must be a positive integer")
            return
        
        if n > 10:
            print(f"\nWarning: {n} disks will require {2**n - 1} moves!")
            confirm = input("This may take a while. Continue? (y/n): ")
            if confirm.lower() != 'y':
                print("Operation cancelled.")
                return
        
        print()
        solve_hanoi(n)
        
    except ValueError:
        print("\nError: Please enter a valid integer")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()