#pick up the words with first and last character matching
def function1(words):
    counter = 0
    new_list = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            counter = counter + 1
            new_list.append(word)
    print("list of words found\n",new_list)
    return counter 
count = function1(['87923','sos','dad','mom'])
print("number of words found:", count)
