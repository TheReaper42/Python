
def all_thing_is_obj(objects: any) -> int:
	type_is = type(objects)

	if isinstance(objects, list):
		print(f"List : {type_is}")
	elif isinstance(objects, tuple):
		print(f"Tuple : {type_is}")
	elif isinstance(objects, set):
		print(f"Set : {type_is}")
	elif isinstance(objects, dict):
		print(f"Dict : {type_is}")
	elif isinstance(objects, str):
		print(f"{objects} is in the kitchen : {type_is}")
	else:
		print("Type not found")
	
	return 42
