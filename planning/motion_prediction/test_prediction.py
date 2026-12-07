
from constant_velocity import ConstantVelocityModel

# Motorcycle's current position and velocity
motorcycle = ConstantVelocityModel(
    x=10,
    y=5,
    vx=4,
    vy=2
)

# Predict future positions
for time in [1, 2, 3]:
    position = motorcycle.predict(time)

    print(f"After {time} second(s): {position}")
