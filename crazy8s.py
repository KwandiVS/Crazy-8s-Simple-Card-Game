import tkinter as tk
import random

# -------------------------
# Card Data
# -------------------------

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"]

def create_deck():
    return [rank + suit for suit in SUITS for rank in RANKS]

def card_rank(card):
    return card[:-1]

def card_suit(card):
    return card[-1]

# -------------------------
# Game Logic
# -------------------------

class CrazyEightsGame:

    def __init__(self):
        self.deck = create_deck()
        random.shuffle(self.deck)

        self.player_hand = []
        self.cpu_hand = []

        for _ in range(7):
            self.player_hand.append(self.deck.pop())
            self.cpu_hand.append(self.deck.pop())

        self.discard = [self.deck.pop()]
        self.current_suit = card_suit(self.discard[-1])

    def draw_card(self, hand):
        if len(self.deck) == 0:
            return
        hand.append(self.deck.pop())

    def playable(self, card):
        top = self.discard[-1]

        if card_rank(card) == "8":
            return True

        if card_rank(card) == card_rank(top):
            return True

        if card_suit(card) == self.current_suit:
            return True

        return False

    def play_card(self, hand, card):

        if not self.playable(card):
            return False

        hand.remove(card)
        self.discard.append(card)

        if card_rank(card) == "8":
            self.current_suit = random.choice(SUITS)
        else:
            self.current_suit = card_suit(card)

        return True


# -------------------------
# GUI
# -------------------------

class CrazyEightsGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Crazy 8s")

        self.game = CrazyEightsGame()

        self.info = tk.Label(root, text="Your Turn")
        self.info.pack()

        self.discard_label = tk.Label(root, text="", font=("Arial", 24))
        self.discard_label.pack()

        self.player_frame = tk.Frame(root)
        self.player_frame.pack()

        self.draw_btn = tk.Button(root, text="Draw Card", command=self.draw_card)
        self.draw_btn.pack()

        self.update_display()

    def update_display(self):

        self.discard_label.config(
            text="Top Card: " + self.game.discard[-1] +
                 "   Suit: " + self.game.current_suit
        )

        for widget in self.player_frame.winfo_children():
            widget.destroy()

        for card in self.game.player_hand:

            btn = tk.Button(
                self.player_frame,
                text=card,
                width=4,
                command=lambda c=card: self.play_card(c)
            )

            btn.pack(side="left")

        if len(self.game.player_hand) == 0:
            self.info.config(text="YOU WIN!")

    def play_card(self, card):

        if self.game.play_card(self.game.player_hand, card):

            self.cpu_turn()

        self.update_display()

    def draw_card(self):

        self.game.draw_card(self.game.player_hand)
        self.update_display()

    def cpu_turn(self):

        for card in self.game.cpu_hand:
            if self.game.playable(card):

                self.game.play_card(self.game.cpu_hand, card)

                if len(self.game.cpu_hand) == 0:
                    self.info.config(text="CPU WINS!")

                return

        self.game.draw_card(self.game.cpu_hand)


# -------------------------
# Run Game
# -------------------------

root = tk.Tk()
app = CrazyEightsGUI(root)
root.mainloop()
