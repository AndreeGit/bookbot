def get_num_words(str):
    return len(str.split())

def get_chars(str):
    result = {}
    for ch in str.lower():
        if ch in result:
            result[ch] += 1
        else:
            result[ch] = 1
    return result

def get_sorted_chars(dict):
    def sort_on(items):
        return items["num"]

    result = []
    for entry in dict:
        d = {}
        d["char"] = entry
        d["num"] = dict[entry]
        result.append(d)
    result.sort(reverse=True, key=sort_on)
    return result
    