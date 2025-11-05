import Lab3

print("Test_Lab3")


def test_bubble_sort_ascending():
    result = []
    input_arr = [34,343,"3sfd"]
    test_arr = [11, 12, 22, 25, 34, 64, 90]

    result = Lab3.bubble_sort(input_arr, Lab3.SORT_ASCENDING)
    if (result != 2 ):
        assert (result == test_arr)
    else:
        assert(result == 2 )

def test_bubble_sort_descending():
    result = []
    input_arr = []
    test_arr = [90, 64, 34, 25, 22, 12, 11]

    result = Lab3.bubble_sort(input_arr, Lab3.SORT_DESCENDING)
    if (result != 0 ):
        assert (result == test_arr)
    else:
        assert(result == 0 )

    

def test_bubble_sort_invalid():
    result = []
    input_arr = [64, 34, 25, 12, 22, 11, 90,345,345,345,345,345]

    result = Lab3.bubble_sort(input_arr, 3)

    if (result != 1 ):
        assert (result == test_arr)
    else:
        assert(result == 1 )