RULE = 'Answer "yes" if the number is even, otherwise answer "no".'


def is_even(num_to_check):
    '''
    '''
    even_flag = False
    
    if num_to_check % 2 == 0:
        even_flag = True
    
    return even_flag