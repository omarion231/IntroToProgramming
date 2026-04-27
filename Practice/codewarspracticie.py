def triple_trouble(one, two, three):
    return any(one[i] == one[i + 1] == one[i + 2] == two[j] == two[j + 1] == two[j + 2] == three[k] == three[k + 1] == three[k + 2]
               for i in range(len(one) - 2)
               for j in range(len(two) - 2)
               for k in range(len(three) - 2))