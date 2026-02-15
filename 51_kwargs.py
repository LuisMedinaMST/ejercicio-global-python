def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Luis", edad=30, ciudad="Colima")
print_info(name="Luis", edad=30, ciudad="Colima", country="México")