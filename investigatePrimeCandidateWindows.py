def listPrimes(userInput: int) -> list:
    try:
        n = int(userInput)
    except ValueError:
        return
    if n >= 0:
        if n == 0:
            return []
        else:
            # User is asking for > 0 primes, so create a list with 2 as the first prime by definition (excl. 1 as a prime)
            lPrimes = [2]
            k = 1
            while k < n:
                bEmpty = False
                intMaxPrime = max(lPrimes)
                lCandidates = list(range(intMaxPrime+1,intMaxPrime**2))
                #test each candidate for inclusion criteria in lPrimes
                lPrimesNew = []
                for c in lCandidates:
                    bComposite = False
                    for p in lPrimes[:len(lPrimes)-1]:
                        if c % p == 0:
                            bComposite = True
                            break
                    if bComposite == False:
                        lPrimesNew.append(c)
                        k = k + 1
                        if k == n:
                            break
                if len(lPrimesNew) > 0:
                    lPrimes.extend(lPrimesNew)
                    print(f"Candidate window between {intMaxPrime+1} and {intMaxPrime**2-1} contains primes")
                else:
                    bEmpty = True
                    print(f"Candidate window between {intMaxPrime+1} and {intMaxPrime**2-1} contains no primes")
                    break
            return lPrimes
    else:
        return
# execute program with a function call
print("List the nth prime:")
nPrimes = input("n = ")
outputVal = listPrimes(nPrimes)
if outputVal is None:
    print("Please enter a non-negative integer.")
else:
    print(outputVal[-1:])