# All vanity plates must start with at least two letters.”
# “… vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
# “Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”



def is_valid(text: str) -> bool:
    if len(text) > 6  or len(text) < 2:
        return False

    int_found = False
    for n in range(len(text)):
        if text[n] in ",. !":
            return False
        if text[n].isalpha() and int_found:
            return False
        elif text[n].isdigit():
            if int(text[n]) == 0 and not int_found:
                return False
            int_found = True

    return True

# print(is_valid("aaa 22"))

# if 2 > len(text) > 6
# found = False

def strips(s):
    res = ""
    for x in s:
        if x.isalpha():
            if x.isspace():
                continue
            res += x
            
    return res
print(strips("   \n  Abayomi Jude    \t\n   "))