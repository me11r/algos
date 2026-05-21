# left (0), right (1), big ones eat small ones when they meet

sizes = [1, 10, 9, 55, 99, 1]
directions = [0, 1, 1, 1, 0, 1]

print("init:")
print(f"sizes: {sizes}")
print(f"directions: {directions}")
print()

step = 0
while True:
    step += 1
    print(f"step {step}:")
    
    # create list to mark which fish survive this step
    survived = [True] * len(sizes)
    
    # check each pair of neighbors
    for i in range(len(sizes) - 1):
        # if both fish are still alive
        if survived[i] and survived[i + 1]:
            # if left fish goes right (1) and right fish goes left (0)
            if directions[i] == 1 and directions[i + 1] == 0:
                # they meet, the bigger one eats the smaller
                if sizes[i] > sizes[i + 1]:
                    print(f"  fish {i} (size {sizes[i]}) eats fish {i+1} (size {sizes[i+1]})")
                    survived[i + 1] = False
                else:
                    print(f"  fish {i+1} (size {sizes[i+1]}) eats fish {i} (size {sizes[i]})")
                    survived[i] = False
    
    # create new arrays with only survivors
    new_sizes = []
    new_directions = []
    for i in range(len(sizes)):
        if survived[i]:
            new_sizes.append(sizes[i])
            new_directions.append(directions[i])
    
    sizes = new_sizes
    directions = new_directions
    
    print(f"after step: sizes={sizes}, directions={directions}")
    print()
    
    # if no one was eaten, we're done
    if len(survived) == len(new_sizes):
        break

print(f"final:")
print(f"sizes:      {sizes}")
print(f"directions: {directions}")
