def make_profile(**info):
    for key, value in info.items():
        print(f"{key}: {value}")
    return len(info)
print(make_profile(name="Ahmad", city="Faisalabd", course="C++", age=20, country="Pakistan"))