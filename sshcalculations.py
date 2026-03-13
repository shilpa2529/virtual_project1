def checknumbers(nums):
    try:
        for i in nums:
            float(i)
        return True
    except ValueError:
        return False

def subjectMarks(marks):
    if len(marks) == 5 and checknumbers(marks):
        listofmarks = []
        
        for i in marks:
            value = float(i)
            if 0 <= value <= 100:
                listofmarks.append(value)
            else:
                print("Marks should be between 0 and 100!\n")
                return None
        return listofmarks
    
    else:
        print("Enter exactly five valid marks!\n")
        return None



def totalMarks(marks):
    total=sum(marks)
    return total

def averageMarks(marks):
    average= sum(marks) / len(marks)
    return average


def gradeAssignment(average):
    if average >= 80:
        return "A Grade"
    elif average >= 60:
        return "B Grade"
    elif average >= 40:
        return "C Grade"
    else:
        return "Fail"