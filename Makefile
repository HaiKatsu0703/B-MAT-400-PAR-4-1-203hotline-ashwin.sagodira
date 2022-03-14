##
## EPITECH PROJECT, 2022
## delivery [WSL: Ubuntu]
## File description:
## Makefile
##

SRC	=	src//203hotline.py

OBJ	=	$(SRC)

NAME =	203hotline

all:
	cp --o $(OBJ) $(NAME)

clean:
	rm $(NAME)

fclean: clean

re: fclean all