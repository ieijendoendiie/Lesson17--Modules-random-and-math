import math

angle_degrees = float(input("Enter the angle in degrees: "))
angle_radians = math.radians(angle_degrees)

sin_value = math.sin(angle_radians)
cos_value = math.cos(angle_radians)
tan_value = math.tan(angle_radians)

print(f"sin({angle_degrees}°) = {round(sin_value, 4)}")
print(f"cos({angle_degrees}°) = {round(cos_value, 4)}")
print(f"tan({angle_degrees}°) = {round(tan_value, 4)}")