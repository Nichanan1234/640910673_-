product_list  = {}

def add_product(product_list, product_name, product_quantity):
    if product_name in product_list:
        product_list[product_name] += product_quantity
    else :
        product_list[product_name] = product_quantity
        
def show_product(product_list):
    for key in product_list:
        print(key + " : " + str(product_list[key]))

add_product(product_list, "Light Stick", 10)
add_product(product_list, "Photo Card", 5)
add_product(product_list, "Hair Band", 3)

show_product(product_list)