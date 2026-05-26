import random
import numpy as np

ENCODING_BASIS = {"A":0,"C":1,"T":2,"G":3}
ENCODING_SPECIES = {0:"Heliconius erato",1:"Heliconius melpomene",2:"Heliconius sara"}

AMBI = ["N","R","Y","W","S","K","B","D","H","V","M"]
MAPPING_BASIS = {
    "N": ["A","T","C","G"],
    "R": ["A","G"],
    "Y": ["C","T"],
    "W": ["A","T"],
    "S": ["C","G"],
    "K": ["G","T"],
    "B": ["C","G","T"],
    "D": ["A","G","T"],
    "H": ["A","C","T"],
    "V": ["A","C","G"],
    "M": ["A","C"]
}

def creating_visual_rep(X, W=16, L=650, s=10):
    encoded_seq = []
    windows = []
    filas = []
    for B in X:
        encoded_seq.append(ENCODING_BASIS[B])
    
    sqr_W = int(W**0.5)
    for i in range(0,len(encoded_seq)-W+1,s):
        windows.append(np.array(encoded_seq[i:i+W]).reshape(sqr_W,sqr_W))

    dim_final = int(len(windows)**0.5)

    for i in range(0,len(windows),dim_final):
            fila = windows[i:i+dim_final]
            n_fila = i // dim_final

            if n_fila %2 == 1:
                fila = fila[::-1]

            filas.append(np.hstack(fila))
    
    final_M = np.vstack(filas)

    img = final_M/3.0

    return img
  

def random_imputation(X):
    # Given a sequence X, replace any ambiguous bases with a random choice from the possible bases they represent.
    L = []
    for j in range(len(X)):
        if X[j] in AMBI:
            L.append(random.choice(MAPPING_BASIS[X[j]]))
        else:
            L.append(X[j])
    return "".join(L)


def preprocessing_seq(seq):

    if len(seq) > 600:

        # limit the length of the sequence to 650 (standard COI sequence length)
        if len(seq) > 650:
            seq = seq[:650]

        # pad the sequence with "N" to reach a length of 650
        if len(seq) < 650:
            seq = seq + "N"*(650-len(seq))
        
        # Eliminate any characters that are not A, T, C, G (i.e ambiguous bases)
        seq = random_imputation(seq)
        
        return seq
    else:

        return -1