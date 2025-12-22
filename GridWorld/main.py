from environment.gridworld import GridWorld

def main():
    world = GridWorld(4, (2,2), (0,0))

    print(world.grid)

if __name__ == "__main__":
    main()
