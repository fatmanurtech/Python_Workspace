# Exercise 3

first_start_hour = 20
first_start_minute = 10
first_duration = 98

second_start_hour = 22
second_start_minute = 0
second_duration = 94

walk_minutes = 7
minimum_wait = 5
maximum_wait = 12

deadline_hour = 23
deadline_minute = 40

first_movie_hour = int(first_duration / 60 )
first_movie_mins = first_duration - first_movie_hour * 60 
print('First movie duration is {} hour {} minutes. '.format(first_movie_hour, first_movie_mins))
first_movie_ending_hour = first_start_hour + first_movie_hour 
first_movie_ending_minute = first_start_minute + first_movie_mins
print('First movie ends at {}.{}.'.format (first_movie_ending_hour,first_movie_ending_minute))
arrival_time_minute = first_movie_ending_minute + walk_minutes
print('Arriving time at the second theater is {}.{}.'.format(first_movie_ending_hour,arrival_time_minute))
waiting_time = second_start_hour * 60 - (first_movie_ending_hour * 60 + arrival_time_minute)
print('Wait time for the second movie is {}.'.format(waiting_time))
second_movie_hour = int(second_duration / 60)
second_movie_mins = second_duration - second_movie_hour * 60
print('Second movie duration is {} hour {} minutes. '.format(second_movie_hour, second_movie_mins))
second_movie_ending_hour = second_start_hour + second_movie_hour
second_movie_ending_minute = second_start_minute + second_movie_mins
print('Second movie ends at {}.{}.'.format (second_movie_ending_hour,second_movie_ending_minute))

print('Is wait time at least 5 mins:' , waiting_time >= minimum_wait)
print('Is wait time at most 12 mins:' , waiting_time <= maximum_wait)
print('Does second movie end by 23.40:' , second_movie_ending_hour <= deadline_hour and second_movie_ending_minute <= deadline_minute)
print('Does second movie end exactly at 23.40:' , second_movie_ending_hour == deadline_hour and second_movie_ending_minute == deadline_minute )