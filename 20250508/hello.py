import tkinter as tk
from tkinter import messagebox
import random
import time
import threading

class RoletaRussaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Roleta Russa Ultra Realista")

        self.canvas = tk.Canvas(root, width=500, height=500, bg="black")
        self.canvas.pack()

        # Configurações do jogo
        self.bullets = [0]*6
        self.bullets[random.randint(0, 5)] = 1
        self.current_pos = 0
        self.spinning = False
        self.spin_angle = 0
        self.spin_speed = 10  # velocidade da animação

        # Interface
        self.create_ui()
        self.draw_tambor(0)

    def create_ui(self):
        frame = tk.Frame(self.root, bg="black")
        frame.pack(pady=10)

        self.btn_spin = tk.Button(frame, text="Girar Tambor", command=self.start_spin, width=15)
        self.btn_spin.grid(row=0, column=0, padx=10)

        self.btn_pull = tk.Button(frame, text="Puxar Gatilho", command=self.pull_trigger, width=15, state=tk.DISABLED)
        self.btn_pull.grid(row=0, column=1, padx=10)

        self.btn_reset = tk.Button(frame, text="Reiniciar", command=self.reset_game, width=15)
        self.btn_reset.grid(row=0, column=2, padx=10)

        self.status_label = tk.Label(self.root, text="", fg="white", bg="black", font=("Arial", 16))
        self.status_label.pack(pady=10)

    def draw_tambor(self, angle):
        self.canvas.delete("all")
        center_x, center_y = 250, 250
        tambor_width = 200
        tambor_height = 80

        # Simula o giro lateral com ângulo
        offset = int(30 * abs((angle % 180) - 90) / 90)

        # Desenha cilindro do tambor girando lateralmente
        self.canvas.create_oval(center_x - tambor_width//2 + offset, center_y - tambor_height//2,
                                center_x + tambor_width//2 - offset, center_y + tambor_height//2,
                                fill="#4b3621", outline="#2f1e0f", width=8)

        # Desenha corpo da arma
        self.canvas.create_rectangle(center_x - 150, center_y - 50, center_x + 150, center_y + 50,
                                     fill="#333", outline="black")

        # Desenha gatilho
        self.canvas.create_rectangle(center_x + 130, center_y - 20, center_x + 170, center_y + 20,
                                     fill="#8b0000", outline="black")

    def animate_spin(self):
        self.spinning = True
        self.btn_spin.config(state=tk.DISABLED)
        self.btn_pull.config(state=tk.DISABLED)
        self.status_label.config(text="Girando o tambor...")

        spin_start = time.time()
        duration = 2  # segundos de rotação

        while time.time() - spin_start < duration:
            self.spin_angle += self.spin_speed
            self.spin_angle %= 360
            self.draw_tambor(self.spin_angle)
            time.sleep(0.03)

        # Ao parar, determina posição aleatória
        self.current_pos = random.randint(0, 5)
        self.spinning = False
        self.draw_tambor(self.spin_angle)
        self.status_label.config(text="Tambor parado. Pronto para puxar o gatilho!")
        self.btn_pull.config(state=tk.NORMAL)

    def start_spin(self):
        if not self.spinning:
            threading.Thread(target=self.animate_spin).start()

    def pull_trigger(self):
        if self.spinning:
            return
        self.btn_pull.config(state=tk.DISABLED)

        if self.bullets[self.current_pos] == 1:
            self.status_label.config(text="BUM! Você foi atingido!", fg="red")
            messagebox.showinfo("Fim de jogo", "BUM! Você perdeu a roleta russa.")
            self.btn_spin.config(state=tk.DISABLED)
            self.btn_pull.config(state=tk.DISABLED)
        else:
            self.status_label.config(text="Click! Você sobreviveu!", fg="white")
            # Avança posição
            self.current_pos = (self.current_pos + 1) % 6
            self.btn_spin.config(state=tk.NORMAL)

    def reset_game(self):
        self.bullets = [0]*6
        self.bullets[random.randint(0, 5)] = 1
        self.current_pos = 0
        self.spin_angle = 0
        self.spinning = False
        self.status_label.config(text="", fg="white")
        self.btn_spin.config(state=tk.NORMAL)
        self.btn_pull.config(state=tk.DISABLED)
        self.draw_tambor(self.spin_angle)

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="black")
    app = RoletaRussaApp(root)
    root.mainloop()