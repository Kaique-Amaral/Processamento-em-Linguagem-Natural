import nltk
# baixe os recursos para o funcionamento do "tagging", ou seja, da classificação de palavras
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('maxent_ne_chunker_tab')
nltk.download('words')

texto = 'Rafael is working at Google in South America'

print(nltk.ne_chunk(nltk.pos_tag(nltk.word_tokenize(texto))))
# primeiro você tokeniza
# depois você faz o tagging
# e o chunk eu n sei praqq serve

# lista de significado das tags: https://www.guru99.com/pos-tagging-chunking-nltk.html
# mas os básicos: VBZ = Verbo no presente na terceira pessoa do singular, IN = Preposição/Conjunção Subordinada

