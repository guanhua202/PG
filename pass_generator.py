from random import randint
from random import shuffle
from time import sleep

en_up = [
			'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 
			'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
		]

en_low = [
			'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 
			'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
		]

special_chars = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '_', '+', '/', '?']

password_options = {'pass_len' : 0, 'en_up' : False, 'en_low' : False, 'special_chars' : False}

def display_menu(pass_len, en_up, en_low, special_chars):
	print('\n       🔑 Простейший генератор паролей\n')
	print('1. Длина пароля:', ('Нет', pass_len)[pass_len > 1])
	print('2. Большие буквы:', ('Выкл', 'Вкл')[en_up])
	print('3. Маленькие буквы:', ('Выкл', 'Вкл')[en_low])
	print('4. Спец.символы:', ('Выкл', 'Вкл')[special_chars])
	print('-----------------------')
	print('5. Начать генерацию')
	print('0. Закрыть <Генератор паролей>')
	print('-----------------------')

# ------------------
def password_generator(on_symbols):

	gen_pass = ''

	while len(gen_pass) != pass_len:
		shuffle(on_symbols)
		gen_pass += on_symbols[randint(0, len(on_symbols) - 1)]

	print('-' * (12 + len(gen_pass)))
	print(f"Ваш пароль: {gen_pass}")
	print('-' * (12 + len(gen_pass)))

# Запуск меню
display_menu(password_options['pass_len'], password_options['en_up'], password_options['en_low'], password_options['special_chars'])

# Выбор опции по нумерации
options = int(input("Выберите опцию: "))

while options != 0:

	if options == 1:
		pass_len = int(input("Введите длину пароля: "))
		password_options['pass_len'] = pass_len
	
	# ------------------ПЕРЕКЛЮЧАТЕЛИ ОПЦИЙ------------------
	elif options == 2:
		if password_options['en_up']:
			password_options['en_up'] = False
		else:
			password_options['en_up'] = True

	elif options == 3:
		if password_options['en_low']:
			password_options['en_low'] = False
		else:
			password_options['en_low'] = True

	elif options == 4:
		if password_options['special_chars']:
			password_options['special_chars'] = False
		else:
			password_options['special_chars'] = True
	# --------------------------------------------------------

	# ------------------НАЧАЛО СБОРКИ ПАРОЛЯ------------------
	elif options == 5:
		if password_options['pass_len'] > 10:
			use_gen_list = []

			if password_options['en_up']:
				use_gen_list += en_up
			if password_options['en_low']:
				use_gen_list += en_low
			if password_options['special_chars']:
				use_gen_list += special_chars
			if use_gen_list != []:
				password_generator(use_gen_list)
			else:
				print('--------------------------------')
				print('Вы не выбрали ни одного символа.')
				print('--------------------------------')
				input("Нажмите Enter для продолжения...")		
			sleep(1)
			input("Нажмите Enter для продолжения...")
		else:
			print('---------------------------------------------')
			print("Длина пароля должна быть минимум 10 символов.")
			print('---------------------------------------------')
			input("Нажмите Enter для продолжения...")
	# ---------------------------------------------------------

	display_menu(password_options['pass_len'], password_options['en_up'], password_options['en_low'], password_options['special_chars'])
	options = int(input("Выберите опцию: "))