
def test_logic(test_id, reset, enable, input_a, input_b):
    print("\nTest:", test_id)

    inputs = [reset, enable, input_a, input_b]

    # Check whether all inputs are present and binary
    if any(value is None for value in inputs):
        print("Observed: INVALID - Missing input")
        return "INVALID"

    if any(value not in (0, 1) for value in inputs):
        print("Observed: INVALID - Inputs must be 0 or 1")
        return "INVALID"

    # Logic equation: Y = NOT(reset) AND enable AND input_a AND input_b
    output = (1 - reset) & enable & input_a & input_b

    print("Observed output Y =", output)
    return output


# Test 1: Normal input
test_logic("T01", 0, 1, 1, 1)

# Test 2: Missing input
test_logic("T02", 0, 1, None, 1)

# Test 3: Invalid input
test_logic("T03", 0, 1, 2, 1)
