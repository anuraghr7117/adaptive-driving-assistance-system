
class ConstantVelocityModel:

    def __init__(self, x, y, vx, vy):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def predict(self, time):
        future_x = self.x + self.vx * time
        future_y = self.y + self.vy * time

        return future_x, future_y
