from motion import Jaws

jaws = Jaws()
for post in ((32, 27, 1), (17, 50, 1)):
    print(f"Post {post}   minimum clearance {jaws.clearance(post, 90):.2f} mm")
print(f"30 mm block   contact at {jaws.contact(30):.2f} degrees")
