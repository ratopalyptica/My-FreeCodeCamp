def permute_string(text, prefix=""):
    if text == None or len(text) == 0:
        return [prefix]
    
    permuted = []

    for i in range(len(text)):
        permutable = prefix + text[i]
        not_permuted_yet = text[:i]+text[i+1:]
        one_permute = permute_string(not_permuted_yet, permutable)
        permuted.extend(one_permute)
    return list(set(permuted))


print(permute_string("cat"))
print(permute_string('fcc'))