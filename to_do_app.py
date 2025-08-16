def show_task():
    for i, task in enumerate(all_task, 1):  
         print(f"{i}. {task}")
def add_task():
    task = input("Enter task: ").strip()  

    if task == "":
        print("Task cannot be empty!")
        return  

    if task.isdigit():
        print("Task cannot be only numbers!")
        return  

    all_task.append(task)  

    see_results = input("Do you want to see  tasks? (y/n): ").lower()
    if see_results == "y":
     show_task()

def view_task():
    
    print("lets see your task list")
    
    if len(all_task)==0:
        createone=input("your task list is empty want to create one ? y/n:").lower()
        if createone=="y":
            add_task()
    else:
        show_task()
        
def remove_task():
    print("lets see your task list")
    
    if len(all_task)==0:
        print("your task list is empty.")
    else:
        show_task()
        
    task_num = int(input("Enter task number to remove: "))
    
    if task_num < 1 or task_num > len(all_task):
     print("Invalid task number!")
     
    removed_task = all_task.pop(task_num - 1)  
    print(f"Task '{removed_task}' removed successfully!")
    
    print("Remaining tasks:")
    for i, task in enumerate(all_task, 1):
     print(f"{i}. {task}")
 
    
def exit(): 
    print("Goodbye! Thank you for using the To-Do app.")
all_task=[]

while True:
 print("welcome to mini to do app")
 
 print("===MENU IS :===\n 1: Add Task \n 2: View Task \n 3: Remove Task \n 4: Exit ")
 
 option=int(input("ENTER THE DESIRED OPTION NUMBER: "))
 print(f"you choose : {option}")
 
 if option==1:
     add_task()
 elif option==2:
     view_task()
 elif option==3:
     remove_task()
 elif option==4:
     exit()
 else:
     print("Invalid Option ")
 cont = input("Do you want to continue? (y/n): ").lower()
 if cont == "n":
    print("Exiting program. Bye!")
    break 

 
 