import math
import sys

# Error reporting
def reportError():
    print("Please enter a positive integer greater than 1")
    sys.exit()

# create list of primes up to n
def listPrimesByUpperBound(intUpperBound: int) -> list:
    if intUpperBound > 1:
        lPrimes = [2]
        intMaxPrime = max(lPrimes)
        bCandidateOverMax = False
        while intMaxPrime < intUpperBound:
            lCandidates = list(range(intMaxPrime+1,intMaxPrime**2))
            #test each candidate for inclusion criteria in lPrimes
            lPrimesNew = []
            for c in lCandidates:
                if c <= intUpperBound:
                    bComposite = False
                    for p in lPrimes[:len(lPrimes)-1]:
                        if c % p == 0:
                            bComposite = True
                            break
                    if bComposite == False:
                        lPrimesNew.append(c)
                else:
                    bCandidateOverMax = True
                    break
            if len(lPrimesNew) > 0:
                lPrimes.extend(lPrimesNew)
            if bCandidateOverMax:
                break
            else:
                intMaxPrime = max(lPrimes)
        return lPrimes
    else:
        return list(range(2,4))

# Factorize N using calculated test prime list
def factorizeN(intFactor: int, lPrimes: list) -> list:
    lFactors=[]
    intWorking = intFactor
    bPrimeWorking = False
    while not bPrimeWorking:
        if intWorking > 1:
            bFactorFound = False
            for p in lPrimes:
                if intWorking % p == 0:
                    bFactorFound = True
                    lFactors.append(p)
                    intWorking = int(intWorking / p)
                    break
            if not bFactorFound:
                bPrimeWorking = True
                lFactors.append(intWorking)
        else:
            bPrimeWorking = True
    return lFactors

# prime factorize user input N
print("Prime factorize integer n :")
sUserInput = input("n = ")
try:
    intUserInput = int(sUserInput)
except ValueError:
    reportError()
if intUserInput > 1:
    nTestPrimeUpperBound = math.floor(intUserInput**0.5)
    lTestPrimes = listPrimesByUpperBound(nTestPrimeUpperBound)
    if not lTestPrimes is None:
        lFactors = factorizeN(intUserInput,lTestPrimes)
    else:
        reportError()
    print(lFactors)
else:
    reportError()