# Efficient Bin Packing using Approximation Algorithm
# First Fit Decreasing (FFD)

def bin_packing(items, bin_capacity):
    # Sort items in decreasing order
    items.sort(reverse=True)

    bins = []

    # Place each item into the first bin where it fits
    for item in items:
        placed = False

        for i in range(len(bins)):
            if bins[i] + item <= bin_capacity:
                bins[i] += item
                placed = True
                break

        # If item doesn't fit in any existing bin,
        # create a new bin
        if not placed:
            bins.append(item)

    return bins


# Input
items = [4, 8, 1, 4, 2, 1]
bin_capacity = 10

# Apply First Fit Decreasing
bins = bin_packing(items, bin_capacity)

# Output
print("Items:", items)
print("Bin Capacity:", bin_capacity)
print("Number of Bins Used:", len(bins))

for i, total in enumerate(bins, start=1):
    print("Bin", i, ":", total)
