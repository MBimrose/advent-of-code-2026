import numpy as np

data_path = 'day2_2026.txt'

with open(data_path) as f:
    data = f.read()
    

current_pose = 'r'

waypoint_list = ['r', 'o', 'y', 'g', 'b', 'v']

total_distance = 0

for waypoint in data:
    current_index = waypoint_list.index(current_pose)
    next_index = waypoint_list.index(waypoint)
    
    if next_index > current_index:
        distance = next_index - current_index
    elif next_index <= current_index:
        distance = len(waypoint_list) + next_index - current_index
        
    current_pose = waypoint
    
    total_distance += distance
    
    
print(total_distance)

## Part 2

waypoint_freq = {waypoint: 0 for waypoint in waypoint_list}

for waypoint in data:
    waypoint_freq[waypoint] += 1
    
rearranged_waypoints = []

for i in range(waypoint_freq['r']):
    rearranged_waypoints.append('r')
for i in range(waypoint_freq['v']):
    rearranged_waypoints.append('v')
for i in range(waypoint_freq['b']):
    rearranged_waypoints.append('b')
for i in range(waypoint_freq['g']):
    rearranged_waypoints.append('g')
for i in range(waypoint_freq['y']):
    rearranged_waypoints.append('y')
for i in range(waypoint_freq['o']):
    rearranged_waypoints.append('o')
    
total_distance = 0

current_pose = 'r'
    
for waypoint in rearranged_waypoints:
    current_index = waypoint_list.index(current_pose)
    next_index = waypoint_list.index(waypoint)
    
    if next_index > current_index:
        distance = next_index - current_index
    elif next_index <= current_index:
        distance = len(waypoint_list) + next_index - current_index
        
    current_pose = waypoint
    
    total_distance += distance
    
    
print(total_distance)