import io
f = open("words.txt", 'r')

content = f.read()

f.close()

def Wcomment():
    # count=0
    # count +=len(content.split())
    # print(content.split(), "count:")
    # return count
    return 0
def wordCount():
    return len(content.split())


def Scomment():
#---------------------------------------------------------------------------------------------
 # for line in content:  #here i didnt know that i was literally going through characters
   #      print(line, " 16")
    # for word in content.split():
    #     #every sentence ends with one of the ?., so Looping through all the words and l
    #     print(word)
    #     count+= word.count('?')
    #     count+= word.count('!')
    #     count+= word.count('.')
    # if word.endswith("..."): 
    #      count-=1
    # print(count)
    return 0
def sentenceCount():
    count = 0
    characters = "?!.;"
    for ch in characters: #looping though each character and seeing how many of them exist in our string/file
         count += content.count(ch)
         if  ch == "." and "..." in content: 
              
              count-= 2* content.count("...") #everytime you see ... count it as one
    return count

#print( wordCount(), ": word count", sentenceCount(), ": sentence count")


def syllable(): 
    count = 0
    vowels="aeiouAEIOU"
    words =content.split()
    previous_char_vowel = False #for consecutive vowel
    for w in words: #taking 1 word at a time
        w = w.strip("!.,") #removing any unncessary characters
        if len(w) <= 3: #if les or equal to 3 add 1 syllable
            count+=1
            print(w, "adding")

        else:
            for char in w: #go through each character
                if char in vowels: #if a e i o u
                    if previous_char_vowel == False: #to avoid tools counted as 2 syllabel
                        count+=1
                        print(char," in", w, "adding")
                        previous_char_vowel = True
                else: previous_char_vowel = False


            #iff ends with these things count -1
            #if w.endswith("ed") or w.endswith("es") or (w.endswith("e") and not w.endswith("le")):
            if w.endswith("ed") or w.endswith("es") or w.endswith("e"):
               
                        count-=1
                        print(w[-2], " in", w , "subtracting")

            #but if it's le add 1 back in
            if w.endswith("le"):
                count +=1
                print("ending with le" "adding")

        previous_char_vowel = False
    
    return count


def fFunction(word, sentence, syllable):
    if sentence ==0 or word==0: 
        return False
    return 206.835-1.015 * (word/sentence)- 84.6 *(syllable/word)

def gFunction(word, sentence, syllable):
   return 0.39 * (word/sentence)+ 11.8 *(syllable/word)-15.59

print(syllable(), fFunction(wordCount(), sentenceCount(), syllable()))



