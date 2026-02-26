from sys import argv

# this part of code is so long because while I was writing this part of code I didn't know strip() existed
def splitter(text):#split text into individual words and remove punctuation
    text = text.lower()
    text = text.replace("\n", " ")
    punc0= ["...", "!" , "?", "."]
    text3 =[]# list to store cleaned words
    alph = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    punc = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':',
            ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~']
    for k in punc0:# replaces sentence ending punctuation with spaces
        text = text.replace(k," ")
    text2 = text.split(" ")
    for j in text2:
        # Remove punctuations until there is no punctuation left at the end or start to remove or lenght or word is 1 or 0
        while (len(j) > 1) and (j[-1] in punc or j[0] in punc) :
            if j[-1] in punc:
                j = j[:-1]
            if j[0] in punc:
                j = j[1:]
        if len(j) == 0:#pass empty items
            continue
        if len(j) == 1:#pass items without letter
            if j not in alph:
               continue
        text3.append(j)
    return text3,len(text3)

def sentenceCounter(text):
    punc0= ["...", "!" , "?", "."]#Sentence-ending punctuations
    for k in punc0:#Sentence-ending punctuations
       text = text.replace(k,"**101assignment101**")
    text2 = text.split("**101assignment101**")
    for j in text2:
        if len(j) == 0:# Remove empty sentences
            text2.remove(j)
    return len(text2)

def Freqfinder(text):#Function to calculate how many times words repeat
    dof= {} #DictioanaryOfWords
    words = splitter(text)[0]#Get cleaned words
    for j in words:
        if j not in dof:
            dof.update({j:1})
        else:
            dof[j]+=1
    return dof

def freqratio(text):# function to calculate the frequency ratio for each word
    list1 = splitter(text)[0]
    total =splitter(text)[1]
    dict1 =Freqfinder(text)
    dict2 = dict1.copy()
    for word in list1:
        dict2.update({word: float(f"{((dict1[word]) / total)}")})
    return dict2


def AvaragePerSentence(text1,text2):
    value1 = splitter(text1)[1]# Total word count
    value2 = sentenceCounter(text2)# Total sentence count
    return f"{(value1 / value2):.2f}"

def TotalCharacter(text):
    text1=list(text)
    return (len(text1))

# Function to count total characters(just words)
def TotalCharacterJletter(text):
    realtotal =[]
    list1= splitter(text)[0]
    for i in list1:
        realtotal = realtotal + list(i)
    return len(realtotal)

def LongestShortest(text):
    result1 = ""
    result2 = ""
    dict1 = freqratio(text)# Get word frequency of words
    list1 = splitter(text)[0]# Get cleaned words
    list1 = list(set(list1)) # Remove repetitive words
    list1.sort(key=len)
    Shortest = []
    Longest = []
    i = 0
    Longest.append(list1[-1])
    Shortest.append(list1[0])
    while len(list1[0]) == len(list1[1 + i]):# Add words with the same length as the shortest
        Shortest.append(list1[1 + i])
        i +=1
    while len(list1[-1]) == len(list1[-2 - i]):
        Longest.append(list1[-2 - i])
        i+=1
    # sort words by frequency and alphabet
    Shortest = sorted(Shortest,key = lambda word: (-dict1[word],word))
    Longest =  sorted(Longest,key = lambda word: (-dict1[word],word))
    #if else statement used to give different results based on number of outputs
    if len(Shortest) == 1:
        for i in Shortest:
            result1 += (f"{i:25}({dict1[i]:.4f})")
    else:
        for i in Shortest:
            result1 += (f"\n{i:25}({dict1[i]:.4f})")
    if len(Longest) == 1:
        for y in Longest:
            result2 += (f"{y:25}({dict1[y]:.4f})")
    else:
        for y in Longest:
            result2 += (f"\n{y:25}({dict1[y]:.4f})")
    return result1,result2


def freqsort(text):
    result = ""
    list1 = splitter(text)[0]# Get cleaned words
    list2 =list(set(list1))# Get cleaned words
    dict1 = freqratio(text)# Get cleaned words
    list2.sort(reverse=True)
    sortedlist =sorted(list2,key = lambda word: (dict1[word]))
    sortedlist.reverse()
    for word in sortedlist:
        result += (f"{word:24}: {dict1[word]:.4f}\n")
    return result


def main():
    input=argv[1]
    output=argv[2]
    with open(input,'r') as file:
       w1 = file.read()
    f = open(output, 'w')
    f.write(f"{'Statistics about '+ input :24}:\n")
    f.write(f"{'#Words':23} : { splitter(w1)[1]}\n")
    f.write(f"{'#Sentences':23} : {sentenceCounter(w1)}\n")
    f.write(f"{'#Words/#Sentences ':23} : {AvaragePerSentence(w1,w1)}\n")
    f.write(f"{'#Characters':23} : {TotalCharacter(w1)}\n")
    f.write(f"{'#Characters (Just Words)'}: {TotalCharacterJletter(w1)}\n")
    # if else statement used to give different results based on number of outputs
    if len(LongestShortest(w1)[0].split("\n")) <2:
        f.write(f"{'The Shortest Word':23} : {LongestShortest(w1)[0]}\n")
    else:
        f.write(f"{'The Shortest Words':23} :{LongestShortest(w1)[0]}\n")
    if len(LongestShortest(w1)[1].split("\n")) <2:
        f.write(f"{'The Longest Word':23} : {LongestShortest(w1)[1]}\n")
    else:
        f.write(f"{'The Longest Words':23} :{LongestShortest(w1)[1]}\n")
    # clean the last newline so output will match samples
    text= freqsort(w1).rstrip('\n')
    f.write(f"{'Words and Frequencies':23} :\n{text}")
main()