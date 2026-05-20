print("Student Report :- ")
name=input("Enter student name :- ")
aiml=int(input("Enter student ALML marks :- "))
dap=int(input("Enter student DAP marks :- "))
cidp=int(input("Enter student CIDP marks :- "))
nfcs=int(input("Enter student Networking marks :- "))
mad=int(input("Enter student mad marks :- "))

total=(aiml+dap+cidp+nfcs+mad)/5

grade =int(input("Enter student grade :- "))

print("--------------------------------------")
print("Student name :- ",name)
print("Student AIML marks :- ",aiml)
print("Student DAP marks :- ",dap)
print("Student CIDP marks :- ",cidp)
print("Student Networking marks :- ",nfcs)
print("Student MAD marks :- ",mad)
print("Total marks :- ",total)
print("Student grade :- ",grade)