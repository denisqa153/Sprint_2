class Movies:
    def __init__(self):
        self.movies=[] #создали пустой список
    def add_movie(self, movie):
        self.movie=movie
        self.movies.append(movie) #добавли фильм в список movies
class Comedy(Movies): #cоздали дочерний класс
        def add_movie(self,movie):
            super().add_movie(movie) #наследовали метод
            return f'Комедии: {self.movie}'
class Drama(Movies): #создали дочерний класс
        def add_movie(self,movie): 
            super().add_movie(movie) #наследовали метод
            return f'Драмы: {self.movie}' 
Comedya=Comedy() 
print(Comedya.add_movie('Большой куш')) #вызвали метод для объекта Comedy
Dramaya=Drama()
print(Dramaya.add_movie('Оружейный барон')) #вызвали метод для объекта Drama