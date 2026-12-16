"""
Write a function called count_veg that takes a list of vegetables and a string 
naming a type of vegetable. It should return the total quantity of that type of vegetable in the list.

Vegetable types can be root, leaf, legume, bulb or brassica.
"""
count_veg = {
    "Parsnip": {"type": "root", "quantity": 4},
    "Broccoli": {"type": "brassica", "quantity": 1},
    "Carrot": {"type": "root", "quantity": 5},
    "Onion": {"type": "bulb", "quantity": 3},
    "Chard": {"type": "leaf", "quantity": 3},
    "Runner beans": {"type": "legume", "quantity": 8}
}
def count_vegetables(veg_dict, veg_type):
    total=0
    for veg_dictinary , veg_info in veg_dict.items():
        if veg_info["type"] == veg_type:
            total += veg_info["quantity"]
    return total
print (count_vegetables(count_veg,'bulb'))

     
        
        