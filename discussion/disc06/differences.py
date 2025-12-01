def differences (t):
    t_list = list(t)
    for i in range(len(t_list) - 1):
        yield t_list [i+1] - t_list[i]