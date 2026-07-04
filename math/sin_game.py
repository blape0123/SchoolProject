import math
import tkinter as tk
from tkinter import font as tkfont


class BaseScene:
    """모든 시뮬레이션 씬이 공통으로 상속하는 기본 클래스."""

    def __init__(self, app):
        self.app = app
        self.canvas = app.canvas
        self.running = False
        self.after_id = None

    def start(self):
        self.stop()
        self.running = True
        self.setup()
        self._animate()

    def stop(self):
        self.running = False
        if self.after_id is not None:
            self.canvas.after_cancel(self.after_id)
            self.after_id = None

    def _animate(self):
        if not self.running:
            return
        self.update()
        self.after_id = self.canvas.after(16, self._animate)

    def setup(self):
        pass

    def update(self):
        pass

    def on_mouse_move(self, event):
        pass

    def on_click(self, event):
        pass


class CircleMotionScene(BaseScene):
    """원운동: 반지름과 각도를 이용해 공이 원을 따라 움직이는 시뮬레이션."""

    def setup(self):
        self.canvas.delete("all")
        self.center_x = 450
        self.center_y = 280
        self.angle = 0.0
        self.radius = 180
        self.speed = 0.05
        self.ball_radius = 10

        self.circle_id = self.canvas.create_oval(
            self.center_x - self.radius,
            self.center_y - self.radius,
            self.center_x + self.radius,
            self.center_y + self.radius,
            outline="#4C78A8",
            width=2,
            dash=(4, 4),
        )
        self.center_id = self.canvas.create_oval(
            self.center_x - 4,
            self.center_y - 4,
            self.center_x + 4,
            self.center_y + 4,
            fill="#1F4E79",
            outline="#1F4E79",
        )
        self.ball_id = self.canvas.create_oval(
            0, 0, 0, 0, fill="#2FA1FF", outline="#2FA1FF"
        )
        self.info_id = self.canvas.create_text(
            60,
            590,
            anchor="nw",
            font=("Segoe UI", 12),
            fill="#2D3E50",
            text="",
        )
        self.canvas.create_text(
            450,
            45,
            text="원운동: x = cx + r cos(t), y = cy + r sin(t)",
            font=("Segoe UI", 16, "bold"),
            fill="#1F2937",
        )
        self.canvas.create_text(
            450,
            70,
            text="공이 원둘레를 따라 움직이며 각도와 삼각함수 값을 확인할 수 있습니다.",
            font=("Segoe UI", 11),
            fill="#4B5563",
        )

    def update(self):
        self.canvas.delete(self.ball_id)
        self.ball_id = self.canvas.create_oval(
            self.center_x + self.radius * math.cos(self.angle) - self.ball_radius,
            self.center_y + self.radius * math.sin(self.angle) - self.ball_radius,
            self.center_x + self.radius * math.cos(self.angle) + self.ball_radius,
            self.center_y + self.radius * math.sin(self.angle) + self.ball_radius,
            fill="#2FA1FF",
            outline="#2FA1FF",
        )
        self.canvas.coords(
            self.circle_id,
            self.center_x - self.radius,
            self.center_y - self.radius,
            self.center_x + self.radius,
            self.center_y + self.radius,
        )
        self.angle += self.speed
        self.radius = self.app.radius_var.get()
        sin_value = math.sin(self.angle)
        cos_value = math.cos(self.angle)
        x_value = self.center_x + self.radius * math.cos(self.angle)
        y_value = self.center_y + self.radius * math.sin(self.angle)
        self.canvas.itemconfig(
            self.info_id,
            text=(
                f"각도: {self.angle:.2f} rad  |  "
                f"sin: {sin_value:.2f}  |  "
                f"cos: {cos_value:.2f}  |  "
                f"좌표: ({x_value:.1f}, {y_value:.1f})"
            ),
        )


class CharacterRotationScene(BaseScene):
    """캐릭터 회전: 마우스 방향을 향해 플레이어가 회전하는 시뮬레이션."""

    def setup(self):
        self.canvas.delete("all")
        self.center_x = 450
        self.center_y = 280
        self.mouse_x = self.center_x + 220
        self.mouse_y = self.center_y
        self.player_id = self.canvas.create_oval(
            self.center_x - 28,
            self.center_y - 28,
            self.center_x + 28,
            self.center_y + 28,
            fill="#F59E0B",
            outline="#92400E",
            width=2,
        )
        self.arrow_id = self.canvas.create_line(0, 0, 0, 0, fill="#2563EB", width=3)
        self.info_id = self.canvas.create_text(
            60,
            590,
            anchor="nw",
            font=("Segoe UI", 12),
            fill="#2D3E50",
            text="",
        )
        self.canvas.create_text(
            450,
            45,
            text="캐릭터 회전: 방향각 = atan2(mouse_y - cy, mouse_x - cx)",
            font=("Segoe UI", 16, "bold"),
            fill="#1F2937",
        )
        self.canvas.create_text(
            450,
            70,
            text="마우스를 움직이면 플레이어가 항상 해당 방향을 바라봅니다.",
            font=("Segoe UI", 11),
            fill="#4B5563",
        )

    def update(self):
        angle = math.atan2(self.mouse_y - self.center_y, self.mouse_x - self.center_x)
        end_x = self.center_x + 90 * math.cos(angle)
        end_y = self.center_y + 90 * math.sin(angle)
        self.canvas.coords(self.arrow_id, self.center_x, self.center_y, end_x, end_y)
        self.canvas.delete("pointer")
        self.canvas.create_line(
            self.center_x,
            self.center_y,
            end_x,
            end_y,
            fill="#3B82F6",
            width=4,
            tag="pointer",
        )
        self.canvas.itemconfig(
            self.info_id,
            text=(
                f"각도: {angle:.2f} rad  |  "
                f"sin: {math.sin(angle):.2f}  |  "
                f"cos: {math.cos(angle):.2f}"
            ),
        )

    def on_mouse_move(self, event):
        self.mouse_x = event.x
        self.mouse_y = event.y


class BulletFireScene(BaseScene):
    """총알 발사: 클릭한 방향으로 총알이 날아가는 시뮬레이션."""

    def setup(self):
        self.canvas.delete("all")
        self.player_x = 450
        self.player_y = 320
        self.bullets = []
        self.canvas.create_oval(
            self.player_x - 24,
            self.player_y - 24,
            self.player_x + 24,
            self.player_y + 24,
            fill="#10B981",
            outline="#065F46",
            width=2,
        )
        self.canvas.create_text(
            450,
            45,
            text="총알 발사: vx = speed cos(angle), vy = speed sin(angle)",
            font=("Segoe UI", 16, "bold"),
            fill="#1F2937",
        )
        self.canvas.create_text(
            450,
            70,
            text="마우스를 클릭하면 총알이 생성되고 화면 밖으로 나가면 사라집니다.",
            font=("Segoe UI", 11),
            fill="#4B5563",
        )

    def update(self):
        for bullet in list(self.bullets):
            bullet["x"] += bullet["vx"]
            bullet["y"] += bullet["vy"]
            self.canvas.coords(
                bullet["id"],
                bullet["x"] - 4,
                bullet["y"] - 4,
                bullet["x"] + 4,
                bullet["y"] + 4,
            )
            if bullet["x"] < -20 or bullet["x"] > 980 or bullet["y"] < -20 or bullet["y"] > 700:
                self.canvas.delete(bullet["id"])
                self.bullets.remove(bullet)

    def on_click(self, event):
        angle = math.atan2(event.y - self.player_y, event.x - self.player_x)
        speed = 10.0
        bullet = {
            "x": self.player_x,
            "y": self.player_y,
            "vx": speed * math.cos(angle),
            "vy": speed * math.sin(angle),
        }
        bullet["id"] = self.canvas.create_oval(
            bullet["x"] - 4,
            bullet["y"] - 4,
            bullet["x"] + 4,
            bullet["y"] + 4,
            fill="#EF4444",
            outline="#B91C1C",
        )
        self.bullets.append(bullet)


class EnemyTrackingScene(BaseScene):
    """적 추적: 적이 플레이어를 향해 일정한 속도로 이동하는 시뮬레이션."""

    def setup(self):
        self.canvas.delete("all")
        self.player_x = 450
        self.player_y = 320
        self.enemy_x = 80
        self.enemy_y = 120
        self.speed = 4.0
        self.player_id = self.canvas.create_oval(
            self.player_x - 16,
            self.player_y - 16,
            self.player_x + 16,
            self.player_y + 16,
            fill="#8B5CF6",
            outline="#4C1D95",
            width=2,
        )
        self.enemy_id = self.canvas.create_oval(
            self.enemy_x - 16,
            self.enemy_y - 16,
            self.enemy_x + 16,
            self.enemy_y + 16,
            fill="#F43F5E",
            outline="#9F1239",
            width=2,
        )
        self.line_id = self.canvas.create_line(0, 0, 0, 0, fill="#6B7280", width=2, dash=(3, 3))
        self.info_id = self.canvas.create_text(
            60,
            590,
            anchor="nw",
            font=("Segoe UI", 12),
            fill="#2D3E50",
            text="",
        )
        self.canvas.create_text(
            450,
            45,
            text="적 추적: angle = atan2(player_y - enemy_y, player_x - enemy_x)",
            font=("Segoe UI", 16, "bold"),
            fill="#1F2937",
        )
        self.canvas.create_text(
            450,
            70,
            text="적은 플레이어를 향해 일정한 속도로 이동합니다.",
            font=("Segoe UI", 11),
            fill="#4B5563",
        )

    def update(self):
        angle = math.atan2(self.player_y - self.enemy_y, self.player_x - self.enemy_x)
        self.enemy_x += self.speed * math.cos(angle)
        self.enemy_y += self.speed * math.sin(angle)
        self.canvas.coords(
            self.player_id,
            self.player_x - 16,
            self.player_y - 16,
            self.player_x + 16,
            self.player_y + 16,
        )
        self.canvas.coords(
            self.enemy_id,
            self.enemy_x - 16,
            self.enemy_y - 16,
            self.enemy_x + 16,
            self.enemy_y + 16,
        )
        self.canvas.coords(self.line_id, self.enemy_x, self.enemy_y, self.player_x, self.player_y)
        distance = math.hypot(self.player_x - self.enemy_x, self.player_y - self.enemy_y)
        self.canvas.itemconfig(
            self.info_id,
            text=f"거리: {distance:.1f}px  |  각도: {angle:.2f} rad",
        )

    def on_mouse_move(self, event):
        self.player_x = event.x
        self.player_y = event.y


class DecayCompareScene(BaseScene):
    """지수 감속 비교: 일정 감속과 지수 감속을 동시에 보여주는 시뮬레이션."""

    def setup(self):
        self.canvas.delete("all")
        self.constant_speed = 14.0
        self.exponential_speed = 14.0
        self.constant_x = 60
        self.exponential_x = 60
        self.constant_y = 220
        self.exponential_y = 420
        self.constant_history = []
        self.exponential_history = []
        self.mode = "constant"

        self.constant_ball = self.canvas.create_oval(
            self.constant_x - 8,
            self.constant_y - 8,
            self.constant_x + 8,
            self.constant_y + 8,
            fill="#3B82F6",
            outline="#1D4ED8",
        )
        self.exponential_ball = self.canvas.create_oval(
            self.exponential_x - 8,
            self.exponential_y - 8,
            self.exponential_x + 8,
            self.exponential_y + 8,
            fill="#F59E0B",
            outline="#B45309",
        )
        self.graph_rect = self.canvas.create_rectangle(80, 520, 860, 640, outline="#D1D5DB", width=2)
        self.canvas.create_text(
            450,
            45,
            text="감속 비교: 일정 감속 vs 지수 감속",
            font=("Segoe UI", 16, "bold"),
            fill="#1F2937",
        )
        self.canvas.create_text(
            450,
            70,
            text="파란 공은 speed -= constant, 주황 공은 speed *= 0.97로 감소합니다.",
            font=("Segoe UI", 11),
            fill="#4B5563",
        )
        self.canvas.create_text(120, 180, text="일정 감속", fill="#2563EB", font=("Segoe UI", 12, "bold"))
        self.canvas.create_text(120, 380, text="지수 감속", fill="#D97706", font=("Segoe UI", 12, "bold"))
        self.canvas.create_line(80, 500, 860, 500, fill="#E5E7EB")

    def update(self):
        if self.mode == "constant":
            self.constant_speed = max(0.0, self.constant_speed - 0.12)
        else:
            self.constant_speed = max(0.0, self.constant_speed - 0.12)

        self.exponential_speed *= 0.97
        self.constant_x += self.constant_speed
        self.exponential_x += self.exponential_speed

        self.canvas.coords(
            self.constant_ball,
            self.constant_x - 8,
            self.constant_y - 8,
            self.constant_x + 8,
            self.constant_y + 8,
        )
        self.canvas.coords(
            self.exponential_ball,
            self.exponential_x - 8,
            self.exponential_y - 8,
            self.exponential_x + 8,
            self.exponential_y + 8,
        )

        self.constant_history.append(self.constant_speed)
        self.exponential_history.append(self.exponential_speed)
        if len(self.constant_history) > 80:
            self.constant_history.pop(0)
            self.exponential_history.pop(0)
        self.draw_graph()

    def draw_graph(self):
        self.canvas.delete("graph_lines")
        if not self.constant_history:
            return
        width = 780
        height = 100
        x0, y0 = 80, 540
        max_speed = max(max(self.constant_history), max(self.exponential_history), 1.0)
        for index, value in enumerate(self.constant_history):
            x = x0 + index / max(1, len(self.constant_history) - 1) * width
            y = y0 - (value / max_speed) * height
            if index == 0:
                self.canvas.create_line(x, y, x, y, fill="#2563EB", width=2, tags="graph_lines")
            else:
                prev_x = x0 + (index - 1) / max(1, len(self.constant_history) - 1) * width
                prev_y = y0 - (self.constant_history[index - 1] / max_speed) * height
                self.canvas.create_line(prev_x, prev_y, x, y, fill="#2563EB", width=2, tags="graph_lines")
        for index, value in enumerate(self.exponential_history):
            x = x0 + index / max(1, len(self.exponential_history) - 1) * width
            y = y0 - (value / max_speed) * height
            if index == 0:
                self.canvas.create_line(x, y, x, y, fill="#D97706", width=2, tags="graph_lines")
            else:
                prev_x = x0 + (index - 1) / max(1, len(self.exponential_history) - 1) * width
                prev_y = y0 - (self.exponential_history[index - 1] / max_speed) * height
                self.canvas.create_line(prev_x, prev_y, x, y, fill="#D97706", width=2, tags="graph_lines")
        self.canvas.create_text(120, 520, text="속도 그래프", anchor="nw", fill="#374151", font=("Segoe UI", 10))

    def set_mode(self, mode):
        self.mode = mode
        self.reset()

    def reset(self):
        self.constant_speed = 14.0
        self.exponential_speed = 14.0
        self.constant_x = 60
        self.exponential_x = 60
        self.constant_history = []
        self.exponential_history = []
        self.canvas.coords(self.constant_ball, 52, 212, 68, 228)
        self.canvas.coords(self.exponential_ball, 52, 412, 68, 428)
        self.canvas.delete("graph_lines")


class ExplanationScene(BaseScene):
    """설명 보기: 각 시뮬레이션에서 쓰이는 수학 개념을 설명하는 화면."""

    def start(self):
        self.stop()
        self.setup()

    def setup(self):
        self.canvas.delete("all")
        text = (
            "원운동: x = r cos(t), y = r sin(t)\n"
            "캐릭터 회전: atan2()로 방향각을 계산한다.\n"
            "총알 발사: 방향벡터를 만들고, vx = speed cos(angle), vy = speed sin(angle)로 이동시킨다.\n"
            "적 추적: atan2()로 플레이어 방향을 계산해 적이 추적한다.\n"
            "감속: 일정 감속은 speed -= constant, 지수 감속은 speed *= 0.97로 표현한다."
        )
        self.canvas.create_text(
            450,
            45,
            text="수학 개념 설명",
            font=("Segoe UI", 18, "bold"),
            fill="#1F2937",
        )
        self.canvas.create_text(
            450,
            90,
            text=text,
            font=("Segoe UI", 13),
            fill="#374151",
            justify="center",
        )
        self.canvas.create_rectangle(120, 180, 780, 580, outline="#D1D5DB", width=2)
        self.canvas.create_text(
            450,
            220,
            text="게임 개발에서 삼각함수는\n회전, 방향 계산, 탄환 궤적, 추적 AI에 매우 자주 사용됩니다.",
            font=("Segoe UI", 14),
            fill="#111827",
            justify="center",
        )


class TrigGameApp:
    """메인 애플리케이션 클래스."""

    def __init__(self, root):
        self.root = root
        self.root.title("게임 속 삼각함수 시뮬레이터")
        self.root.geometry("1360x720")
        self.root.configure(bg="#F3F4F6")

        self.current_scene = None
        self.scene_map = {}
        self.button_map = {}

        self.build_ui()
        self.setup_scenes()
        self.show_scene("circle")

    def build_ui(self):
        self.left_frame = tk.Frame(self.root, width=320, bg="#FFFFFF", padx=20, pady=20)
        self.left_frame.pack(side="left", fill="y")
        self.left_frame.pack_propagate(False)

        title_font = tkfont.Font(family="Segoe UI", size=15, weight="bold")
        label_font = tkfont.Font(family="Segoe UI", size=11)

        tk.Label(
            self.left_frame,
            text="삼각함수 시뮬레이터",
            font=title_font,
            bg="#FFFFFF",
            fg="#111827",
            anchor="w",
        ).pack(anchor="w", pady=(0, 16))
        tk.Label(
            self.left_frame,
            text="각 기능을 눌러 수학 개념을 시각적으로 확인해보세요.",
            font=label_font,
            bg="#FFFFFF",
            fg="#6B7280",
            wraplength=260,
            justify="left",
        ).pack(anchor="w", pady=(0, 18))

        self.button_frame = tk.Frame(self.left_frame, bg="#FFFFFF")
        self.button_frame.pack(fill="x")

        self.scene_buttons = []
        for name, text in [
            ("circle", "원운동"),
            ("rotation", "캐릭터 회전"),
            ("bullet", "총알 발사"),
            ("enemy", "적 추적"),
            ("decay", "지수 감속"),
            ("explain", "설명 보기"),
        ]:
            btn = tk.Button(
                self.button_frame,
                text=text,
                width=24,
                height=1,
                bg="#F9FAFB",
                fg="#111827",
                bd=1,
                relief="solid",
                font=("Segoe UI", 10),
                command=lambda key=name: self.show_scene(key),
            )
            btn.pack(pady=4)
            self.scene_buttons.append(btn)
            self.button_map[name] = btn

        self.control_frame = tk.Frame(self.left_frame, bg="#FFFFFF")
        self.control_frame.pack(fill="x", pady=(16, 0))

        self.radius_var = tk.IntVar(value=180)
        self.radius_slider = tk.Scale(
            self.control_frame,
            from_=80,
            to=260,
            orient="horizontal",
            label="반지름",
            variable=self.radius_var,
            length=220,
            bg="#FFFFFF",
            fg="#111827",
        )
        self.radius_slider.pack(fill="x")

        self.decay_buttons_frame = tk.Frame(self.left_frame, bg="#FFFFFF")
        self.decay_buttons_frame.pack(fill="x", pady=(8, 0))
        self.constant_btn = tk.Button(
            self.decay_buttons_frame,
            text="일정 감속",
            width=12,
            command=lambda: self.scene_map["decay"].set_mode("constant"),
        )
        self.constant_btn.pack(side="left", padx=(0, 6))
        self.exponential_btn = tk.Button(
            self.decay_buttons_frame,
            text="지수 감속",
            width=12,
            command=lambda: self.scene_map["decay"].set_mode("exponential"),
        )
        self.exponential_btn.pack(side="left")

        self.right_frame = tk.Frame(self.root, bg="#F3F4F6")
        self.right_frame.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(self.right_frame, width=900, height=650, bg="#F8FAFC", highlightthickness=0)
        self.canvas.pack(padx=20, pady=20)
        self.canvas.bind("<Motion>", self.handle_mouse_move)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.status_label = tk.Label(
            self.right_frame,
            text="선택된 시뮬레이션이 여기에 표시됩니다.",
            bg="#F3F4F6",
            fg="#4B5563",
            font=("Segoe UI", 10),
        )
        self.status_label.pack(anchor="w", padx=20, pady=(0, 10))

    def setup_scenes(self):
        self.scene_map = {
            "circle": CircleMotionScene(self),
            "rotation": CharacterRotationScene(self),
            "bullet": BulletFireScene(self),
            "enemy": EnemyTrackingScene(self),
            "decay": DecayCompareScene(self),
            "explain": ExplanationScene(self),
        }

    def show_scene(self, name):
        if self.current_scene is not None:
            self.current_scene.stop()
        self.current_scene = self.scene_map[name]
        self.update_button_state(name)
        self.update_controls(name)
        self.status_label.config(text=f"현재 화면: {self.get_scene_name(name)}")
        self.current_scene.start()

    def update_button_state(self, selected_name):
        for key, btn in self.button_map.items():
            if key == selected_name:
                btn.config(bg="#2563EB", fg="#FFFFFF")
            else:
                btn.config(bg="#F9FAFB", fg="#111827")

    def update_controls(self, scene_name):
        if scene_name == "circle":
            self.radius_slider.pack(fill="x")
            self.decay_buttons_frame.pack_forget()
        elif scene_name == "decay":
            self.radius_slider.pack_forget()
            self.decay_buttons_frame.pack(fill="x", pady=(8, 0))
        else:
            self.radius_slider.pack_forget()
            self.decay_buttons_frame.pack_forget()

    def handle_mouse_move(self, event):
        if self.current_scene is not None:
            self.current_scene.on_mouse_move(event)

    def handle_click(self, event):
        if self.current_scene is not None:
            self.current_scene.on_click(event)

    def get_scene_name(self, name):
        mapping = {
            "circle": "원운동",
            "rotation": "캐릭터 회전",
            "bullet": "총알 발사",
            "enemy": "적 추적",
            "decay": "지수 감속",
            "explain": "설명 보기",
        }
        return mapping.get(name, "시뮬레이션")


def main():
    root = tk.Tk()
    app = TrigGameApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
