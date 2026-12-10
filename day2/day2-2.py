from collections import Counter

input = "oyoyryrrboorybovvyyrvvovryorvrbovoryovyvrryyyovrrovvryrorborobovoooyvybvrrbvvrrrobvvoooyorvbroyrryoboyvorvoyoyvrrvyroorvrrrovorvrrvrrrrrvbovbrvbyoryorrrorvbyoyvroororrroooobyrbrrobrvrrrrvooorobvrrovrovooryvyoobvvvrvvvyyroovrovrvbvrovbbyrrrorrbbvorbovyoovvbyoyyovrrrrbrvyrvyrvorrvryrorrrrvbrrvoryvrovyooyrvryrorbovrrvbryryoroboyooroooyyryorrvvryvooyovoboyovyryryyybyovrrvovooryyrryoboybvorrvrbbyvoyorovooyrobyrrryyooovvorvbobbryrrvvvorbrbvoorbrooroovboryvoryyyryobybbrrovoyvoryryrryrooooooyyrvvrvrrooovrvvryvyvrvoyorvyrbbbroyoyoooyroyyyoooryrryvryryvybrrrrbovvborvyyyvrvbvyyybyryryoyvvorvooooboorrooorrryvobbboyorrybrorvoyrrvryvoyrorboyryovoyoooorryrovrvvrrvrboobrvrvrvroobybyrryorvybvoyovrybyrroovrovrrovbyoroorvyvooooyrrooyovrrvborooroyyovbrroyvrbvyyvyoryyoovovoybrobryorovroyoorbvbyvyyrryorboyovoovybororrryvovvoryovoororvvryrrobrovyvovryvyovoryrryrvvvvybyrbyvvvybrrrrborororrrvvyvvorrybvvbyoyrrovrvvorvbrorrovrvrvoorovyvbyrbyboybbovorvborroovbryorvrrorrbvovororyrvyroovooyrbyvyrvvyrvryrvoyvoyyyrovvybyyrobrrrvrvyoorrbvrvyobbyvvyoyoyvryorrrororryvoryyoyvvvbvybrrybo"
hm={ "r":1, "o":2, "y":3, "g":4, "b":5, "v":6 }

example = "rybryb" #rrbbyy - 32


#get set of input
unique = set(example)

#get max diff of each combo in set but start with r
currmax = 0
maxDist= 0 # start with 
nextDest =""
here = "r" 
# need to remove r from list, WHAT IF NO R???? TODO
unique.remove("r")
while (unique):
    for each in unique:
        diff = hm[each] - hm[here]
        if diff > currmax:
            currmax = diff
            nextDest = each
    #before the next 
    # remove next dest
    # final += currmax + 6 * counter(example)[nextDest]
    # here = nextDest


## ORRRRR while getting new order multiply with counter value to get max distance at the same time
# to determine ordering

#generate new thing using number from counter to repeat
# final = ""
# for key in newOrder:
#     for each in range(Counter(example)[key]):
#         final += key
# print(final)

#count distance of maximized input

    