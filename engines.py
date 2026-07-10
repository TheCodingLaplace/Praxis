# Dev note: In this especific file, I will test a possibility of encapsulate the code into classes and objects.
#           Therefore, if I succed in the process the OOP program style will be chose to default.

mensage = {
'greatings':""" 
		#----------------------#
		#---|Welcome, user!|---#
		#----------------------#
""",
'tools': """
	Here are the tools avalibe:

	WRITE ------------------- w
	AVERAGE ----------------- a
	DEVIATION --------------- d
	GOAL TRACKING ----------- g

	|press "q" at any time to quit|

>: """,
}

class Console():
    def __init__(self):
        ...

    def In():
        input(">_ ")
        ...
        
    def Out():
        print(...)
        ...
    

class Mensages():
    def __init__(self):
        ...
    def Greetins():
        print(mensage['greatings'])