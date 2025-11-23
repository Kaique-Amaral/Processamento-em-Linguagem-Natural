import nltk
from nltk.tokenize import word_tokenize # importando o tokenizador de palavras
from nltk.tokenize import sent_tokenize # importando o tokenizador de frases

texto = 'Goku is a hero and he saved the earth! He is a hero in Dragon Ball since 1991.' # texto de exemplo

print(nltk.sent_tokenize(texto)) # tokenizando texto considerando frases como unidades. O 'sent' é de 'sentences'. Há duas frases.

print(word_tokenize(texto)) #tokenizando texto considerando palavras como unidades

# existe o tokenizer do twitter, que é ligeiramente diferente

from nltk.tokenize import TweetTokenizer

texto1 = "I'm very very veeeeryyyyy sorryyyyyyyy #ifuckedup #betterlife @barneys :P :D XD"

print(word_tokenize(texto1))
TwitterTokenizer = TweetTokenizer()
print(TwitterTokenizer.tokenize(texto1))
TwitterTokenizer2 = TweetTokenizer(strip_handles=True, reduce_len=True)
print(TwitterTokenizer2.tokenize(texto1))