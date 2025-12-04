import time
import random
import os

def clear_screen():
    os.system("clear")  # For Android (Pyroid 3)

def draw_game(car_lane, obstacle_lane, obstacle_row):
    for i in range(10):
        if i == obstacle_row:
            left = "X" if obstacle_lane == 1 else " "
            right = "X" if obstacle_lane == 2 else " "
        else:
            left = " " 
            right = " "

        if i == 9:
            left = "C" if car_lane == 1 else left
            right = "C" if car_lane == 2 else right

        print(f"| {left} |     | {right} |")

def game_loop():
    car_lane = 1  # 1 = left, 2 = right
    obstacle_lane = random.choice([1, 2])
    obstacle_row = 0
    score = 0

    print("Car Game Starting... Use L (left), R (right), Q (quit)")
    time.sleep(2)

    while True:
        clear_screen()
        print(f"Score: {score}")
        draw_game(car_lane, obstacle_lane, obstacle_row)

        if obstacle_row == 9:
            if car_lane == obstacle_lane:
                print("\nCrash! Game Over.")
                break
            else:
                score += 1
                obstacle_lane = random.choice([1, 2])
                obstacle_row = 0
        else:
            obstacle_row += 1

        time.sleep(0.3)
        move = input("\nMove (L/R) or Q to quit: ").strip().lower()
        if move == 'l':
            car_lane = 1
        elif move == 'r':
            car_lane = 2
        elif move == 'q':
            print("Game exited.")
            break

# Start the game
game_loop()