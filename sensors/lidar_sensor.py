import numpy as np
import math

class LidarSensor:
    def __init__(self, num_rays=7, max_distance=15.0):
        # number of lidar beams
        self.num_rays = num_rays
        
        # maximum sensing distance
        self.max_distance = max_distance
        
        # angles at which rays are emitted relative to the car (-90 to +90 degrees)
        self.angles = np.linspace(-math.pi/2, math.pi/2, num_rays)

    def scan(self, car_position, car_angle, obstacles, obs_radius=0.6, road_width=8.0):
        """
        Scans environment and returns distance to obstacles and hit coordinate points.
        road_width is total physical width (e.g. 8.0 means from x = -4 to x = 4)
        """
        readings = []
        hit_points = []

        # Road boundaries
        road_left = -world_size_x + 1.0
        road_right = world_size_x - 1.0

        for angle_offset in self.angles:
            global_angle = car_angle + angle_offset
            
            # Ray direction vector
            dx = math.cos(global_angle)
            dy = math.sin(global_angle)
            
            min_dist = self.max_distance
            hit_p = (car_position[0] + dx * self.max_distance, car_position[1] + dy * self.max_distance)
            
            # Check intersection with road boundary to prevent AI from seeing forever off-road
            limit_right = road_width / 2.0
            limit_left = -road_width / 2.0
            
            if dx > 0:
                dist_to_right = (limit_right - car_position[0]) / dx
                if 0 < dist_to_right < min_dist:
                    min_dist = dist_to_right
                    hit_p = (car_position[0] + dx * min_dist, car_position[1] + dy * min_dist)
            elif dx < 0:
                dist_to_left = (limit_left - car_position[0]) / dx
                if 0 < dist_to_left < min_dist:
                    min_dist = dist_to_left
                    hit_p = (car_position[0] + dx * min_dist, car_position[1] + dy * min_dist)
            
            # Check intersection with obstacles (treated as circles for faster raycasting)
            for obs in obstacles:
                fx = car_position[0] - obs[0]
                fy = car_position[1] - obs[1]
                
                a = dx*dx + dy*dy  # Direction vector squared magnitude (usually 1.0)
                b = 2 * (fx*dx + fy*dy)
                c = (fx*fx + fy*fy) - obs_radius**2
                
                discriminant = b*b - 4*a*c
                
                if discriminant >= 0:
                    dis_sqrt = math.sqrt(discriminant)
                    t1 = (-b - dis_sqrt) / (2*a)
                    t2 = (-b + dis_sqrt) / (2*a)
                    
                    if t1 >= 0 and t1 < min_dist:
                        min_dist = t1
                        hit_p = (car_position[0] + dx * min_dist, car_position[1] + dy * min_dist)
                    elif t2 >= 0 and t2 < min_dist:
                        min_dist = t2
                        hit_p = (car_position[0] + dx * min_dist, car_position[1] + dy * min_dist)
            
            readings.append(min_dist)
            hit_points.append(hit_p)

        return np.array(readings, dtype=np.float32), hit_points


world_size_x = 5.0 # Temporary reference until completely passed dynamically

# -------------------------
# Test the LiDAR Sensor
# -------------------------
if __name__ == "__main__":
    lidar = LidarSensor()
    car_pos = np.array([0.0, 0.0])
    car_a = math.pi / 2 # Facing UP
    obstacles = [np.array([1.0, 2.0]), np.array([-1.0, 5.0])]
    
    readings, points = lidar.scan(car_pos, car_a, obstacles)
    print("LiDAR Readings:", readings)
    print("Hit Points:", points)