import sys

argv = sys.argv
argc = len(argv)


assert argc == 2, "more than one argument is provided"
assert argv[1].lstrip('-').isdigit(), "argument in not an integer"

number = int(argv[1])

if number % 2 == 0:
	print("I'm Even")
else:
	print("I'm Odd")