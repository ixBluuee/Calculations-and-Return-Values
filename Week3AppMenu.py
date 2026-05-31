from datetime import datetime

menuDict = {
    "welcomeMsg": "Elvmel6486's Excel Spreadsheet Automation Menu",
    "optionMenu": "Choose a number from the following options\n1. Input Data\n2. View Current Data\n3. Generate Report"
}

print(menuDict["welcomeMsg"])
print(menuDict["optionMenu"])

#The next line retrieves the inputted option and stores into the variable called <choice>
choice = int(input())

def convertData(highTemp):
    tempConversion = (highTemp - 32) * 5/9
    return tempConversion

def getInput():
    entries = int(input("How many entries are you inputting? "))
    
    for entry in range(entries):
        dateInput = input("Enter a date: ")
        highTemp = float(input("Enter the highest temp for the inputted date: "))
        
        #The line below creates a variable called convertedTemp that stores the result of the convertData function. 
        #This requires the highTemp user input, and returns the variable tempConversion after it does the calculation from Fahrenheit to Celsius.
        convertedTemp = convertData(highTemp)
        
        print(f"The following was saved at {datetime.now()}: {dateInput}, {highTemp}, {convertedTemp}\n")

if choice < 1 or choice > 3:
    print("Error: invalid choice selected")
else:
    print(f"You selected {choice} at {datetime.now()}")
    
    if choice == 1:
        getInput()
    else:
        print("Error: The chosen functionality is not implemented yet.")
