points=0 #создали глобальную переменную
class PointsForPlace: 
    @staticmethod
    def get_points_for_place(place): #создали метод с аргументом place
        if place>100: #если место более 100(не включительно)
            return f'Баллы начисляются только первым 100 участникам'
        elif place<1: #в том случае если место =0 или отрицательному числу
            return f'Спортсмен не может занять нулевое или отрицательное место'
        else: 
            return 101-place #в иных случаях от 101 отнять аргумент места
        
class PointsForMeters:
    @staticmethod
    def get_points_for_meters(meters):
        if meters<0:  #в том случае если место = отрицательному числу
            return f'Количество метров не может быть отрицательным'
        else: #в иных случаях 
            return meters * 0.5

class TotalPoints(PointsForPlace,PointsForMeters):
    @staticmethod
    def get_total_points(meters,place): #создали метод с аргументами meters и place 
        place_points=PointsForPlace.get_points_for_place(place) #создали переменную очков за место
        meter_points=PointsForMeters.get_points_for_meters(meters) #создали переменную очкков за метры
        return  place_points + meter_points
         

#пример использования
points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10)) 

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10)) 






