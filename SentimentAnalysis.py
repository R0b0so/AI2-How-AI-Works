from textblob import TextBlob
name = input("What is your name?")
print("hello", name)
sentence = input("How do you feel today?")
polarity = TextBlob(sentence).sentiment.polarity
if polarity == 0:
  print("Neutral")
  print(polarity)
elif polarity > 0.5:
  print("Very Positive")
  print(polarity)
elif polarity < 0:
  print("Negative")
  print(polarity)
else:
  print("Positive")
  print(polarity)