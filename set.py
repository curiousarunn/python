# s=set()
# s.("james , arun , john")
# print(s)

s1={"james"}
s2={"arun"}
print(s1.isdisjoint(s2))
# 1) common element hai
s1 = {"james", "arun"}
s2 = {"arun"}
print(s1.isdisjoint(s2))    # False  (kyunki "arun" common hai)

# 2) empty set ke saath
s3 = set()
print(s3.isdisjoint(s1))    # True   (empty set ka intersection hamesha empty hota hai)
print(set().isdisjoint(set()))  # True

# 3) common pitfall: set("james") vs {"james"}
print(set("james"))   # {'s','a','m','e','j'}  -> characters ka set
print({"james"})      # {'james'}              -> single string element
