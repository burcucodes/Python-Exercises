# Favorite Movie List
# Project 1 - Python Basics

#Ask the user for 3 favorite movies
first_movie=input("What is your first favorite movie:")
second_movie=input("What is your second favorite movie:")
third_movie=input("What is your third favorite movie:")

#Save them in a list
favorite_movies=[first_movie, second_movie, third_movie]

print("Your favorite movies:", favorite_movies)

print("First movie:", favorite_movies[0])
print("Last movie:", favorite_movies[2])
print("Number of movies:", len(favorite_movies))