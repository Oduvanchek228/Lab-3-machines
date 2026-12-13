# word - исходная строка, rules - правила подстановки (список из кортежей вида [("0", "_"), ("1", "|")])
def markov(word, rules):
    replaced = True
    while replaced:
        replaced = False

        for old, new in rules:
            if old in word:
                word = word.replace(old, new, 1)
                replaced = True

    return word
