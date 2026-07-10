from math import sqrt as sqroot
# import mysql.connector as mysql     #|# Foward in time, a local database will be needed.
# from . import engines               #|# This will be activated only if the OOP paradigma works.
# import matplotlib 
import textual                        #|# Don't forget to study and import the TUI+CSS lib of python. 
# import os                           #|# Foward in time, add a lock-file function to prevent braking the system by spaming the iniciation.
import sys



def deviation():

	while True:
		values = []

		amount = input("How many values would you like to deviate?: ")
		
		sanitizatize = type_check(amount, int)
		if sanitizatize: pass
		elif not sanitizatize:
			print("Please, select the amount of values that would u like to daviate with an integer (int).")
			space()
			continue

		confirm_1 = console_check(amount)
		if not confirm_1: continue
		else:
			for i in range(int(amount)):
				while True:
					order = i+1
					recieve = input(f'Put here the {order}° value to deviate :> ')
					sanitize = type_check(recieve, int)
					if sanitize: 
						values.append(int(recieve))
						space()
						break

					else:
						print("Here you r only alowed to deviate integers")
						space()
						continue
		
		confirm_2 = console_check(values)
		if not confirm_2: continue
		else:
			length = len(values)                                                                     # Equivalent to N in the deviation formula. |
			division_coefitient = 1/length                                  # Equivalent of 1/N. It's a better way to read the calculos formula. |
			bessel_correction = 1/(length-1)                  # Equivalent of 1/N-1. This is what turn the calculus into the amostral deviation. |
			sum_of_squares = sum(i ** 2 for i in values)                                                         # Equivalent of somatory of X². |
			square_of_mean = division_coefitient * (sum(values)**2) # Equivalent of make the somatory of X, and only then square (²) the result. |
			variation = bessel_correction * (sum_of_squares - square_of_mean)                     # Aplication of semi-last part of the formula. |
			final_deviation = sqroot(variation)                                                                                  # Final result. |

			result = f'The deviation is {final_deviation}.'
			print(result)
		
		space()

		end = end_tool("Deviation")
		if end == False: continue
		elif end == True: return None

def space():
	print(""" """)

def keep():
	return False

def repeat():
	return True



def main():
	print(mensage["greatings"])
	
	while True:

		console = input(mensage['tools'])
		sanitize = type_check(console, str)
		if not sanitize: 
			print('Please, respond only with a single-letter option.')
			space()
			continue

		elif console not in options: 
			print("Please select an avalible option.")
			continue

		confirm = console_check(console)
		if not confirm: continue
		else: options[console]()


def type_check(check, confirm):
		if check == "q": options[check]()
		else: pass
		try:
			confirm(check)
			return True
		except:
			return False

def console_check(text):
	while True:	
		check_response = input(f'You seleted {str(text)}, is that right? [y/n] :> ')
		if check_response == "y" : return True
		elif check_response == "n" : return False
		elif check_response == "q": options[check_response]()
		else:
			print("Please, confirm propely or press 'q' to quit")
			space()
			continue
			

def end_tool(function):
	while True:
	
		print(f'To keep in {function}, press "k".')
		print(f'To end {function} and return to the main menu, press "r".')
		space()

		response = input(":> ")
		space()

		sanitize = type_check(response, str)
		if sanitize == False: 
			print("Please, selec and avalible response or press 'q' to quit.")
			space()
			continue
		elif sanitize == True: pass

		if response == "k" or response == "r": return options[response]()
		else:
			print("To end propely the funcion, type only 'r', 'k' or press 'q' to quit.")
			space()
			continue
#------------------------------------------------------------------------------------------------------------#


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

options = {
#		'a',
		'r': repeat,
		'k': keep,
		'd': deviation,
#		'g',
		'q': sys.exit
	}

main()