def ask(prompt):
	while True:
		answer = input(prompt).strip()
		if answer:
			return answer
		print("Please enter something.")	




def build_greeting(product, occasion):
	str = f"Hey! We have a special discount on {product} on the special day of {occasion}!s"
	return str


product = ask("Enter the product's name: ")
occasion = ask("Enter the occasion: ")	
print(build_greeting(product, occasion))