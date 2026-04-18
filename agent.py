import random

class Agent:
    def __init__(self, agent_id, jump_distance=150):
        self.agent_id = agent_id
        self.jump_distance = jump_distance
        self.score = 0
        self.color = [
            (0, 0, 0),
            (50, 100, 200),
            (200, 50, 50),
            (50, 180, 50),
            (180, 50, 180)
        ][agent_id % 5]

    def should_jump(self, distance, obs_height):
        return distance < self.jump_distance

    def mutate(self):
        self.jump_distance += random.randint(-20, 20)
        self.jump_distance = max(50, min(300, self.jump_distance))

    def copy_from(self, other):
        self.jump_distance = other.jump_distance

    def __repr__(self):
        return f"Agent{self.agent_id}(jump_at={self.jump_distance})"