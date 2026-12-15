#need to work on this function to make it work properly. The current implementation has a few issues that need to be addressed:
def alternate_case(string):
       #my nME is bOB   --->   My NaMe Is BoB   
    
    for i , item in enumerate(string):
       if i % 2 ==0:
          item = item.upper()
          print(i, item)
          string[i] = item.upper()
        
    updated_string = "".join(string)
    return string
print(alternate_case("my name is bob"))  
           