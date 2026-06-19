import enchant

d = enchant.Dict("en_US")
alphabet = "abcdefghijklmnopqrstuvwxyz0123456789,./?!"
numofletters = len(alphabet)


f = open("file-e-1.txt", "r")
lines = []
for line in f:
    line = line.strip()
    if line == "":
        continue
    words = line.split()
    lines.append(words)


def decrypt(text, s):
    result = ""
    for character in text:
        if character in alphabet:
            place = alphabet.index(character)
            newplace = (place - s) % numofletters
            result += alphabet[newplace]
        else:
            result += character
    return result

num = 1
for wordlist in lines:
    copy = wordlist.copy()
    longestwords = []


    count = 0
    while count < 4 and len(copy) > 0:
        biggest = ""
        for i in range(len(copy)):
            word = copy[i]
            if len(word) > len(biggest):
                biggest = word
        longestwords.append(biggest)
        if biggest in copy:
            copy.remove(biggest)
        count += 1

    print("\nline", num, ":", longestwords)

    shift = 0
    realest = []
    bestreal = []

    for s in range(len(alphabet)):
        checkword = []
        for w in longestwords:
            decrypted_word = decrypt(w, s)
            checkword.append(decrypted_word)

        real = []
        for x in checkword:
            if d.check(x):
                real.append(x)

        if len(real) > len(realest):
            realest = real
            shift = s

    if len(realest) > 0:
        wholeline = []
        for w in wordlist:
            word = decrypt(w, shift)
            wholeline.append(word)
        print("the shift for line", num, "=", shift)
        print("decrypted line:", " ".join(wholeline))
        print("english words:", realest)
    else:
        print("didn't find any key")

    num += 1

save = open("decryptedoutput.txt", "w")
num = 1
for wordlist in lines:
    copy = wordlist.copy()
    longestwords = []


    count = 0
    while count < 4 and len(copy) > 0:
        biggest = ""
        for i in range(len(copy)):
            word = copy[i]
            if len(word) > len(biggest):
                biggest = word
        longestwords.append(biggest)
        if biggest in copy:
            copy.remove(biggest)
        count += 1

    shift = 0
    realest = []

    for s in range(len(alphabet)):
        checkword = []
        for w in longestwords:
            decrypted_word = decrypt(w, s)
            checkword.append(decrypted_word)

        real = []
        for x in checkword:
            if d.check(x):
                real.append(x)

        if len(real) > len(realest):
            realest = real
            shift = s

    if len(realest) > 0:
        wholeline = []
        for w in wordlist:
            word = decrypt(w, shift)
            wholeline.append(word)

        save.write(f"\nline {num}:\n")
        save.write(f"shift: {shift}\n")
        save.write("decrypted: " + " ".join(wholeline) + "\n")
        save.write("english words: " + ", ".join(realest) + "\n")
    else:
        print("didn't find any key")
    num += 1
save.close()
print("\nit's written in the file")

