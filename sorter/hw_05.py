import os
# Custom pseudorandom number generator with a random initial seed
class PRNG:
    def __init__(self, seed=None):
        # Use a truly random seed if no seed is provided
        if seed is None:
            seed = int.from_bytes(os.urandom(4), 'big')  # Generate a random 32-bit integer
        self.state = seed

    def randint(self, low, high):
        # Simple linear congruential generator (LCG)
        self.state = (1103515245 * self.state + 12345) % (2**31)
        return low + (self.state % (high - low + 1))

# Generate logistics dataset
def generate_logistics_dataset(num_warehouses=100, max_packages=1000, seed=None):
    """Generates a logistics dataset with a random or specified seed."""
    prng = PRNG(seed)  # Initialize PRNG with the seed or a random one
    data = []
    for i in range(1, num_warehouses + 1):
        warehouse_id = f"WH-{str(i).zfill(3)}"
        priority_level = prng.randint(1, 5)
        package_count = prng.randint(0, max_packages)
        data.append([warehouse_id, priority_level, package_count])
    return data

# Save dataset to a CSV file
def save_to_csv(data, file_name):
    """Saves the dataset to a CSV file."""
    with open(file_name, "w") as file:
        # Write the header
        file.write("Warehouse_ID,Priority_Level,Package_Count\n")
        # Write each row
        for row in data:
            file.write(",".join(map(str, row)) + "\n")


######### YOUR CODE GOES HERE ---  You shoud define here two_level_sorting and the 3 sorting functions

### Your three sorting functions should have global variable named as counter. So do not return it.
def two_level_sorting(which_func,input):
    #which=sorting method
    input=input.copy()
    try:
        # handles empty inputs
        if not input or input==[]:
            return input,0,0
        new_list=[]
        key_list=[]#sorted list of the grouped dicts keys
        grouped={}
        # list of the costs: first element is  priority second is  package count
        CostA=[]
        global counter
        counter = 0
        input1=which_func(input,1)#takes return of first step as seconds input
        CostA.append(counter)
        counter=0
        #makes an dictionary that has priorities as keys
        for item in input1:
            key = item[1]  # Group by priority (column 1)
            if key not in grouped:
                grouped[key] = []
                key_list.append(key)
            grouped[key].append(item)
        #sorts for each seperate priority group
        for i in key_list:
            if len(grouped[i]) <= 1:
                new_list += grouped[i]
            else:
                new_list+=which_func(grouped[i],2)
        CostA.append(counter)
        counter = 0
        return new_list,CostA[0],CostA[1]###returns sort list,priority count,packacge count


    except Exception as e:
        return input,0,0
def bubble_sort(input,sort_condition):
    global counter
    s=sort_condition
    bubble_list=input
    num = len(bubble_list) - 1
    for y in range(num):
        for i in range(num-y):
            #gathers non integer values to the top of the list
            counter += 1
            temp_num=bubble_list[i]
            if type(bubble_list[i][s])!=int:
                continue
            elif type(bubble_list[i+1][s])!=int:
                bubble_list[i] = bubble_list[i + 1]
                bubble_list[i + 1] = temp_num
            elif bubble_list[i][s]>bubble_list[i+1][s] :
                bubble_list[i] = bubble_list[i + 1]
                bubble_list[i+1] = temp_num
    return bubble_list
def merge_sort(input, sort_condition):
    ###sort_condition is for determining whether we are checking package count or priority
    global counter
    s = sort_condition
    if len(input) <= 1:
        return input
    merge_list = input
    num = len(merge_list)
    main_list = []
    x = 0
    y = 0
    right= merge_sort(merge_list[num // 2:], s)
    left= merge_sort(merge_list[:num // 2], s)

    while x < len(right) and y < len(left):
        # gathers non integer edge cases  to the top of the list
        if type(left[y][s])!=int:
            main_list.append(left[y])
            y += 1
        elif type(right[x][s])!=int:
            main_list.append(right[x])
            x += 1
        elif right[x][s]<left[y][s] :
            counter += 1
            main_list.append(right[x])
            x += 1
        else :
            main_list.append(left[y])
            y += 1
    main_list.extend(left[y:])
    main_list.extend(right[x:])
    return main_list
def quick_sort(input,sort_condition):
    global counter
    if len(input) <= 1:
        return input
    counter+=1
    s=sort_condition
    #locates the pivot
    pivot=input[len(input)//2]
    main_list=input
    bigger=[]
    smaller=[]
    equal=[]
    nonint=[]

    for i in main_list:
        #error handling for non integer
        if type(i[s]) != int:
            nonint.append(i)
        elif  i[s] < pivot[s]:
            smaller.append(i)
        elif i[s]==pivot[s]:
            equal.append(i)
        else:
            bigger.append(i)
    return nonint+quick_sort(smaller, s) + equal + quick_sort(bigger, s)
#########

def write_output_file(
    bubble_sorted, merge_sorted, quick_sorted,
    bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
    bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
    merge_check, quick_check
):
    """Write sorted results and comparisons to the output file."""
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        file.write("=== Bubble Sorted Results ===\n")
        # file.write(bubble_sorted.to_string() + "\n\n")
        file.write("Warehouse_ID  Priority_Level  Package_Count\n")
        file.write("-" * 40 + "\n")
        for row in bubble_sorted:
            file.write(f"{row[0]:<12}  {row[1]:<14}  {row[2]:<13}\n")
        file.write("\n")
        file.write("=== Comparison Results ===\n")
        if merge_check:
            file.write("Merge and Bubble sorts are identical.\n")
        else:
            file.write("Merge and Bubble sorts differ.\n")
        
        if quick_check:
            file.write("Quick and Bubble sorts are identical.\n")
        else:
            file.write("Quick and Bubble sorts differ.\n")
        
        file.write("\n=== Sort Performance Metrics ===\n")
        file.write(f"Bubble priority sort iteration count: {bubble_sort_pl_iterations}\n")
        file.write(f"Merge priority sort n_of right array is smaller than left: {merge_sort_pl_counter}\n")
        file.write(f"Quick priority sort recursive step count: {quick_sort_pl_counter}\n\n")
        
        file.write(f"Bubble package count sort iteration count: {bubble_sort_pc_iterations}\n")
        file.write(f"Merge package count n_of right array is smaller than left: {merge_sort_pc_counter}\n")
        file.write(f"Quick package count sort recursive step count: {quick_sort_pc_counter}\n")
    
    print(f"Results written to {OUTPUT_FILE}")
    
if __name__ == "__main__":
    # File paths and dataset size
    # Specify paths for input and output files
    INPUT_FILE = r"C:\Users\erdem\Desktop\PA5\RESULTS\input.txt"   # Path where the generated dataset will be saved
    OUTPUT_FILE = r"C:\Users\erdem\Desktop\PA5\RESULTS\output.txt"  # Path where the sorted results and metrics will be saved
    SIZE = 20  # Number of warehouses in the dataset

    # Generate the dataset
    dataset = generate_logistics_dataset(SIZE, max_packages=100)  # Generate a dataset with SIZE warehouses and max_packages packages
    
    # Save the generated dataset to the input file
    save_to_csv(dataset, INPUT_FILE)
    
    
    ###############################################################################################################
    # Perform sorting and counting operations
    # Sort using Bubble Sort and count iterations for Priority Level (_pl_) and Package Count (_pc_)
    bubble_sorted, bubble_sort_pl_iterations, bubble_sort_pc_iterations = two_level_sorting(bubble_sort, dataset)
    
    # Sort using Merge Sort and count recursive steps for Priority Level and Package Count
    merge_sorted, merge_sort_pl_counter, merge_sort_pc_counter = two_level_sorting(merge_sort, dataset)
    
    # Sort using Quick Sort and count recursive steps for Priority Level and Package Count
    quick_sorted, quick_sort_pl_counter, quick_sort_pc_counter = two_level_sorting(quick_sort, dataset)
    ###############################################################################################################
    
    
    # Comparisons
    # Check if Merge Sort results match Bubble Sort results
    merge_check = merge_sorted == bubble_sorted

    # Check if Quick Sort results match Bubble Sort results
    quick_check = quick_sorted == bubble_sorted

    # Write results and metrics to the output file
    write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
    )


   
