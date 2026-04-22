user_text = input("Tell me a little about yourself in a sentence or two.")
text = []
user_text = user_text.lower()
text.append(input("What is the first letter you would like us to track? ").lower())
text.append(input("What is the second letter you would like us to track? ").lower())
text.append(input("What is the third letter you would like us to track? ").lower())

print('\n')
print('Tracking your letter counts:')
track_first = user_text.count(text[0])
track_second = user_text.count(text[1])
track_third = user_text.count(text[2])

print(f'The first letter "{text[0]}" has a count of : {track_first}')
print(f'The second letter "{text[1]}" has a count of : {track_second}')
print(f'The third letter ""{text[2]}" has a count of : {track_third}')

print('\n')
print('Tracking word count:')

split_text = user_text.split()
print(f'Your entered text has a total of {len(split_text)} words!')

print('\n')
print('First and Last letters used:')
first_letter = user_text[0]
last_letter = user_text[-1]

print(f'The first letter is "{first_letter}" and last letter is "{last_letter}" in your entered data!')

print('\n')
print('Reversed order of text:')

split_text.reverse()
inverted_text = " ".join(split_text)
print(f'Your reversed text would look like this:\n{inverted_text}')

print('\n')
print('Did you used the word "Python"?')

python_present = ("python" in user_text)
dic = {True: "has", False: "does not have"}
print(f'Your sentence {dic[python_present]} the word "Python" in it!')
print('\n')
print('Thank you for learning more about your sentence structure!')


