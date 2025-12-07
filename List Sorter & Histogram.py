import random as rd
# We generate a test list with j elements
j=50
test_list=[]
for i in range(j):
    test_list.append(rd.randint(0,100))


# Sorting algorythm (extremely inneficient btw), to order the list in ascending/descending order
def list_sorter(list, ascending = True):
    i=0
    iteration_counter = 0
    while i != len(list)-1:
        if list[i]>list[i+1] and ascending==True:
            list[i], list[i+1] = list[i+1], list[i]
            i = 0
        elif list[i]<list[i+1] and ascending==False:
            list[i], list[i+1] = list[i+1], list[i]
            i = 0
        else:
            i += 1
        iteration_counter += 1

# Sorting algorythm to split a list into multiple smaller lists
def histogram_sorter(list):
    histogram_step=45                                   # Step between two lists (if histogram_step = 10, the list will be ordered this way : [[0, 7, 10],[11,15,18],[20,29]...] ) 

    bars_needed = (max(list) // histogram_step) + 1         
    histogram=[[] for j in range(bars_needed)]          # Where we store our values

    bar_number=0
    
    for i in range(len(list)):
        while list[i]> (bar_number+1)*histogram_step:
            bar_number+=1
        histogram[bar_number].append(list[i])
        bar_number=0

    print("Histogram values :", histogram)
    return(histogram)

test_list = histogram_sorter(test_list)





