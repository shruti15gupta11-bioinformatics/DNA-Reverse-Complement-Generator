dna = input("Enter DNA Sequence: ").upper()

complement = {
    "A": "T",
    "T": "A",
    "G": "C",
    "C": "G"
}

reverse_complement = ""

for nucleotide in reversed(dna):
    reverse_complement += complement[nucleotide]

print("Reverse Complement:", reverse_complement)