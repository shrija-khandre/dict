# Aim: To check whether a dictionary contains
# a specific key-value pair using assert.

def check_dictionary(data):
    assert "name" in data and data["name"] == "Python", \
        "Required key-value pair is missing"

    return "Dictionary is valid"


print(check_dictionary({"name": "Python", "age": 30}))

# Output:
# Dictionary is valid
