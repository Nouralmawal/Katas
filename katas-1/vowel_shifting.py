
"""
Task:Vowel Shift
Given a string of any length and a number, shift every vowel in the string that number of vowel positions in the alphabet. The final vowel in the strig wraps round and goes back to the beginning of the alphabet. For Example, in the string "hello", if each vowel was shift 1 vowel position 
to the right, the e would change to i, the o would change to u.

"""

string= "nour"
new_string=[]
def vowel_shift(str , num):
    vowels = ['a', 'e', 'i', 'o', 'u']
    for i in range(len(vowels)):
        print (vowels[i])
    for char in str:
        if char in vowels:
            for i in range(len(vowels) ):
                if char == vowels[i]:
                    if i+num >=len(vowels):
                        new_string.append(vowels[(i + num) % len(vowels)])
                    else:
                        new_string.append(vowels[i + num])
        elif char not in vowels:
            new_string.append(char)
    return ''.join(new_string)
print(vowel_shift(string, 2))

