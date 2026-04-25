import random
import time

class BakeOffGame:
    def __init__(self):
        self.quality = 0
        self.flavour = 0
        self.presentation = 0
        self.minutes_left = 60
        self.is_burnt = False

    def display_ui(self):
        print("\n" + "="*40)
        print(f"⏰ TIME REMAINING: {self.minutes_left} mins")
        print(f"📊 STATS: Quality: {self.quality} | Flavour: {self.flavour} | Art: {self.presentation}")
        print("="*40)

    def play(self):
        print("👨‍🍳 Welcome to the great Python Bake-Off!")
        print("You have 60 minutes to create the ultimate Souffle.")

        while self.minutes_left > 0:
            self.display_ui()
            print("what is your next move?")
            print("1. knead the dough (-10m, +Quality)")
            print("2. Add secret spices(-5m, +flavour)")
            print("3. Intricate frosting(-15m, +presentation)")
            print("4. crank up the oven heat(-20, ++quality, risk of over burning)")
            choice = input("\nSelect (1-4) or 'finish': ").lower()

            if choice == 'finish':
                break

            if choice == '1':
                self.quality += random.randint(10, 20)
                self.minutes_left -= 10

            elif choice == '2':
                self.flavour += random.randint(15,25)
                self.minutes_left -= 5

            elif choice == '3':
                self.presentation += random.randint(20, 30)
                self.minutes_left -= 15

            elif choice == '4':
                if random.random() > 0.4:
                    print("🔥 OH NO! You scorched the edges!")
                    self.is_burnt = True
                self.quality += 30
                self.minutes_left -= 20

            else:
                print("Invalid move! You're wasting time!")
                self.minutes_left -= 2

        self.final_judgement()

    def final_judgement(self):
        print("\n🔔 DING! STEP AWAY FROM THE BENCH!")
        time.sleep(1)

        score = self.quality + self.presentation +self.flavour
        if self.is_burnt:
            score -= 50
            
        print(f"\nFINAL SCORE: {score}")

        if score > 100:
            print("🏆 STAR BAKER! Your bake was perfection. ")
            print("""
                (  )    (  )
                 )(      )(
                |----------| 
                |  succes  |
                \__________/
            """)

        elif score > 60:
            print("🍰 Not bad! A solid bake.")

        else:
            print("📉 Soggy bottom. Better luck next time.")


if __name__ == "__main__":
    game = BakeOffGame()
    game.play()

