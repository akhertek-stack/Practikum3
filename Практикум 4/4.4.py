with open('input4.txt', 'r') as f:
    with open('output4.txt', 'w') as f2:
        for s in f:
            if len(s.rstrip('\n')) > 20:
                f2.write(s)
