import sys

def raw_material(bottles, grams):
    total = bottles * grams
    kg = total / 1000
    return kg

if __name__ == "__main__":
    bottles = int(sys.argv[1])
    grams = float(sys.argv[2])

    total = raw_material(bottles, grams)

    print("Number of Bottles:", bottles)
    print("Raw Material per Bottle:", grams)
    print("Total Raw Material in KG:", total)