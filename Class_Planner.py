'''
Welcome to Class Planner - Kallyani Kamalalayam Kalesh, kkamalalayam@umass.edu, 35291011
-----------------------------------------------------------------------------------------

============================================================================================================
This project is a represetnation of a planner where a student can input their classes and their assignments
and include when it is due(time and date). Which will move all this data into a csv file, which will provide
an a reminder if the due date is close by. 
=============================================================================================================

'''
#import nessesary libraries to use for dates and time and sorting 
import csv
from datetime import datetime, date
from typing import Dict, List


#Main class - PlannerItem, which will include the assignment name, the duedate, and the time it's due
class PlannerItem:
    def __init__(self, assignment:str, due_date:date, time_due:datetime.time):
        self.assignment = assignment
        self.due_date = due_date
        self.time_due = time_due
        
    #Will check if the assignment is due today or if it overdue
    def assignment_due(self, current_day: date) -> bool:
        return self.due_date <= current_day

    #Will covert the PlannerItem to a string representationin the format
    #<Assignment Name> is due YYYY-MM-DD HH:MM
    def __str__(self) -> str:
        return f"{self.assignment} is due {self.due_date.strftime('%Y-%m-%d')} {self.time_due.strftime('%H:%M')}"
    
    
'''Fetches and prints out today's date'''
def current_date() -> date:
    
    #fetches date with today() function
    today = date.today() 
    
    #prints out today's date in a Y/M/D format
    print(f"Today's date is {today.strftime('%Y-%m-%d')}")   
       
    return today


'''Defines the calsses for the planner and return a dictionary where the class names are keys'''
'''Dict[str, Dict[str, PlannerIten]]'''
def get_classes():
    
    
    classes_dict = {}
    
    while True:
        class_input = input("What class would you like to input? (enter 'end' to finish)")
        #User types class names as much as they need to in order to fill their entire scedule
        if class_input.lower() == 'end':
            break
        elif class_input == "":
            print("Inavlid, plese enter a valid class name")
            continue
        elif class_input in classes_dict:
            print("Class already existsis, try again")
        else:
            classes_dict[class_input] ={}
            #output: A dictionary of class names and assignment which will be added to the dictionary
            
    print("All classes added! \(^o^)/ ")
    return classes_dict


'''Allows to add the assignments for each class, which has to include date and time'''
def get_assignments(classes_dict:Dict[str, Dict[str, PlannerItem]]) -> None:
    
    for _class_ in classes_dict:
        print(f"Please add assignmnets for {_class_}")
        while True:
            assignment_input = input("What assignment would you like to input? (enter 'end' to finish)")
            #User can input specific assignments along with their date and time interactivly
            #will ultimatly update "classes_dict" with the assignment inputs
            if assignment_input.lower() == 'end':
                break
            elif assignment_input == "":
                print("Inavlid, plese enter a valid assignment name")
                continue
            if assignment_input in classes_dict[_class_]: #ensure no duplicate assignments are put in
                print("Assignment already existsis, try again")
                
            #try exept for value error and validating date and time inputs
            try:
                
                due_date_input = input("Enter assignment due date (YYYY-MM-DD): ")
                due_date = datetime.strptime(due_date_input,'%Y-%m-%d').date()
                
                time_due_input = input("Enter time due date (HH:MM in 24-hour format): ")
                time_due = datetime.strptime(time_due_input,'%H:%M').time()
                
                #adds the assignment to the appropriate class
                classes_dict[_class_][assignment_input] = PlannerItem(assignment_input, due_date, time_due)
                
            except ValueError:
                print("Invalid time and/or date format")
                
    print("Assignments added!! ˆᗜˆ ")
    

def sort_assignment(classes_dict:Dict[str, Dict[str, PlannerItem]]) -> List[tuple]:
    #Gathers and sorts all assignments across all clases which will later create a sorted list of tuples containing (class name, PlannerItem)
    
    items=[] #list to store all class and assignment pairs
    
    #Loop through each class and assignment pairs
    for _class_, assignments in classes_dict.items():
        for assignment, item in assignments.items():
            items.append((_class_, item)) #adds to the list

    #Sort by due date and time
    items.sort(key=lambda x: (x[1].due_date, x[1].time_due))
    return items



def exprt_csv(sorted_assignments: List[tuple]
              , filename: str = "assignment_planner.csv") -> None:
    #exports sorted assignments to a CSV file
    #sorted assignment = list of tuples containing (class name, PlannerItem)
    
    with open(filename, 'w', newline = '') as f:
        writer = csv.writer(f)
        #Write the CSV header
        writer.writerow(['Class', 'Assignment', 'Due Date', 'Time Due']) 
        
        # Write each assignment's details
        for _class_, assignment in sorted_assignments:
            writer.writerow([
                _class_,
                assignment.assignment,
                assignment.due_date.strftime('%Y-%m-%d'),
                assignment.time_due.strftime('%H:%M')
                
            ])
        
    print(f'Assignments now exported to {filename}')     
    
def assignment_reminder(classes_dict:Dict[str, Dict[str, PlannerItem]], today:date) -> None:
    #Checks assignments for those that are either due today or overdue
    
    print('\n***ASSIGNMENTS DUE SOON***')
    found = False
    for _class_, assignments in classes_dict.items():
        for assignment_input, assignment in assignments.items():
            if assignment.assignment_due(today):
                print(f"Reminder! Reminder! you have {assignment} for {_class_} to do (ง ‵□′)ง")
                found = True
                
    if not found:
        print("No assignments due!!  (๑•ᴗ•๑) ")
        
'''
--------------------------Main Program-----------------------------
'''
def run_planner():
    
    print("Welcome to assignment Planner!!")
    today = current_date() #Fetch today's date
    classes_dict = get_classes() #Input class anmes
    get_assignments(classes_dict) #Add assignments
    sorted_list = sort_assignment(classes_dict) #Sort Assignments
    exprt_csv(sorted_list) #Export to CSV
    assignment_reminder(classes_dict, today) #Check reminders
    print("Thank you for using assignment planner :)")
    

    
    
    ''''--------------------TEST CASES---------------------'''
      
      
    #Create a test dictionary wih classes and assignments
    #Examples assignments for Social studies and Maths
def test_planner():
    test_classes = {
        "SocialStudies": {
            "Essay": PlannerItem("Essay", 
            date(2025, 12, 15), 
            datetime.strptime("15:00", "%H: %M").time())
            
        },
        
        "Maths": {
            "Calc1 hw": PlannerItem("Calc1 hw", 
            date(2025, 12, 16), 
            datetime.strptime("10:00", "%H: %M").time())
            
        }

    }
    #Set test date to confirm behavior
    today = date(2025, 12, 16)
    #testing reminders
    assignment_reminder(test_classes, today)
    
    #testing sorted assignments
    sorted_list = sort_assignment(test_classes)
    for clas, itm in sorted_list:
        print(f"{clas}: {itm}")
        
    #testing exporting to csv
    exprt_csv(sorted_list, "test_assignments.csv")
    
if __name__ == "__main__":
    '''-------------------run planner-----------------------'''
    run_planner()
    '''-----------------------------------------------------'''
    
    '''-------------------run test planner-----------------------'''
    #test_planner()   #uncomment to try the test planner
    '''------------------------------------------------------------'''
    
    
    '''--------indivisual method testing------------------'''
    def test_planner_item():
        print("testing PlannerIteem")
        #create twwo test PlannerIten objects
        itm1 = PlannerItem("Hw 1", 
                           date(2025, 2025, 12, 16), 
                           datetime.strptime("14:00", "%H: %M").time())
        itm2 = PlannerItem("Hw 2", 
                           date(2025, 2025, 12, 18), 
                           datetime.strptime("09:00", "%H: %M").time())
        
        
        #Create two test PlannerItem Objects
        print("testing __str__ method...")
        expected_itm1 ="Hw 1 is due 2025-12-16 14:00"
        expected_itm2 ="Hw 3 is due 2025-12-18 09:00"
        
        #check the actual string output matches expected results
        assert str(itm1) == expected_itm1, f"Error: {str(itm1)} != {expected_itm1}"
        assert str(itm2) == expected_itm2, f"Error: {str(itm2)} != {expected_itm2}"
        
        print("String representation test passed.")
        
        #Test assignment_due method to check
        print("Testing assignment_due method...")
        today = date(2025, 12, 16)
        assert itm1.assignment_due(today) == True, "Error: item1 should be due today"
        assert itm2.assignment_due(today) == True, "Error: item1 should NOT be due today"
      
        print("Due-date checking passed.")
        
        print("ALL TEST PASSED")
        
        
        '''-------------------run test planner item-----------------------'''
        #umcomment line bellow to test_planner_item
        #test_planner_item()
        '''----------------------------------------------------------------'''