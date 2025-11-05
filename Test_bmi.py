import Lab2.bmi as bmi


def test_bmi_normal_weight():
    result = bmi.calculate_bmi(weight=65, height=1.73)
    assert (result == 0)
    print("expected result")

def test_bmi_over_weight():
    result = bmi.calculate_bmi(weight=100, height=1.73)
    assert (result == 1)
def test_bmi_under_weight():
    result = bmi.calculate_bmi(weight=5, height=1.73)
    assert (result == -1)



def main():
    test_bmi_normal_weight()
    test_bmi_over_weight()
    test_bmi_under_weight()


if __name__ == "__main__":
    main()