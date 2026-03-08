def separate_letters_and_numbers(s):
    # create a set for letters and numbers
    set_letters = set('qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM')
    set_numbers = set('1234567890')
    # declare and init string to return
    new_s = s[0]
    # declare and init previous character
    prev_char = s[0]
    # iterate over each character of s
    for char in s[1:]:
        # check if previous and actual characters are letters and update str to return
        if prev_char in set_letters and char in set_letters: new_s += char
        # check if previous and actual characters are numbers and update str to return
        elif prev_char in set_numbers and char in set_numbers: new_s += char
        # update str to return
        else: new_s += '-' + char
        # update preV char for next iteration
        prev_char = char
    return new_s

if __name__ == '__main__':
    print(separate_letters_and_numbers("ABC123"))
    print('--------')
    print(separate_letters_and_numbers("Route66"))
    print('--------')
    print(separate_letters_and_numbers("H3LL0W0RLD"))
    print('--------')
    print(separate_letters_and_numbers("a1b2c3d4"))