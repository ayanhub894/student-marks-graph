import matplotlib.pyplot as plt 

students_names = ['Alice', 'Bob', 'Charlie', 'David', 'Eva'] 
students_scores = [40,25,30,35,20] 

marks_percentages = [] 
for x in students_scores: 
    percentage = (x / 50) * 100 
    marks_percentages.append(percentage) 

print(marks_percentages) 
def plot_line_graph(): 
    plt.plot(students_names,students_scores ) 
    plt.title("Students Scores Line Graph") 
    plt.xlabel("Students Names") 
    plt.ylabel("Students Scores") 
    plt.show() 

plot_line_graph() 
def plot_bar_graph(): 
    plt.bar(students_names,marks_percentages, color ='orange') 
    plt.title("Students Scores Bar Graph") 
    plt.xlabel("Students Names") 
    plt.ylabel("Students percentages") 
    plt.show() 

plot_bar_graph()
