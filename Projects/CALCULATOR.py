from time import sleep
import operator

operations = {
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
	global n1, n2, math
	try:
		n1 = float(input("Please Enter Your First Value:              "))
		sleep(0.5)
		math = input("Please Enter Your Operation (+, -, *, /):     ")
		sleep(0.5)
		n2 = float(input("Please Enter Your Second Value:          "))
	except ValueError:
		print("Invalid input! Please enter a valid number:              ")
		process_input()


# ==================================================================================================

def subprocess_operation():
	global result, action
	action = operations[math]  # Step 1: Grab the right math function
	result = action(n1, n2)        # Step 2: Run it with your two numbers


# ==================================================================================================

def process_output():
	print(f"{n1} {math} {n2} = {result}")


# ==================================================================================================

process_input()
print("======================================")
sleep(1)
subprocess_operation()
sleep(1)
process_output()
print("======================================")
sleep(1)
print("")
print("Thanks For Using Our Calculator! 💨")
sleep(1)
