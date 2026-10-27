def valid_address_verification(address):

    if address == "":
        return False

    dot_count = 0
    nb_count = 0
    for i in range(len(address)):

        nb_count += 1
        
        if address[i] == ".":
            dot_count += 1
            nb_count = 0
        elif address[i] != "." and address[i] not in "0123456789":
            return False

        if i+1<len(address) and address[i] == "." and address[i+1] == ".":
            return False

        if nb_count > 3:
            return False    

    if dot_count == 3 and address[len(address)-1] != "." and address[0] != ".":
        return True

    return False


def valid_port_verification(port):

    if port<0 or port>65535:
        return False

    return True