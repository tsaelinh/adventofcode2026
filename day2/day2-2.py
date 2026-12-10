from collections import Counter

input = "oyoyryrrboorybovvyyrvvovryorvrbovoryovyvrryyyovrrovvryrorborobovoooyvybvrrbvvrrrobvvoooyorvbroyrryoboyvorvoyoyvrrvyroorvrrrovorvrrvrrrrrvbovbrvbyoryorrrorvbyoyvroororrroooobyrbrrobrvrrrrvooorobvrrovrovooryvyoobvvvrvvvyyroovrovrvbvrovbbyrrrorrbbvorbovyoovvbyoyyovrrrrbrvyrvyrvorrvryrorrrrvbrrvoryvrovyooyrvryrorbovrrvbryryoroboyooroooyyryorrvvryvooyovoboyovyryryyybyovrrvovooryyrryoboybvorrvrbbyvoyorovooyrobyrrryyooovvorvbobbryrrvvvorbrbvoorbrooroovboryvoryyyryobybbrrovoyvoryryrryrooooooyyrvvrvrrooovrvvryvyvrvoyorvyrbbbroyoyoooyroyyyoooryrryvryryvybrrrrbovvborvyyyvrvbvyyybyryryoyvvorvooooboorrooorrryvobbboyorrybrorvoyrrvryvoyrorboyryovoyoooorryrovrvvrrvrboobrvrvrvroobybyrryorvybvoyovrybyrroovrovrrovbyoroorvyvooooyrrooyovrrvborooroyyovbrroyvrbvyyvyoryyoovovoybrobryorovroyoorbvbyvyyrryorboyovoovybororrryvovvoryovoororvvryrrobrovyvovryvyovoryrryrvvvvybyrbyvvvybrrrrborororrrvvyvvorrybvvbyoyrrovrvvorvbrorrovrvrvoorovyvbyrbyboybbovorvborroovbryorvrrorrbvovororyrvyroovooyrbyvyrvvyrvryrvoyvoyyyrovvybyyrobrrrvrvyoorrbvrvyobbyvvyoyoyvryorrrororryvoryyoyvvvbvybrrybo"
hm={ "r":1, "o":2, "y":3, "g":4, "b":5, "v":6 }

example = "rybryb" #rrbbyy - 32


#get set of input
unique = list(set(example))

#get max diff of each combo in set but start with r
currmax = 0
final= Counter(example)["r"] * 6
print("initial final", final)
nextDest = ""
here = "r" 
for perHere in unique: #what to do per here
    print("perhere", perHere)
    # if perHere == "r":
    #     unique.remove("r")
    #     continue
    for each in unique: #finding max between here and rest of list
        diff = hm[each] - hm[here]
        if diff <= 0:
            diff += 6
        print("diff", diff)
        print(each)
        print(here)
        if diff > currmax:
            currmax = diff
            nextDest = each
        print("currmax", currmax)
        print(nextDest)
    #before the next here
    # remove next dest
    unique.remove(nextDest) #what if not there??? TODO
    print("unique after remove", unique)
    final += currmax + (6 * Counter(example)[nextDest])
    here = nextDest
    print("next here:", here)
print("final unqiue", unique)
print(final + 6 * Counter(example)[unique[0]])


## ORRRRR while getting new order multiply with counter value to get max distance at the same time
# to determine ordering

#generate new thing using number from counter to repeat
# final = ""
# for key in newOrder:
#     for each in range(Counter(example)[key]):
#         final += key
# print(final)

#count distance of maximized input

    