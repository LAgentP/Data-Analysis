import random as rd
import tkinter as tk

# We generate a test list with j elements
list_size = 100
test_list = [rd.randint(0,100) for i in range (list_size)]


# Sorting algorythm (extremely inneficient btw), to order the list in ascending/descending order
def list_sorter(list, ascending = True):
    i=0
    iteration_counter = 0
    while i != len(list)-1:
        if i<0:
            i=0

        if list[i]>list[i+1] and ascending==True:
            list[i], list[i+1] = list[i+1], list[i]
            i -= 1
        elif list[i]<list[i+1] and ascending==False:
            list[i], list[i+1] = list[i+1], list[i]
            i -= 1
        else:
            i += 1
        iteration_counter += 1
    return iteration_counter

# Sorting algorythm to split a list into multiple smaller lists
def histogram_sorter(list):
    histogram_step=5                                   # Step between two lists (if histogram_step = 10, the list will be ordered this way : [[0, 7, 10],[11,15,18],[20,29]...] ) 

    histogram_sorter.bars_needed = (max(list) // histogram_step) + 1         
    histogram=[[] for j in range(histogram_sorter.bars_needed)]          # Where we store our values

    bar_number=0
    
    for i in range(len(list)):
        while list[i]>= (bar_number+1)*histogram_step:
            bar_number+=1
        histogram[bar_number].append(list[i])
        bar_number=0

    histogram_sorter.histogram_length={}
    for i in range(len(histogram)):
        histogram_sorter.histogram_length[i]=len(histogram[i])

    print("Histogram values :", histogram)
    print("The step between each bar is", histogram_step)
    print("length of each bar", histogram_sorter.histogram_length)

def histogram_maker(list):
    
    histogram_sorter(list)

    print(f"The histogram should contain {histogram_sorter.bars_needed} bars")

    main_frame.grid_rowconfigure(0, weight=1, uniform=1)
    for i in range(histogram_sorter.bars_needed):
        main_frame.grid_columnconfigure(i, weight=1, uniform=1)

        if histogram_sorter.histogram_length[i]!=0:
            text = tk.Label(main_frame, bg="white", anchor="s", height = histogram_sorter.histogram_length[i] + 1)
            text.grid(row=0, column=i, sticky='ews', padx=1)

##########################################

fen = tk.Tk()
fen.title("Histogram Viewer")
fen.geometry("600x300")
fen.configure(bg="red", padx=20, pady=20)
fen.attributes("-fullscreen", False)

main_frame = tk.Frame(fen, bg="green", padx=10, pady=10)
main_frame.pack(expand=True,fill="both")
    
###########################################

        

histogram_maker(test_list)

fen.mainloop()