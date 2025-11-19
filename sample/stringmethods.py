s1 = "###kodnest###"
s2 = "KODNEST"
s3 = "  python Great  "
s4 = "hello world"
s5 = "python,is,awesome"
s6 = "banana"
s7 = "12345"
s8 = "Python123"

l1 = ["I","am","Gamana"]

print("upper()      :", s1.upper()) #KODNEST
print("lower()      :", s2.lower()) #kodnest
print("capitalize() :", s4.capitalize()) #Hello world
print("title()      :", s5.title()) #Python Is Awsome
print("strip()      :", s3.strip("#")) #python Great
print("replace()    :", s4.replace("world", "Python")) #hello python
print("split()      :", s5.split(",")) #["python","is","awsome"]
print("join()       :", "-".join(["Python", "is", "fun"])) #python-is-fun
print("$".join(l1)) #I$am$gamana
print("find()       :", s1.find("n")) #3 (-1)
print("x" in s1) #False
print("count()      :", s6.count("a")) #3
print("startswith() :", s1.startswith("ko")) #True
print("endswith()   :", s1.endswith("est")) #True
print("isdigit()    :", s7.isdigit()) #True
print("isalpha()    :", s1.isalpha()) #True
print("isalnum()    :", s8.isalnum()) #True
