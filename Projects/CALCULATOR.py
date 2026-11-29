from time import sleep
import operator

operation = {
	"+": operator.add,
	"-": operator.sub,
	"*": operator.mul,
	"/": operator.truediv,
}


# Flow:
# Ask for Value Input
# Ask for the operation
# Output

# ==================================================================================================

def process_input():
	#	n1, n2, math
	while True:
		try:
			n1 = float(input("Please Enter Your First Value:              "))
			sleep(0.5)
			while True:
				math = input("Please Enter Your Operation (+, -, *, /):     ")
				if math in operation:
					break
				print("INVALID OPERATION, Please Enter Valid Operation:")
				sleep(0.5)
			n2 = float(input("Please Enter Your Second Value:          "))
			break
		except ValueError:
			print("Invalid input! Please enter a valid number:              ")
			continue

	return n1, n2, math


# ==================================================================================================

def subprocess_operation(n1, n2, math):
    try:
        action = operation[math]
        return action(n1, n2)
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return None


# ==================================================================================================

def process_output(n1, n2, math, result):
    if result is not None:
        print(f"{n1} {math} {n2} = {result}")


# ==================================================================================================

sleep(1)
print("{=== PYTHON CALCULATOR ===}")
sleep(1)
print("Most Reliable & Efficient Calculator...")
sleep(1)
print("")
sleep(1)
print("======================================")
sleep(1)
n1, n2, math = process_input()
print("======================================")
sleep(1)
result = subprocess_operation(n1, n2, math)
sleep(1)
process_output(n1, n2, math, result)
print("======================================")
sleep(1)
print("")
print("Thanks For Using Our Calculator! 💨")
sleep(1)


