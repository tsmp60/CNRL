import math


from car_sim.settings import (
    MAX_ACCELERATOIN,
    MAX_BRAKING,
    MAX_SPEED,
    MAX_STERING_ANGLE,
    WHEEL_BASE,
)


class Vehicle:
    def __init__(self, position_x, position_y, heading=0.0):
        self.x = float(position_x)
        self.y = float(position_y)
        self.heading = float(heading)
        self.speed = 0.0

    def update(self, action, time_step):
        sterring_command = float(action[0])
        acceleration_command = float(action[1])

        sterring_command = max(-1.0, min(1.0, sterring_command))
        acceleration_command = max(-1.0, min(1.0, acceleration_command))

        sterring_angle = sterring_command * MAX_STERING_ANGLE

        if acceleration_command >= 0:
            acceleration = acceleration_command * MAX_ACCELERATOIN
        else:
            acceleration = acceleration_command * MAX_BRAKING

        self.speed += acceleration * time_step
        self.speed = max(0.0, min(MAX_SPEED, self.speed))

        turn_rate = (
            self.speed / WHEEL_BASE
        ) * math.tan(sterring_angle)
        self.heading += turn_rate * time_step

        self.heading = math.atan2(
            math.sin(self.heading),
            math.cos(self.heading),
        )

        self.x += self.speed * math.cos(self.heading) * time_step
        self.y += self.speed * math.sin(self.heading) * time_step