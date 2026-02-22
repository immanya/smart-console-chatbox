intent_counter = {}

def update_stats(intent):
    if intent in intent_counter:
        intent_counter[intent] += 1
    else:
        intent_counter[intent] = 1