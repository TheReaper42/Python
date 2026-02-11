
def NULL_not_found(object: any) -> int:

	if object is None:
		print(f"Nothing: None {type(object)}")
		return 0
	elif isinstance(object, float) and object != object:
		print(f"Cheese: nan {type(object)}")
		return 0
	elif isinstance(object, bool):
		print(f"Fake: {object} {type(object)}")
		return 0
	elif isinstance(object, int) and object == 0:
		print(f"Zero: {object} {type(object)}")
		return 0
	elif isinstance(object, str) and object == "":
		print(f"Empty: {type(object)}")
		return 0
	else:
		print("Type not Found")
		return 1