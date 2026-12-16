
"""
Task:Vowel Shift
Given a string of any length and a number, shift every vowel in the string that number of vowel positions in the alphabet. The final vowel in the strig wraps round and goes back to the beginning of the alphabet. For Example, in the string "hello", if each vowel was shift 1 vowel position 
to the right, the e would change to i, the o would change to u.

"""

string= "hello"
new_string=[]
def vowel_shift(str):
    vowels = ['a', 'e', 'i', 'o', 'u','a']
    for char in str:
        if char in vowels:
            for i in range(len(vowels) - 1):
                if char == vowels[i]:
                    new_string.append(vowels[i + 1])
        elif char not in vowels:
            new_string.append(char)
    return ''.join(new_string)
print(vowel_shift(string))

