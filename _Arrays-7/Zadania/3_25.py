# Program wykorzystuje moduł MyText do zliczenia słów oraz ich posortowania według długości i alfabetycznie.
import MyText

text = "An apple a day keeps the doctor away"
print("Text:", text)
print("Number of words:", MyText.word_count(text))
print("Words from the longest:", ",".join(MyText.words_longest_to_shortest(text)))
print("Words ordered alphabetically:", ",".join(MyText.words_alphabetical(text)))
