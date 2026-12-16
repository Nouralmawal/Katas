"""
Task:
Write a function called alternate_case that takes a string and returns 
the string with alternating upper and lower
"""
"""how does ''.join(string_list) work?

"""
def alternate_case(string):
       #my name is bob   --->   My Name Is Bob   
    string_list=[]
    for i , char in enumerate(string):
        if char!= " " and i%2==0:
           char = char.upper()
           string_list.append(char)
        elif char!= " " and i%2!=0:
               char = char.lower()
               string_list.append(char)
        elif char== " ":
            string_list.append(char)
       # so far we have a list of characters with the correct case
       #['M', 'y', ' ', 'n', 'A', 'm', 'E', ' ', 'I', 's', ' ', 'b', 'O', 'b']
       # now we need to join the list back into a string
    # ''.join(string_list) will join the list of characters into a string with no separator   
    string_list = ''.join(string_list)    
         
    return string_list
print(alternate_case("my name is bob"))  
           