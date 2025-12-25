import itertools

def generate_wordlist(inputs, years):
    wordlist = set()

    for word in inputs:
        wordlist.update([
            word,
            word.lower(),
            word.upper(),
            word.capitalize(),
            word.replace("a", "@").replace("e", "3").replace("o", "0")
        ])

    for combo in itertools.permutations(inputs, 2):
        wordlist.add("".join(combo))

    for word in list(wordlist):
        for year in years:
            wordlist.add(word + year)
            wordlist.add(year + word)

    return sorted(wordlist)
