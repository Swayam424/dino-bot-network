import pygame
import sys
from game import Dino, Obstacle
import random

pygame.init()
font = pygame.font.SysFont(None, 28)

NUM_AGENTS = 5
NUM_GENERATIONS = 10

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

    def __repr__(self):
        return f"Agent{self.agent_id}(jump_at={self.jump_distance})"

def run_generation(agents, gen_num):
    dinos = [Dino(color=a.color) for a in agents]
    WIDTH, HEIGHT = 800, 300
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(f"Dino Bot Network — Generation {gen_num}")
    clock = pygame.time.Clock()
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    obstacles = []
    spawn_timer = 0
    spawn_interval = 90
    score = 0
    speed = 7

    running = True
    while running:
        clock.tick(60)
        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, 270), (WIDTH, 270), 2)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        spawn_timer += 1
        if spawn_timer >= spawn_interval:
            obstacles.append(Obstacle(speed))
            spawn_timer = 0
            spawn_interval = random.randint(60, 120)

        for obs in obstacles:
            obs.update()
        obstacles = [o for o in obstacles if o.x > -50]

        score += 1
        if score % 500 == 0:
            speed += 1

        if obstacles:
            nearest = obstacles[0]
            for i, dino in enumerate(dinos):
                if dino.alive:
                    distance = nearest.x - (dino.x + dino.width)
                    if agents[i].should_jump(distance, nearest.height):
                        dino.jump()

        for dino in dinos:
            dino.update()

        for dino in dinos:
            for obs in obstacles:
                if dino.alive and dino.get_rect().colliderect(obs.get_rect()):
                    dino.alive = False

        if all(not d.alive for d in dinos):
            running = False

        for obs in obstacles:
            obs.draw(screen)
        for dino in dinos:
            dino.draw(screen)

        alive_count = sum(1 for d in dinos if d.alive)
        gen_text = font.render(f"Gen: {gen_num} | Score: {score} | Alive: {alive_count}/{NUM_AGENTS}", True, BLACK)
        screen.blit(gen_text, (10, 10))

        for i, agent in enumerate(agents):
            info = font.render(f"A{agent.agent_id} jump@{agent.jump_distance}", True, agent.color)
            screen.blit(info, (10, 40 + i * 25))

        pygame.display.flip()

    for agent in agents:
        agent.score = score
    return score

def evolve(agents):
    agents.sort(key=lambda a: a.score, reverse=True)
    print(f"Best: {agents[0]} Score: {agents[0].score}")
    winners = agents[:2]
    new_agents = []
    for i in range(NUM_AGENTS):
        new = Agent(i, winners[0].jump_distance)
        new.mutate()
        new_agents.append(new)
    return new_agents

if __name__ == "__main__":
    agents = [Agent(i, random.randint(80, 200)) for i in range(NUM_AGENTS)]
    for gen in range(1, NUM_GENERATIONS + 1):
        print(f"\nGeneration {gen}")
        for a in agents:
            print(f"  {a}")
        run_generation(agents, gen)
        agents = evolve(agents)
    print("\nTraining complete!")
    pygame.quit()