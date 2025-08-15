import tkinter as tk
import random
import time 
from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation

# Global variables

data = []
bars = None
bar_rects = None
fig,ax = plt.subplots()

def generate_data(n=30,min_val = 1, max_val  = 100):
    global data
    data = [random.randint(min_val,max_val) for _ in range(n)]


def bubble_sort_visualizer():
    global data,bar_rects

    for i in range (len(data)):
        for j in range(len(data) - i - 1):
            if data[j] > data[j+1]:
                data[j],data[j + 1] = data[j + 1], data[j]

                update_bars()
                time.sleep(0.05)

def update_bars():
    global bar_rects
    for rect, h in zip (bar_rects,data):
        rect.set_height(h)
    plt.pause(0.001)    


def start_sort():
    generate_data()
    draw_bars()
    bubble_sort_visualizer()

def draw_bars():
    global bar_rects
    ax.clear()
    ax.set_title("Bubble Sort Visualizer")
    bar_rects = ax.bar(range(len(data)),data,color = 'skyblue')
    plt.draw
    return bar_rects

def start_gui():
    window = tk.Tk()
    window.title("Algorithm Visualizer")

    tk.Button(window,text = "Start Bubble Sort",
              command= start_sort  ). pack(pady = 10)
    
    tk.Button(window,text = "Exit", command=window.destroy).pack(pady = 10)

    window.mainloop()

if __name__ == "__main__"    :
    generate_data()
    draw_bars()
    plt.ion()
    start_gui()




    