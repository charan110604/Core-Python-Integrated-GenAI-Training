# Input and display product details using dynamic input prompts based on product name
name = input("Enter product name: ")
product_id = input(f"Enter {name} ID: ")
cost = input(f"Enter {name} cost: ")
dispatch_status = input(f"Enter {name} dispatch status: ")

print(f'''Product name: {name}
{name} ID: {product_id}
{name} cost: {cost}
{name} dispatch status: {dispatch_status}''')
