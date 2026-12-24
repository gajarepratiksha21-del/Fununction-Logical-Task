# Part 1: Positional and Keyword Arguments
# 1. Create a function student_details() that accepts rollno, name, and age and prints all details.
def student_details(rollno, name, age):
    print(f"Student Roll Number :{rollno}")
    print(f"Student Name :{name}")
    print(f"Student age :{age}")
student_details(1,"Pratiksha",20)

# 2. Create a function employee_details() that accepts eid, ename, and salary and returns the employee details.
def employee_details(eid, ename, salary):
    return f"Employee id: {eid}\nEmployee Name:{ename}\nSalary:{salary}"
result=employee_details(eid=101,ename="Radhika",salary=50000)
print(result)

# 3. Create a function addition() that accepts two numbers and returns their addition.
def addition(num1,num2):
    return f"Addition is :{num1+num2}"
result=addition(100,200)
print(result)

# 4. Create a function student_marks() that accepts a student's name and marks in three subjects and prints the total marks.
def student_marks(name,marks):
    print(f"Student Name :{name}")
    print(f"Sum of marks:{sum(marks)}")
student_marks("Pratiksha",[90,85,87])

# 5. Create a function product_details() that accepts pid, pname, and price and prints the details.
def product_details(pid, pname,price):
    print(f"Product ID:{pid}")
    print(f"Product Name:{pname}")
    print(f"Product Price:{price}")
product_details(101,"Laptop",85000)

# 6. Create a function rectangle_area() that accepts length and width and returns the area.
def rectangle_area(length ,width):
    return f"Area of Rectangle:{length * width}"
result=rectangle_area(width=5,length=10)
print(result)

# 7. Create a function student_info() and call it using positional arguments.
def student_info(rollno, name, age):
    print(f"Student Roll Number :{rollno}")
    print(f"Student Name :{name}")
    print(f"Student age :{age}")
student_info(1,"Prajkta",23)

# 8. Create a function student_info() and call it using keyword arguments in a different order.
def student_info(rollno, name, age):
    print("Student Roll Number:", rollno)
    print("Student Name:", name)
    print("Student Age:", age)
student_info(age=20, name="Pratiksha", rollno=1)

# 9. Create a function bank_details() that accepts account number, customer name, and balance. Call the function using both positional and 
# keyword arguments separately.
def bank_details(account_no, customer_name, balance):
    print("Account Number:", account_no)
    print("Customer Name:", customer_name)
    print("Balance:", balance)

bank_details(101, "Pratiksha", 50000) ## positional arguments
print("-------------------")
bank_details(account_no=102, customer_name="Rahul", balance=60000) ## keyword arguments

# 10. Create a function calculate() that accepts three numbers and returns their sum, average, maximum,and minimum.
def calculate(n1,n2,n3):
    total=n1+n2+n3
    avg=(n1+n2+n3)/3
    maximum=max(n1,n2,n3)
    minimum=min(n1,n2,n3)
    return total,avg,maximum,minimum
sum, avg, max, min = calculate(10, 20, 30)
print(f"Sum of number:{sum}")
print(f"Average of number:{avg}")
print(f"Maximum number:{max}")
print(f"Minimum number:{min}")


# Part 2: Default Arguments
# 11. Create a function student_details() with city='Pune' as a default argument.
def student_details(roll,name,city="Pune"):
    print(f"Student roll number:{roll}")
    print(f"Student Name:{name}")
    print(f"Student City:{city}")
student_details(1,"Pratiksha") ## Using default argument
student_details(1,"Pratiksha","Nashik")

# 12. Create a function employee_details() with city='Pune' and company='TKA' as default arguments.
def employee_details(name,age,city="Pune",company="TKA"):
    print(f"Employee Name:{name}")
    print(f"Employee age:{age}")
    print(f"Employee city:{city}")
    print(f"Company Name:{company}")
employee_details("Pratiksha",20)

# 13. Create a function product_details() where quantity=1 is the default value.
def product_details(pname,price,quantity=1):
    print(f"Product Name: {pname}")
    print(f"Price: {price}")
    print(f"Quantity: {quantity}")
product_details("Laptop", 50000)

# 14. Create a function bank_account() with a default branch name 'Karve Nagar'.
def bank_account(account_no, customer_name, balance, branch="Karve Nagar"):
    print(f"Account Number: {account_no}")
    print(f"Customer Name: {customer_name}")
    print(f"Balance: {balance}")
    print(f"Branch Name: {branch}")
bank_account(101, "Pratiksha", 50000)

# 15. Create a function course_details() with a default duration of '6 Months'.
def course_details(course_name, fees, duration="6 Months"):
    print(f"Course Name: {course_name}")
    print(f"Course Fees: {fees}")
    print(f"Course Duration: {duration}")
course_details("Python", 15000)

# 16. Create a function student_details() and call it once without passing the city and once by passing a different city.
def student_details(roll,name,city="Nashik"):
    print(f"Student roll number:{roll}")
    print(f"Name of student:{name}")
    print(f"City:{city}")
student_details(1,"Pratiksha")
print("-------------------")
student_details(2,"Radhika","Pune")

# 17. Create a function calculate_bill() that accepts price, quantity=1, and discount=0.
def calculate_bill(price, quantity=1, discount=0):
    total = price * quantity
    selling_amount = total - (total * discount / 100)
    return selling_amount
result = calculate_bill(1000, 2, 10)
print(f"Final Bill: {result}")

# 18. Create a function employee_salary() with bonus=5000 as a default argument.
def employee_salary(name, salary, bonus=5000):
    print(f"Employee Name: {name}")
    print(f"Salary: {salary}")
    print(f"Bonus: {bonus}")
employee_salary("Pratiksha", 30000)

# 19. Create a function movie_details() with language='Hindi' as a default argument.
def movie_details(movie_name,year, language="Hindi"):
    print(f"Movie Name: {movie_name}")
    print(f"Release Year: {year}")
    print(f"Language: {language}")
movie_details("Ramayan",2026)

# 20. Create a function user_profile() with default values for city and country. Override only one default value
#  while calling the function.
def user_profile(name, city="Nashik", country="India"):
    print(f"User Name: {name}")
    print(f"City: {city}")
    print(f"Country: {country}")

user_profile("Pratiksha", city="pune")


# Part 3: return Statement
# 21. Create a function that accepts two numbers and returns their addition.
def add_numbers(num1,num2):
    return num1+num2
result=add_numbers(100,500)
print(result)

# 22. Create a function that accepts three numbers and returns all three numbers as a tuple.
def numbers(a, b, c):
    return (a, b, c)
result = numbers(10, 20, 30)
print(result)
print(type(result))

# 23. Create a function that accepts a student's marks and returns 'Pass' or 'Fail'.
def student():
    marks=int(input("Enter the marks:"))
    if marks>=35:
        return "Pass"
    else:
        return "Fail"
result=student()
print(result)

# 24. Create a function that accepts a number and returns its square and cube.
def calculate(num):
    square = num ** 2
    cube = num ** 3
    return square, cube

squ,cub = calculate(5)
print("Square:", squ)
print("Cube:", cub)

# 25. Create a function that accepts two numbers and returns addition, subtraction, multiplication, and division
def calculation(num1,num2):
    add=num1+num2
    sub=num1-num2
    mul=num1*num2
    div=num1/num2
    return add,sub,mul,div

a,s,m,d=calculation(10,5)
print(f"Addition:{a}")
print(f"subtraction:{s}")
print(f"multiplication:{m}")
print(f"division:{d}")

# 26. Create a function that accepts a string and returns its length.
def string_length(s):
    return len(s)
result=string_length("Nashik")
print(result)

# 27. Create a function that accepts a list of numbers and returns the maximum number.
def maximum(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

result = maximum([10, 20, 50, 30, 40])
print("Maximum Number:", result)

# 28. Create a function that accepts employee details and returns a formatted string containing all employee information.
def employee(name, age, salary, department):
    return f"Name: {name}, Age: {age}, Salary: {salary}, Department: {department}"

result = employee("Pratiksha", 21, 25000, "IT")
print(result)


# Part 4: *args - Variable Number of Arguments
# 29. Create a function using *args to accept any number of integers and return them as a tuple.
def numbers(*args):
    return args

result = numbers(10, 20, 30, 40, 50)
print(result)
print(type(result))

# 30. Create a function using *args to calculate the sum of any number of values.
def cal_sum(*num):
    print(f"Sum of numbers:{sum(num)}")

cal_sum(10,20,30,40,50)


# 31. Create a function using *args to find the maximum number.
def maximum(*num):
    max_num = num[0]
    for num in num:
        if num > max_num:
            max_num = num
    return max_num

result = maximum(100,200,300,5000,600,400)
print("Maximum Number:", result)

# 32. Create a function using *args to find the minimum number.
def minimum(*num):
    min_num = num[0]
    for num in num:
        if num < min_num:
            min_num = num

    return min_num
result = minimum(10, 20, 5, 30, 40)
print("Minimum Number:", result)

# 33. Create a function using *args to calculate the average of all numbers.
def average(*numbers):
    return sum(numbers) / len(numbers)

result = average(10, 20, 30, 40, 50)
print("Average:", result)


# 34. Create a function using *args to print all student names passed to the function.
def stu_name(*args):
    for name in args:
        print(name)

stu_name("Pratiksha", "Rahul", "OM", "Sunny")

# 35. Create a function using *args that counts how many values are passed to the function.
def count_values(*args):
    return len(args)

result = count_values(10, 20, 30, 40, 50)
print("Total Values:", result)

# 36. Create a function using *args that returns all even numbers from the given arguments.
def even_numbers(*args):
    even = []
    for num in args:
        if num % 2 == 0:
            even.append(num)

    return even
result = even_numbers(10, 15,2, 20, 25, 30, 35,7)
print("Even Numbers:", result)

# Part 5: **kwargs - Keyword Variable Arguments
# 37. Create a function using **kwargs to accept student details and return them as a dictionary.
def student_details(**kwargs):
    return kwargs

student = student_details(name="Pratiksha", roll_no=21, course="Python", marks=90)
print(student)

# 38. Create a function using **kwargs to accept employee information such as eid, ename, salary, and city.
def employee_info(**kwargs):
    return kwargs

employee = employee_info(eid=101, ename="Rahul", salary=25000, city="Nashik")
print(employee)

# 39. Create a function using **kwargs to print all key-value pairs.
def print_key_value_pairs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_key_value_pairs(name="Pratiksha", roll_no=21, course="Python", marks=90)

# 40. Create a function using **kwargs to accept product details.
def product_details(**kwargs):
    return kwargs

product = product_details(name="Laptop", price=50000, quantity=10)
print(product)


# 41. Create a function using **kwargs to accept bank customer details.
def bank_customer_details(**kwargs):
    return kwargs

customer = bank_customer_details(name="Pratiksha", account_no=12345, balance=10000, branch="Nashik")
print(customer)


# 42. Create a function that prints 'Task Started', returns the **kwargs dictionary, and observe whether the code after return executes.
def task(**kwargs):
    print("Task Started")
    return kwargs
   

result = task(name="Pratiksha", task_id=101, status="Pending")
print(result)

# 43. Create a function using **kwargs and count the total number of key-value pairs received.
def count_key_value_pairs(**kwargs):
    return len(kwargs)

total_pairs = count_key_value_pairs(name="Pratiksha", roll_no=21, course="Python", marks=90)
print(f"Total key-value pairs: {total_pairs}")


# Part 6: yield and Generator Functions 
# 44. Create a generator function that accepts student details using **kwargs and yields the dictionary.
def student_details(**kwargs):
    yield kwargs

s = student_details(roll_no=21, name="Pratiksha", course="Python", marks=90)
print(next(s))

# 45. Create a generator function that yields numbers from 1 to 10.
def number_generator():
    for i in range(1, 11):
        yield i

for num in number_generator():
    print(num)

# 46. Create a generator function that accepts a number n and yields numbers from 1 to n.
def numbers(n):
    for i in range(1,n+1):
        yield i
for num in numbers(7):
    print(num)

# 47. Create a generator function that accepts multiple numbers using *args and yields each number one by one.
def numbers(*args):
    for num in args:
        yield num

for i in numbers(10, 20, 30, 40, 50):
    print(i)


# Part 7: Positional-Only Arguments 
# 48. Create a function student_info(sid, sname, /) and call it correctly using positional arguments.
def student_info(sid, sname, /):
    print("Student ID:", sid)
    print("Student Name:", sname)

# student_info(21, "Pratiksha")
# 49. Create a function with rollno, name, and age as positional-only arguments.
def students_info(roll,name,age,/):
    print(f"Roll Number:{roll}")
    print(f"Student name:{name}")
    print(f"Student age:{age}")
students_info(21,"Pratiksha",20)

# 50. Create a function addition(num1, num2, /) and perform addition. Try different valid function calls.
def addition(num1, num2, /):
    print("Addition:", num1 + num2)

addition(10, 20)
addition(50, 30)
addition(100, 200)


# Part 8: Keyword-Only Arguments * 
# 51. Create a function student_info(*, sid, sname) and call it using keyword arguments.
def student_info(*, sid, sname):
    print("Student ID:", sid)
    print("Student Name:", sname)
student_info(sid=21, sname="Pratiksha")

# 52. Create a function employee_info(*, eid, ename, salary) using keyword-only arguments.
def employee_info(*,eid,ename,salary):
    print(f"Employee id :{eid}")
    print(f"Employee name :{ename}")
    print(f"Employee salary:{salary}")
employee_info(eid=101,ename="Pratiksha",salary=30000)


# 53. Create a function where name is positional and city and salary are keyword-only arguments.
def employee_info(name, *, city, salary):
    print("Employee Name:", name)
    print("City:", city)
    print("Salary:", salary)

employee_info("Rahul", city="Pune", salary=25000)

# Part 9: Global and Local Variables
# 54. Create a global variable num1 = 10 and a function containing a local variable num2 = 20. Print their addition inside the function.
num1 = 10
def addition():
    num2 = 20
    print("Addition:", num1 + num2)

addition()

# 55. Create a global variable and modify its value inside a function using the global keyword.
num = 10
def modify_value():
    global num
    num = 20
    print("Inside function:", num)

modify_value()
print("Outside function:", num)

# 56. Create a program where a local variable and global variable have the same name. Observe and understand their behavior.
num = 10
def loc_glo():
    num = 20
    print("Inside function:", num)

loc_glo()
print("Outside function:", num)

# Part 10: Recursive Functions
# 57. Create a recursive function to print numbers from 10 to 1.
def numbers(n):
    if n == 0:
        return
    print(n)
    numbers(n - 1)

numbers(10)

# 58. Create a recursive function to print numbers from 1 to 10.
def numbers(n):
    if n > 10:
        return

    print(n)
    numbers(n + 1)

numbers(1)

# 59. Create a recursive function to calculate the sum of the first n natural numbers.
def natural_sum(n):
    if n == 0:
        return 0
    return n + natural_sum(n - 1)

result = natural_sum(5)
print("Sum:", result)

# 60. Create a recursive function to calculate the factorial of a number.
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

result = factorial(10)
print("Factorial of 10:", result)

# Part 11: Advanced Recursive Function Tasks
# 61. Create a recursive function to check whether a given string is a palindrome or not. Example: 'madam'-> Palindrome.
def palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] == s[-1]:
        return palindrome(s[1:-1])
    return False

s = input("Enter a string: ")
if palindrome(s):
    print("Palindrome")
else:
    print("Not Palindrome")

# 62. Create a recursive function to calculate the factorial of a given number. Example: 5! = 120.
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)
result = factorial(5)
print("Factorial:", result)

# 63. Create a recursive function to print or generate the Fibonacci series up to n terms.
def fibonacci(n, a=0, b=1):
    if n == 0:
        return

    print(a, end=" ")
    fibonacci(n - 1, b, a + b)

n = int(input("Enter number of terms: "))
fibonacci(n)

# 64. Create a recursive function to reverse a given string. Example: 'Python' -> 'nohtyP'.
def reverse_string(s):
    if len(s) == 0:
        return s

    return reverse_string(s[1:]) + s[0]

s = input("Enter a string: ")
result = reverse_string(s)
print("Reversed string:", result)

# 65. Create a recursive function to calculate the sum of digits of a number. Example: 12345 -> 15.
def sum_digits(n):
    if n == 0:
        return 0

    return (n % 10) + sum_digits(n // 10)

num = int(input("Enter a number: "))
result = sum_digits(num)
print("Sum of digits:", result)

# 66. Create a recursive function to calculate the power of a number. Example: 2 raised to power 5 -> 32.
def power_num(base, exp):
    if exp == 0:
        return 1
    return base * power_num(base, exp - 1)

num = int(input("Enter base: "))
exp = int(input("Enter power: "))
result = power_num(num, exp)
print("Result:", result)

# 67. Create a recursive function to count the total number of digits in a given number. Example: 123456 ->6
def count_digits(n):
    if n == 0:
        return 0

    return 1 + count_digits(n // 10)

num = int(input("Enter a number: "))
if num == 0:
    print("Total digits:", 1)
else:
    result = count_digits(abs(num)) #1. abs(num) handles negative numbers by ignoring the minus sign.
    print("Total digits:", result)

# 68. Create a recursive function to find the Greatest Common Divisor (GCD) of two numbers. Example: 12 and 18 -> 6.
def gcd(a, b):
    if b == 0:
        return a

    return gcd(b, a % b)
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
result = gcd(num1, num2)
print("GCD:", result)

# 69. Create a recursive function to calculate the product of numbers from 1 to n.
def product(n):
    if n == 1:
        return 1

    return n * product(n - 1)

num = int(input("Enter a number: "))
result = product(num)
print("Product:", result)

# 70. Create a recursive function to count the total number of vowels in a given string. Example: 'Education'-> 5.
def count_vowels(s):
    if len(s) == 0:
        return 0

    if s[0].lower() in "aeiou":
        return 1 + count_vowels(s[1:])
    else:
        return count_vowels(s[1:])


s = input("Enter a string: ")
result = count_vowels(s)
print("Total vowels:", result)