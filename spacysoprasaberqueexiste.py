# outro pacote de PLN, faz meio que a msm coisa que o nltk
# mas ele é bom porque é tudo dentro de um único pacote
# existem o spacy para outras línguas em https://spacy.io/models
import spacy 
nlp = spacy.load("en_core_web_sm")

# por exemplo, tokenização:
frase = nlp('Rafael is a very hard working man! He works at Google, in South America. He works very hard :D')
for token in frase: # vai indo de token em token (nesse caso, cada token é uma palavra) até terminar a frase
    print(token.text) # o atributo .text retorna o texto do respectivo token
    
# caso queira considerar cada frase, podemos usar sent ao invés de token
for sent in frase.sents:
    print(sent.text)
    
# a propriedade .is_stop retorna true se o token estiver na lista de stopwords
# stopwords são palavras muito comuns que, em muitos contextos, não carregam muito significado para análise, caso tenha esquecido
# remover ela serve para aumentar a eficiência e precisão de alguns sistemas
# ...não que vamos remover elas nesse momento
# vamos testar o .is_stop

for token in frase:
    print(f'{token.text} - {token.is_stop}')
    
# por sua vez, .is_alpha retorna true se o token for formado apenas por coisas do alfabeto
# vamos fazer outra frase pra isso ficar mais claro

frase2 = nlp("I was at the bus stop yesterday and I couldn't believe it! $9,99 a single bus ticket?! Where the fuck am I living? I was born in 1956 and since when are bus tickets this expensive?")

for token in frase2:
    print(f'{token.text} - {token.is_alpha}') # note que os números e os pontos dão false, enquanto as palavras dão true
    
# para lematizar, .lemma faz a lematização das palavras
# podemos lematizar frases inteiras

for token in frase2:
    print(f'{token.text} - {token.lemma_}')
    
for token in frase.sents:
   print(f'{token.text} - {token.lemma_}')
   
# por fim, o POS tagging, ou seja, a classificação gramatical das palavras
# usamos token.pos_ e token.tag_

for token in frase:
    print(f'{token.text} - {token.pos_} - {token.tag_}')