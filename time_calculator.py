def add_time(start, duration, day =None):
    start_parts = start.split(' ')       
    time_parts = start_parts[0].split(':') 
    period = start_parts[1]             
    hour = int(time_parts[0])
    minute = int(time_parts[1])
    days_of_week = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    
    if period == 'PM' and hour != 12: 
        hour += 12
    if period == 'AM' and hour == 12:  
        hour = 0

    duration_parts = duration.split(':')
    duration_hours = int(duration_parts[0])
    duration_minutes = int(duration_parts[1])

    total_minutes = minute + duration_minutes
    if total_minutes >= 60:
        hour += total_minutes // 60
        total_minutes = total_minutes % 60
    hour += duration_hours
    days = hour // 24
    hour = hour % 24
    if hour >= 12:
        period = 'PM'
    else:
        period = 'AM'
    hour = hour % 12
    if hour == 0:
        hour = 12
    new_time = f'{hour}:{str(total_minutes).zfill(2)} {period}'

    if day is not None:
        day_index = days_of_week.index(day.capitalize())
        new_day_index = (day_index + days) % 7
        result_day = days_of_week[new_day_index]
        new_time += f', {result_day}'

    if days == 1:
        new_time += ' (next day)'
    elif days > 1:
        new_time += f' ({days} days later)'


    return new_time
