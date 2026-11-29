import time
print("Did you know your brain can read text that is completely messed up?")
time.sleep(2)
print("Really!")
time.sleep(2)
text=input("Input text here and we'll mess it up so that you can try! (Please input at least two to three sentences): ")

vowels="aeiouAEIOU"
print("".join(char for char in text if char not in vowels)) #https://www.w3schools.com/python/ref_string_join.asp for .join()
    