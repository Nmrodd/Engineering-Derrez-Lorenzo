


########## DAY02 ##########
# 
# PART 1 


# for each letter in sequence_given: 
#   Read the program and increment the distance while the read input is <> to the current_letter
#   when it's equal to the current_letter : read the other letter in sequence_given

with open("input.txt") as f:
    lignes = f.read().strip().splitlines()


def calc_distance(sequence_given):
    motif = "roygbv"
    length_motif = len(motif)

    dist = 0
    idx_motif = 0 # on démarre sur le 'r'

    idx_curr_letter = 0
    length_seq = len(sequence_given)

    while idx_curr_letter < length_seq:

        # on avance toujours d'au moins 1 pas (sinon "bb" compterait 0)
        idx_motif += 1
        if idx_motif == length_motif:
            idx_motif = 0    # retour au début du motif
        dist += 1

        # puis on avance tant qu'on n'est pas sur la bonne couleur
        while motif[idx_motif] != sequence_given[idx_curr_letter]:
            idx_motif += 1
            if idx_motif == length_motif:
                idx_motif = 0
            dist += 1

        idx_curr_letter += 1

    return dist


# vérif avec l'exemple de l'énoncé
# print(calc_distance("obbvb"))   
# print(calc_distance(lignes[0]))



######## PART 2 ##########


