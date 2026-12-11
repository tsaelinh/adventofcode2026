from collections import Counter

input = "oyoyryrrboorybovvyyrvvovryorvrbovoryovyvrryyyovrrovvryrorborobovoooyvybvrrbvvrrrobvvoooyorvbroyrryoboyvorvoyoyvrrvyroorvrrrovorvrrvrrrrrvbovbrvbyoryorrrorvbyoyvroororrroooobyrbrrobrvrrrrvooorobvrrovrovooryvyoobvvvrvvvyyroovrovrvbvrovbbyrrrorrbbvorbovyoovvbyoyyovrrrrbrvyrvyrvorrvryrorrrrvbrrvoryvrovyooyrvryrorbovrrvbryryoroboyooroooyyryorrvvryvooyovoboyovyryryyybyovrrvovooryyrryoboybvorrvrbbyvoyorovooyrobyrrryyooovvorvbobbryrrvvvorbrbvoorbrooroovboryvoryyyryobybbrrovoyvoryryrryrooooooyyrvvrvrrooovrvvryvyvrvoyorvyrbbbroyoyoooyroyyyoooryrryvryryvybrrrrbovvborvyyyvrvbvyyybyryryoyvvorvooooboorrooorrryvobbboyorrybrorvoyrrvryvoyrorboyryovoyoooorryrovrvvrrvrboobrvrvrvroobybyrryorvybvoyovrybyrroovrovrrovbyoroorvyvooooyrrooyovrrvborooroyyovbrroyvrbvyyvyoryyoovovoybrobryorovroyoorbvbyvyyrryorboyovoovybororrryvovvoryovoororvvryrrobrovyvovryvyovoryrryrvvvvybyrbyvvvybrrrrborororrrvvyvvorrybvvbyoyrrovrvvorvbrorrovrvrvoorovyvbyrbyboybbovorvborroovbryorvrrorrbvovororyrvyroovooyrbyvyrvvyrvryrvoyvoyyyrovvybyyrobrrrvrvyoorrbvrvyobbyvvyoyoyvryorrrororryvoryyoyvvvbvybrrybo"
hm={ "r":1, "o":2, "y":3, "g":4, "b":5, "v":6 }

example = "rybryb" #rrbbyy - 32


#turn into list so we can iterate and change size at the same time
unique = list(example)

#get max diff of each combo in set but start with r
currmax = 0
final= (Counter(example)["r"]-1) * 6 if "r" in unique else 0
nextDest = ""
here = "r" 

for each in example:
    diff = hm[each] - hm[here]
    if diff <= 0:
        diff += 6
        print(diff)
    if diff > currmax:
        currmax = diff
        nextDest = each
        unique.remove(nextDest)
    here = each
    print("here", here)
print(unique)

# while unique:
#     print("list before", unique)
#     for each in unique:
#         print("EACH", each)
#         print("HERE", here)
#         diff = hm[each] - hm[here]
#         print(hm[each])
#         print(hm[here])
#         print(diff)
#         if diff <= 0:
#             diff += 6
#         print("if neg diff", diff)
#         if diff > currmax:
#             print("diff > currmax", diff, currmax)
#             currmax = diff
#             print("changing currmax to new diff", currmax)
#             nextDest = each
#             print("changed nextDest to new each", nextDest)
#     unique.remove(nextDest)
#     print("before final", final)
#     print("before currmax", currmax)
#     print(Counter(example)[nextDest]-1)
#     print("before multi", 6 * (Counter(example)[nextDest]-1))
#     final += currmax + (6 * (Counter(example)[nextDest]-1))
#     print("after multi", 6 * (Counter(example)[nextDest]-1))
#     print("after", currmax)
#     print("after final", final)
#     print("before here", here)
#     print("before nextDest", nextDest)
#     here = nextDest
#     print("after here", here)
#     print("after nextDest", nextDest)
#     print("before currmax", currmax)
#     currmax = 0
#     print("after currmax", currmax)
#     print("list", unique)
#     if len(unique) == 1:
#         diff = hm[here] - hm[unique[0]]
#         print("final diff", diff)
#         print("final final distance", 6 * Counter(example)[unique[0]]-1)
#         final += diff + (6 * Counter(example)[unique[0]]-1) if diff < 0 else (diff + 6)+ (6 * Counter(example)[unique[0]]-1)
        
#         break
# print(final)


## ORRRRR while getting new order multiply with counter value to get max distance at the same time
# to determine ordering

#generate new thing using number from counter to repeat
# final = ""
# for key in newOrder:
#     for each in range(Counter(example)[key]):
#         final += key
# print(final)

#count distance of maximized input

    