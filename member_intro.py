

def introduce_member(
    name="Hannah Sameh",
    department="Chemical Engineering",
    university="Cairo University",
    interest="Chemistry, Crafts and art",
):
    print("=== AIChE Cairo University Chapter ===")
    print(f"Name: {name}")
    print(f"Department: {department}")
    print(f"University: {university}")
    print(f"Technical Interest: {interest}")


def introduce_member2(
    name="Menna Mohamed",
    department="Civil Engineering",
    university="Cairo University",
    interest="Swimming , Art",
):
    print("=== AIChE Cairo University Chapter ===")
    print(f"Name: {name}")
    print(f"Department: {department}")
    print(f"University: {university}")
    print(f"Technical Interest: {interest}")

def check_interest_match(name, interest, keyword):
    matched = keyword.strip().lower() in interest.lower()
    status = "Matches" if matched else "Does not match"
    print(f"Search '{keyword}' for {name}: {status}")
    return matched  

introduce_member2()
introduce_member() 
check_interest_match("Hannah Sameh", "Chemistry, Crafts and art", "Art")
check_interest_match("Menna Mohamed", "Swimming , Art", "Chemistry")
