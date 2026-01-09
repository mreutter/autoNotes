""" def get_difference(): # Gets changed lines    
    # Track addition, deletion, update, move (ignore)

    #Convert to dictionairy
    line_to_index_old_state = {}
    for i in range(len(old_state)):
        if line_to_index_old_state[old_state[i]] == None:
            line_to_index_old_state[old_state[i]] = []
        line_to_index_old_state[old_state[i]].append(i)

    changes = []

    for i in range(len(new_state)):
        current_line = new_state[i]
        old_state_occurence = line_to_index_old_state[current_line]
        if old_state_occurence == None or old_state_occurence == []:
            changes.append(current_line)
        else:
            is_changed = True
            for u in range(old_state_occurence):
                if old_state_occurence[u] == i:
                    old_state_occurence.remove(u)
                    is_changed = False
                    break
            if is_changed:
                changes.append(current_line)
 """


#Prevent out of bounds access for array
def safe_access(array, index):
    length = len(array)
    return array[max(min(index, length - 1), 0)]

def outer_join(a, b):
    b_dict = {}
    for i in b:
        b_dict[i] = True
    c = []
    for i in a:
        if(not b_dict.__contains__(i)):
            c.append(i)
    return c

def get_difference():
    old_state.append("EOF")
    new_state.append("EOF")

    max_length = max(len(old_state), len(new_state))

    addition = []
    deletion = []

    lcl = 0 # Last common line
    nss = 0 # New state shift
    oss = 0 # Old state shift
    gap = 0 

    ns_el = "" # New state equal line
    os_el = "" # Old state current line

    ns_cl = "" # New state current line
    os_cl = "" # Old state current line

    nsi = 0 # New state index
    osi = 0 # Old state index

    #Convert to dictionairy
    line_to_index_old_state = {}
    for i in range(len(old_state)):
        if not line_to_index_old_state.__contains__(old_state[i]):
            line_to_index_old_state[old_state[i]] = []
        line_to_index_old_state[old_state[i]].append(i)

    i = 0
    while i < max_length: #  nsi < max_length and osi < max_length:
        nsi = lcl + nss 
        ns_el = safe_access(new_state, nsi)

        osi = lcl + oss
        os_el = safe_access(old_state, osi)

        #Match
        if(os_el == ns_el):
            lcl += 1
            gap = 0

        #No Match
        else:
            os_cl = safe_access(old_state, osi + gap)
            ns_cl = safe_access(new_state, nsi + gap)
            gap += 1

            

        i += 1

"""
def get_difference():
    old_state.append("EOF")
    new_state.append("EOF")

    max_length = max(len(old_state), len(new_state))

    addition = []
    deletion = []

    lcl = 0 # Last common line
    nss = 0 # New state shift
    oss = 0 # Old state shift
    gap = 0 

    ns_el = "" # New state equal line
    os_el = "" # Old state current line

    ns_cl = "" # New state current line
    os_cl = "" # Old state current line

    nsi = 0 # New state index
    osi = 0 # Old state index
    i = 0
    while nsi < max_length and osi < max_length:
        nsi = lcl + nss 
        ns_el = safe_access(new_state, nsi)

        osi = lcl + oss
        os_el = safe_access(old_state, osi)

        #Match
        if(os_el == ns_el):
            lcl += 1
            gap = 0

        #No Match
        else:
            os_cl = safe_access(old_state, osi + gap)
            ns_cl = safe_access(new_state, nsi + gap)
            gap += 1
            
            # Add change
            if(ns_cl != "EOF"):
                addition.append(ns_cl)
            if(os_cl != "EOF"):
                deletion.append(os_cl)

            #Detected Deletion
            if(ns_el == os_cl):
                print("Deletion detected at "+ns_el)
                print(outer_join(deletion, addition))
                deletion.clear()
                oss += gap - 1
                gap = 0

            #Detected Addition
            elif(os_el == ns_cl):
                print("Addition detected at "+os_el)
                print(outer_join(addition, deletion))
                addition.clear()
                nss += gap - 1
                gap = 0

            elif(os_cl == ns_cl):
                print("Update detected"+ns_el)
                print(outer_join(deletion, addition))
                addition.clear()
                deletion.clear()
                oss += gap - 1
                nss += gap - 1
                gap = 0
        i += 1
"""