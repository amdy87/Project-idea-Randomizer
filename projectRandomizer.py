import csv
import random

fieldNames = ['Name', 'Difficulty', 'Type']

def readInCSV(file):
    data = []
    with open(file, 'r') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if(len(row) == 0):
                continue
            if(fieldNames == row):
                continue
            data.append(dict(zip(fieldNames,row)))
    return data

def writeCSV(file, data):
    with open(file, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldNames)
        writer.writeheader()
        writer.writerows(data)


def mainMenu():
    print("Input the number you would like to do:")
    print("1. add ideas from a csv file")
    print("2. add ideas from command line input")
    print("3. generate a random idea")
    print("4. view list")
    print("5. view completed list")
    
    print("-1. quit")


def randomize(data, category="4"):
    items = []
    if("4" in category):
        items = data
    else:
        for i in data:
            if i["Difficulty"].lstrip().rstrip().lower() == "easy" and "1" in category:
                items.append(i)
            elif i["Difficulty"].lstrip().rstrip().lower() == "medium" and "2" in category:
                items.append(i)
            elif i["Difficulty"].lstrip().rstrip().lower() == "hard" and "3" in category:
                items.append(i)
    return items[random.randint(0,len(items)-1)]


def stringify(i):
    return i["Name"].rstrip() + " - "+ i["Difficulty"].lstrip().rstrip() + " - " + i["Type"].lstrip()

def sort(data):
    easy = []
    medium = []
    hard = []
    other = []
    for i in data:
        diff = i["Difficulty"].lstrip().rstrip().lower()
        if(diff == "easy"):
            easy.append(i)
        elif(diff == "medium"):
            medium.append(i)
        elif(diff == "hard"):
            hard.append(i)
        else:
            other.append(i)
    return easy+medium+hard+other

def main():
    data = readInCSV('idea_list.csv')
    completed = readInCSV('completed.csv')
    option = 0
    
    while(option != -1):
        mainMenu()
        option = int(input())
        match option:
            case 1:
                print("Input the file you would like to add items from")
                newData = readInCSV(input())
                for i in newData:
                    if not i in data:
                        data.append(i)
            case 2:
                pass
            case 3:
                print("Enter the category you would like(12 = Easy and medium):")
                print("1. Easy")
                print("2. Medium")
                print("3. Hard")
                print("4. all")
                randomVal = randomize(data, input())
                print()
                print(stringify(randomVal))
                print()
                print("Would you like to remove this item(1=yes, 2=no)?")
                if(input() == "1"):
                    data.remove(randomVal)
                    completed.append(randomVal)
                
            case 4:
                data = sort(data)
                print()
                print("Name - Difficulty - Type")
                for i in data:
                    print(stringify(i))
                print()

            case 5:
                completed = sort(completed)
                print()
                print("Name - Difficulty - Type")
                for i in completed:
                    print(stringify(i))
                print()


    writeCSV('idea_list.csv',data)
    writeCSV('completed.csv',completed)

main()
