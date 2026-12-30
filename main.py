
import csv

class student:
    def __init__(self,name,rollno,mark1,mark2,mark3):
        self.name=name
        self.rollno=rollno
        self.__mark1=mark1
        self.__mark2=mark2
        self.__mark3=mark3

    def total(self):
        return self.__mark3 + self.__mark2 + self.__mark1

    def average(self):
        return self.total()/3

    def grade(self):
        av=self.average()

        if (self.__mark3 <40 or self.__mark2<40 or self.__mark1<40):
            return "F"
        elif av>=90:
            return "A+"
        elif av>=80:
            return "A"
        elif av>=70:
            return "B"
        elif av>=60:
            return "C"
        elif av>=50:
            return "D"
        else:
            return "F"

    def display_report(self):
        print("name :",self.name)
        print("roll number:",self.rollno)
        print("subject 1 mark :",self.__mark1)
        print("subject 2 mark :",self.__mark2)
        print("subject 3 mark :",self.__mark3)
        print("total mark is :",self.total())
        print("average mark is :",self.average())
        print("grade is : ",self.grade())

    def get_data(self):
        return [
            self.name,
            self.rollno,
            self.__mark1,
            self.__mark2,
            self.__mark3,
            self.total(),
            self.average(),
            self.grade()
        ]


class studentmanagement:
    def __init__(self):
        self.students=[]

    def addstudent(self):
        try:
            name=input("enter a name: ")

            if not name:
                raise ValueError("name cannot be empty")

            rollno=input("enter a number: ")

            if not rollno:
                raise ValueError("roll number cannot be empty")

            for i in self.students:
                if i.rollno==rollno:
                    raise ValueError("same roll number")

            mark1=self.getmarks("enter a mark for subj 1: ")
            mark2=self.getmarks("enter a mark for subj 2: ")
            mark3=self.getmarks("enter a mark for subj 3: ")

            s=student(name,rollno,mark1,mark2,mark3)

            self.students.append(s)
            print("student added")

        except ValueError as e:
            print("error",e)

    def getmarks(self,message):
        marks=float(input(message))

        if marks>100 or marks<0:
            raise ValueError("mark should be between 0 to 100")

        return marks

    def displayallstudent(self):
        if not self.students:
            print("the student record is missing !")
        else:
            for student in self.students:
                student.display_report()

    def searchstudent(self):
        rollno=input("enter a roll number: ")

        for student in self.students:
            if student.rollno==rollno:
                print("student found !")
                student.display_report()
                return

        print("not found !")

    def deletestudent(self):
        roll_no=input("enter a roll number: ")

        for student in self.students:
            if student.rollno==roll_no:
                self.students.remove(student)
                print("delete successfully")
                return

        print("student not found")

    def exportcsv(self):
        if not self.students:
            print("no record to export")
            return

        try:
            with open("studentrecord.csv","w",newline="") as file:
                write=csv.writer(file)

                write.writerow([
                    "name",
                    "rollno.",
                    "sub 1",
                    "sub 2",
                    "sub 3",
                    "total",
                    "average",
                    "grade"
                ])

                for student in self.students:
                    write.writerow(student.get_data())

                print("student exported successfully")

        except PermissionError:
            print("Error: Close the CSV file and try again")

        except OSError as e:
            print("File error: ",e)

    def display_menu(self):
        print("\n----- Student Management System -----")
        print("1. Add Student")
        print("2. Display all Students")
        print("3. Search")
        print("4. Delete")
        print("5. Export")
        print("6. Exit")

    def run(self):
        while True:
            self.display_menu()

            try:
                choice=int(input("enter your choice according to menu: "))

                if choice==1:
                    self.addstudent()

                elif choice==2:
                    self.displayallstudent()

                elif choice==3:
                    self.searchstudent()

                elif choice==4:
                    self.deletestudent()

                elif choice==5:
                    self.exportcsv()

                elif choice==6:
                    print("\nthank you for using student management system!!!!")
                    break

                else:
                    print("enter a valid choice according to menu only")

            except ValueError:
                print("invalid input")


if __name__=="__main__":
    system=studentmanagement()
    system.run()
