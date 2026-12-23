import math
import os
import random
import struct
import tempfile
import tkinter as tk
import wave

try:
    import winsound

    FIJO_HAS_WINSOUND = True
except ImportError:
    FIJO_HAS_WINSOUND = False


class TorresHanoiPastel3D:
    def __init__(self, val_root):
        self.root = val_root
        self.root.title("Torres de Hanoi 3D - Antartida, Pinguino Bonis y Nueva Musica")
        self.root.geometry("1200x740")
        self.root.minsize(1020, 650)
        self.root.configure(bg="#F2FAFF")

        # Paleta pastel antartica (hielo, rosa polar, lila aurora, menta glacial)
        self.bg_main = "#F2FAFF"
        self.bg_panel = "#DCEEFB"
        self.bg_canvas = "#F7FCFF"
        self.bg_side = "#EEF7FE"
        self.accent_rose = "#F06292"
        self.accent_lilac = "#9575CD"
        self.accent_mint = "#26A69A"
        self.accent_peach = "#FF9E80"
        self.accent_sky = "#5C9CE6"
        self.text_ink = "#243B53"
        self.rod_pastel = "#7EC8E3"
        self.base_pastel = "#B8E1FF"

        # Paleta de discos cilindricos 3D: (cuerpo cilindrico, sombra 3D, tapa superior iluminada)
        self.disk_3d_palette = [
            ("#FF9EBB", "#CC5E80", "#FFE0EA"),
            ("#B3E5FC", "#6BA8C7", "#E6F7FF"),
            ("#FFD180", "#C98D34", "#FFF0CC"),
            ("#A5F3E3", "#58A899", "#E0FCF6"),
            ("#E1BEE7", "#9C6EA6", "#F8ECFA"),
            ("#C5CAE9", "#7E85B5", "#EAEDFF"),
            ("#FFCCBC", "#C48774", "#FFE9E0"),
            ("#F48FB1", "#B35275", "#FFD6E5"),
            ("#80DEEA", "#4397A3", "#D4F8FC"),
            ("#Dcedc8", "#8EA872", "#F3FAEB"),
        ]

        self.confetti_colors = [
            "#FF80AB",
            "#80DEEA",
            "#CE93D8",
            "#FFD180",
            "#A5F3E3",
            "#90CAF9",
            "#F48FB1",
        ]

        self.num_disks = 3
        self.towers = {"A": [], "B": [], "C": []}
        self.disk_items = {}
        self.disk_to_tower = {}
        self.moves_queue = []
        self.trace_steps = []
        self.manual_history = []
        self.trace_cards = []
        self.active_trace_idx = 0
        self.move_count = 0
        self.is_animating = False
        self.auto_mode = False
        self.victory_shown = False
        self.sound_enabled = True
        self.music_enabled = True
        self.music_wav_path = None
        self.job_id = None
        self.ambient_id = None

        self.char_x = 180.0
        self.char_y = 480.0
        self.hop_phase = 0.0
        self.current_hop = 0.0
        self.tail_phase = 0.0
        self.aurora_phase = 0.0
        self.blink_timer = 0
        self.is_blinking = False
        self.celebrate_hop = 0.0
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.hover_tower = None
        self.confetti_particles = []

        self.clouds = [
            {"x": 120.0, "y": 48.0, "speed": 0.42, "scale": 1.0},
            {"x": 420.0, "y": 38.0, "speed": 0.30, "scale": 0.85},
            {"x": 690.0, "y": 56.0, "speed": 0.48, "scale": 1.1},
        ]
        self.snowflakes = [
            {
                "x": random.uniform(20.0, 760.0),
                "y": random.uniform(10.0, 420.0),
                "r": random.uniform(2.0, 4.3),
                "vy": random.uniform(0.9, 2.2),
                "sway": random.uniform(0.0, math.pi * 2.0),
                "speed_sway": random.uniform(0.04, 0.09),
            }
            for _ in range(36)
        ]

        self._build_ui()
        self._bind_mouse_events()
        self._init_background_music()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(50, self.prepare_session)
        self._start_ambient_loop()

    def _build_new_music_wav(self, val_filepath):
        """Genera una nueva melodia cristalina antartica en bucle."""
        val_sample_rate = 22050
        val_note_dur = 0.21
        val_samples_per_note = int(val_sample_rate * val_note_dur)

        # Nueva melodia alegre estilo carillon polar (Do mayor / La menor / Fa mayor / Sol mayor)
        val_melody = [
            523.25, 659.25, 783.99, 1046.50, 880.00, 783.99,
            659.25, 880.00, 783.99, 659.25, 587.33, 659.25,
            698.46, 880.00, 1046.50, 987.77, 880.00, 698.46,
            783.99, 987.77, 1174.66, 1046.50, 783.99, 659.25,
        ]

        val_frames = bytearray()
        for val_freq in val_melody:
            for val_i in range(val_samples_per_note):
                val_t = val_i / val_sample_rate
                val_env = math.sin(math.pi * (val_i / val_samples_per_note)) ** 0.85
                val_val = (
                    0.55 * math.sin(2.0 * math.pi * val_freq * val_t)
                    + 0.30 * math.sin(2.0 * math.pi * (val_freq * 2.0) * val_t)
                    + 0.15 * math.sin(2.0 * math.pi * (val_freq * 0.5) * val_t)
                )
                val_sample = int(max(-1.0, min(1.0, val_val * val_env * 0.12)) * 32767)
                val_frames.extend(struct.pack("<h", val_sample))

        with wave.open(val_filepath, "wb") as val_wf:
            val_wf.setnchannels(1)
            val_wf.setsampwidth(2)
            val_wf.setframerate(val_sample_rate)
            val_wf.writeframes(bytes(val_frames))

    def _init_background_music(self):
        if not FIJO_HAS_WINSOUND:
            return
        try:
            val_fd, val_path = tempfile.mkstemp(suffix=".wav", prefix="hanoi_antartida_music_")
            os.close(val_fd)
            self._build_new_music_wav(val_path)
            self.music_wav_path = val_path
            if self.music_enabled:
                self._play_background_music()
        except OSError:
            self.music_wav_path = None

    def _play_background_music(self):
        if not FIJO_HAS_WINSOUND or not self.music_wav_path or not os.path.exists(self.music_wav_path):
            return
        try:
            winsound.PlaySound(
                self.music_wav_path,
                winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC,
            )
        except RuntimeError:
            pass

    def _stop_background_music(self):
        if not FIJO_HAS_WINSOUND:
            return
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except RuntimeError:
            pass

    def toggle_music(self):
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            self.music_btn.config(text="Musica: ON", bg="#7E57C2")
            self._play_background_music()
        else:
            self.music_btn.config(text="Musica: OFF", bg="#90A4AE")
            self._stop_background_music()

    def _on_close(self):
        self._stop_background_music()
        if self.music_wav_path and os.path.exists(self.music_wav_path):
            try:
                os.remove(self.music_wav_path)
            except OSError:
                pass
        self.root.destroy()

    def _play_tone(self, val_freq, val_duration_ms):
        if not self.sound_enabled or not FIJO_HAS_WINSOUND:
            return
        if self.auto_mode and self.num_disks >= 8:
            return
        try:
            winsound.Beep(int(val_freq), int(val_duration_ms))
        except RuntimeError:
            pass

    def _play_victory_fanfare(self):
        if not self.sound_enabled or not FIJO_HAS_WINSOUND:
            return
        val_notes = [(523, 105), (659, 105), (784, 105), (1046, 210)]
        for val_idx, (val_freq, val_dur) in enumerate(val_notes):
            self.root.after(val_idx * 120, lambda val_f=val_freq, val_d=val_dur: self._play_tone(val_f, val_d))

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        if self.sound_enabled:
            self.sound_btn.config(text="Sonido: ON", bg="#26A69A")
            self._play_tone(660, 80)
        else:
            self.sound_btn.config(text="Sonido: OFF", bg="#90A4AE")

    def _build_ui(self):
        val_header = tk.Frame(self.root, bg=self.bg_panel, pady=10, padx=20)
        val_header.pack(fill="x")

        tk.Label(
            val_header,
            text="Torres de Hanoi 3D - Antartida & Pinguino (1 a 20 Discos)",
            font=("TkDefaultFont", 14, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
        ).pack(side="left")

        val_right_hdr = tk.Frame(val_header, bg=self.bg_panel)
        val_right_hdr.pack(side="right")

        self.counter_lbl = tk.Label(
            val_right_hdr,
            text="Paso: 0 / 7",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#5E35B1",
        )
        self.counter_lbl.pack(side="left", padx=(0, 10))

        self.music_btn = tk.Button(
            val_right_hdr,
            text="Musica: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#7E57C2",
            fg="white",
            activebackground="#5E35B1",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_music,
        )
        self.music_btn.pack(side="left", padx=(0, 6))

        self.sound_btn = tk.Button(
            val_right_hdr,
            text="Sonido: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#26A69A",
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_sound,
        )
        self.sound_btn.pack(side="left", padx=(0, 6))

        tk.Button(
            val_right_hdr,
            text="Manual de Usuario",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_sky,
            fg="white",
            activebackground="#4285D4",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.open_user_manual,
        ).pack(side="left")

        val_controls = tk.Frame(self.root, bg=self.bg_main, pady=8, padx=20)
        val_controls.pack(fill="x")

        tk.Label(
            val_controls,
            text="Discos (1-20):",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.disk_var = tk.IntVar(value=3)
        self.disk_spin = tk.Spinbox(
            val_controls,
            from_=1,
            to=20,
            width=4,
            textvariable=self.disk_var,
            font=("TkDefaultFont", 10),
            bg="#FFFFFF",
            fg=self.text_ink,
            command=self.on_disk_change,
        )
        self.disk_spin.pack(side="left", padx=(0, 12))

        tk.Label(
            val_controls,
            text="Velocidad:",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.speed_var = tk.IntVar(value=450)
        self.speed_scale = tk.Scale(
            val_controls,
            from_=50,
            to=1100,
            resolution=50,
            orient="horizontal",
            variable=self.speed_var,
            bg=self.bg_main,
            fg=self.text_ink,
            highlightthickness=0,
            troughcolor="#B8E1FF",
            length=115,
        )
        self.speed_scale.pack(side="left", padx=(0, 12))

        self.auto_btn = tk.Button(
            val_controls,
            text="Auto",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_rose,
            fg="white",
            activebackground=self.accent_lilac,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.toggle_auto,
        )
        self.auto_btn.pack(side="left", padx=3)

        self.step_btn = tk.Button(
            val_controls,
            text="Siguiente Paso",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_mint,
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.run_single_step,
        )
        self.step_btn.pack(side="left", padx=3)

        self.reset_btn = tk.Button(
            val_controls,
            text="Reiniciar",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_lilac,
            fg="white",
            activebackground=self.accent_rose,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.prepare_session,
        )
        self.reset_btn.pack(side="left", padx=3)

        val_main_body = tk.Frame(self.root, bg=self.bg_main, padx=20)
        val_main_body.pack(fill="both", expand=True, pady=(0, 8))

        val_left_pane = tk.Frame(val_main_body, bg=self.bg_main)
        val_left_pane.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.canvas = tk.Canvas(
            val_left_pane,
            bg=self.bg_canvas,
            highlightbackground="#90CAF9",
            highlightthickness=2,
            cursor="hand2",
        )
        self.canvas.pack(fill="both", expand=True)

        val_move_bar = tk.Frame(
            val_left_pane,
            bg=self.bg_side,
            pady=6,
            padx=10,
            highlightbackground="#90CAF9",
            highlightthickness=1,
        )
        val_move_bar.pack(fill="x", pady=(6, 0))

        tk.Label(
            val_move_bar,
            text="Desplazar Pinguino:",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.bg_side,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 6))

        val_btn_style = {
            "font": ("TkDefaultFont", 9, "bold"),
            "fg": "white",
            "relief": "flat",
            "padx": 8,
            "pady": 3,
        }

        tk.Button(
            val_move_bar, text="Izquierda", bg=self.accent_lilac,
            command=lambda: self.nudge_character(-28), **val_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            val_move_bar, text="Derecha", bg=self.accent_lilac,
            command=lambda: self.nudge_character(28), **val_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            val_move_bar, text="Subir", bg=self.accent_peach,
            command=lambda: self.adjust_lift(16), **val_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            val_move_bar, text="Bajar", bg=self.accent_peach,
            command=lambda: self.adjust_lift(-16), **val_btn_style
        ).pack(side="left", padx=(2, 10))

        tk.Button(
            val_move_bar, text="Ir Torre A", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("A"), **val_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            val_move_bar, text="Ir Torre B", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("B"), **val_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            val_move_bar, text="Ir Torre C", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("C"), **val_btn_style
        ).pack(side="left", padx=2)

        val_manual_bar = tk.Frame(
            val_left_pane,
            bg="#E3F2FD",
            pady=6,
            padx=10,
            highlightbackground="#80DEEA",
            highlightthickness=1,
        )
        val_manual_bar.pack(fill="x", pady=(4, 0))

        tk.Label(
            val_manual_bar,
            text="Modo Manual:",
            font=("TkDefaultFont", 9, "bold"),
            bg="#E3F2FD",
            fg="#1565C0",
        ).pack(side="left", padx=(0, 6))

        self.tower_var = tk.StringVar(value="A")
        for val_t_name in ("A", "B", "C"):
            tk.Radiobutton(
                val_manual_bar,
                text=f"Torre {val_t_name}",
                variable=self.tower_var,
                value=val_t_name,
                font=("TkDefaultFont", 9, "bold"),
                bg="#E3F2FD",
                fg=self.text_ink,
                selectcolor="#B3E5FC",
                command=lambda val_name=val_t_name: self.select_and_go_tower(val_name),
            ).pack(side="left", padx=3)

        self.pick_btn = tk.Button(
            val_manual_bar,
            text="Tomar Disco",
            bg="#7E57C2",
            command=self.manual_pick_disk,
            **val_btn_style,
        )
        self.pick_btn.pack(side="left", padx=(8, 3))

        self.drop_btn = tk.Button(
            val_manual_bar,
            text="Soltar en Torre",
            bg="#26A69A",
            command=self.manual_drop_disk,
            **val_btn_style,
        )
        self.drop_btn.pack(side="left", padx=3)

        val_side_pane = tk.Frame(
            val_main_body,
            width=360,
            bg=self.bg_side,
            highlightbackground="#90CAF9",
            highlightthickness=2,
        )
        val_side_pane.pack(side="right", fill="y")
        val_side_pane.pack_propagate(False)

        tk.Label(
            val_side_pane,
            text="Prueba de Escritorio (Traza)",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
            pady=8,
        ).pack(fill="x")

        self.trace_canvas = tk.Canvas(
            val_side_pane,
            bg="#FFFFFF",
            highlightthickness=0,
        )
        self.trace_scrollbar = tk.Scrollbar(
            val_side_pane,
            orient="vertical",
            command=self.trace_canvas.yview,
        )
        self.trace_inner = tk.Frame(self.trace_canvas, bg="#FFFFFF", padx=8, pady=8)

        self.trace_inner.bind(
            "<Configure>",
            lambda val_e: self.trace_canvas.configure(scrollregion=self.trace_canvas.bbox("all")),
        )
        self.trace_canvas.create_window((0, 0), window=self.trace_inner, anchor="nw")
        self.trace_canvas.configure(yscrollcommand=self.trace_scrollbar.set)

        self.trace_scrollbar.pack(side="right", fill="y")
        self.trace_canvas.pack(side="left", fill="both", expand=True)

        val_footer = tk.Frame(self.root, bg=self.bg_panel, pady=8, padx=20)
        val_footer.pack(fill="x")

        self.status_lbl = tk.Label(
            val_footer,
            text="Listo en la Antartida. Arrastra un disco 3D superior o guia al pinguino 3D.",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_panel,
            fg=self.text_ink,
        )
        self.status_lbl.pack(anchor="w")

    def _spawn_confetti(self):
        val_w_can = max(self.canvas.winfo_width(), 760)
        self.confetti_particles = []
        for _ in range(105):
            self.confetti_particles.append(
                {
                    "x": random.uniform(20.0, val_w_can - 20.0),
                    "y": random.uniform(-220.0, 20.0),
                    "vx": random.uniform(-1.8, 1.8),
                    "vy": random.uniform(2.4, 5.5),
                    "size": random.uniform(6.0, 11.5),
                    "angle": random.uniform(0.0, math.pi * 2.0),
                    "v_angle": random.uniform(-0.24, 0.24),
                    "color": random.choice(self.confetti_colors),
                }
            )

    def _update_confetti(self):
        if not self.confetti_particles:
            return
        val_w_can = max(self.canvas.winfo_width(), 760)
        val_h_can = max(self.canvas.winfo_height(), 450)
        for val_p in self.confetti_particles:
            val_p["x"] += val_p["vx"] + math.sin(val_p["angle"]) * 0.8
            val_p["y"] += val_p["vy"]
            val_p["angle"] += val_p["v_angle"]
            if val_p["y"] > val_h_can + 20:
                val_p["x"] = random.uniform(20.0, val_w_can - 20.0)
                val_p["y"] = random.uniform(-50.0, -10.0)

    def _draw_confetti(self):
        self.canvas.delete("confetti")
        for val_p in self.confetti_particles:
            val_cx, val_cy = val_p["x"], val_p["y"]
            val_r = val_p["size"] * 0.5
            val_w_factor = max(0.25, abs(math.cos(val_p["angle"])))
            val_rx = val_r * val_w_factor
            val_ry = val_r * 0.65
            self.canvas.create_rectangle(
                val_cx - val_rx, val_cy - val_ry, val_cx + val_rx, val_cy + val_ry,
                fill=val_p["color"], outline="", tags="confetti"
            )

    def _draw_victory_banner(self):
        self.canvas.delete("victory_banner")
        if not self.victory_shown:
            return

        val_w_can = max(self.canvas.winfo_width(), 760)
        val_h_can = max(self.canvas.winfo_height(), 450)
        val_box_w = min(450.0, val_w_can * 0.62)
        val_box_h = 152.0
        val_x1 = (val_w_can - val_box_w) / 2.0
        val_y1 = max(26.0, val_h_can * 0.16)
        val_x2 = val_x1 + val_box_w
        val_y2 = val_y1 + val_box_h

        self.canvas.create_rectangle(
            val_x1 + 5, val_y1 + 5, val_x2 + 5, val_y2 + 5,
            fill="#B3E5FC", outline="", tags="victory_banner"
        )
        self.canvas.create_rectangle(
            val_x1, val_y1, val_x2, val_y2,
            fill="#F7FCFF", outline="#0288D1", width=2.5, tags="victory_banner"
        )
        self.canvas.create_rectangle(
            val_x1, val_y1, val_x2, val_y1 + 34,
            fill="#E1F5FE", outline="#29B6F6", width=1.5, tags="victory_banner"
        )

        self.canvas.create_text(
            (val_x1 + val_x2) / 2.0,
            val_y1 + 17,
            text="FELICITACIONES - TORRE COMPLETADA",
            font=("TkDefaultFont", 11, "bold"),
            fill="#01579B",
            tags="victory_banner",
        )

        val_min_moves = (2 ** self.num_disks) - 1
        val_detail = f"Movimientos realizados: {self.move_count} (Minimo ideal: {val_min_moves})"
        self.canvas.create_text(
            (val_x1 + val_x2) / 2.0,
            val_y1 + 66,
            text=val_detail,
            font=("TkDefaultFont", 10, "bold"),
            fill=self.text_ink,
            tags="victory_banner",
        )
        self.canvas.create_text(
            (val_x1 + val_x2) / 2.0,
            val_y1 + 92,
            text="El pinguino celebro en la Antartida: todos los discos estan en C.",
            font=("TkDefaultFont", 9),
            fill="#5E35B1",
            tags="victory_banner",
        )

        val_btn_x1 = (val_x1 + val_x2) / 2.0 - 65
        val_btn_y1 = val_y1 + 112
        val_btn_x2 = (val_x1 + val_x2) / 2.0 + 65
        val_btn_y2 = val_y1 + 138
        val_btn_rect = self.canvas.create_rectangle(
            val_btn_x1, val_btn_y1, val_btn_x2, val_btn_y2,
            fill=self.accent_rose, outline="#AD1457", width=1.5, tags="victory_banner"
        )
        val_btn_txt = self.canvas.create_text(
            (val_btn_x1 + val_btn_x2) / 2.0,
            (val_btn_y1 + val_btn_y2) / 2.0,
            text="Jugar de Nuevo",
            font=("TkDefaultFont", 9, "bold"),
            fill="white",
            tags="victory_banner",
        )
        self.canvas.tag_bind(val_btn_rect, "<Button-1>", lambda val_e: self.prepare_session())
        self.canvas.tag_bind(val_btn_txt, "<Button-1>", lambda val_e: self.prepare_session())

    def _trigger_victory_celebration(self):
        if self.victory_shown:
            return
        self.victory_shown = True
        self.celebrate_hop = 22.0
        self._spawn_confetti()
        self._play_victory_fanfare()
        self._redraw_frame()

    def _start_ambient_loop(self):
        def tick():
            val_w_can = max(self.canvas.winfo_width(), 760)
            val_h_can = max(self.canvas.winfo_height(), 450)
            val_base_y = self._get_base_y()

            self.aurora_phase += 0.06
            for val_c in self.clouds:
                val_c["x"] += val_c["speed"]
                if val_c["x"] > val_w_can + 50:
                    val_c["x"] = -45.0

            for val_sf in self.snowflakes:
                val_sf["sway"] += val_sf["speed_sway"]
                val_sf["x"] += math.sin(val_sf["sway"]) * 0.75
                val_sf["y"] += val_sf["vy"]
                if val_sf["x"] < 0:
                    val_sf["x"] = val_w_can - 5.0
                elif val_sf["x"] > val_w_can:
                    val_sf["x"] = 5.0
                if val_sf["y"] > val_base_y + 12:
                    val_sf["x"] = random.uniform(15.0, max(120.0, val_w_can - 15.0))
                    val_sf["y"] = random.uniform(-25.0, -5.0)

            self._update_confetti()

            self.tail_phase += 0.30
            if self.celebrate_hop > 0:
                self.celebrate_hop = max(0.0, self.celebrate_hop - 2.0)

            self.blink_timer += 1
            if not self.is_blinking and self.blink_timer > 70:
                self.is_blinking = True
                self.blink_timer = 0
            elif self.is_blinking and self.blink_timer > 4:
                self.is_blinking = False
                self.blink_timer = 0

            if not self.is_animating and not self.dragging_with_mouse:
                self._redraw_frame()

            self.ambient_id = self.root.after(42, tick)

        self.ambient_id = self.root.after(42, tick)

    def _redraw_frame(self):
        self.char_y = self._get_base_y() - 5
        self.draw_scenery_and_towers()
        val_hop_total = max(self.current_hop, self.celebrate_hop)
        self.draw_character(
            self.char_x,
            self.char_y,
            hop_height=val_hop_total,
            carrying=self.carrying_disk is not None,
        )
        self._draw_confetti()
        self._draw_victory_banner()

    def _bind_mouse_events(self):
        self.canvas.bind("<ButtonPress-1>", self._on_mouse_down)
        self.canvas.bind("<B1-Motion>", self._on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_mouse_up)

    def _nearest_tower_to_x(self, val_x):
        val_rod_x = self._get_rod_x()
        return min(val_rod_x.keys(), key=lambda val_name: abs(val_rod_x[val_name] - val_x))

    def _on_mouse_down(self, val_event):
        if self.is_animating or self.auto_mode:
            return

        if self.carrying_disk is not None and not self.dragging_with_mouse:
            dst = self._nearest_tower_to_x(val_event.x)
            self.tower_var.set(dst)
            self.manual_drop_disk()
            return

        val_clicked = self.canvas.find_overlapping(val_event.x - 2, val_event.y - 2, val_event.x + 2, val_event.y + 2)
        val_target_disk = None
        for val_item_id in reversed(val_clicked):
            for val_disk_size, val_parts in self.disk_items.items():
                if val_item_id in val_parts:
                    val_src_tower = self.disk_to_tower.get(val_disk_size)
                    if val_src_tower and self.towers[val_src_tower] and self.towers[val_src_tower][-1] == val_disk_size:
                        val_target_disk = val_disk_size
                        break
            if val_target_disk is not None:
                break

        if val_target_disk is None:
            val_near_tower = self._nearest_tower_to_x(val_event.x)
            self.select_and_go_tower(val_near_tower)
            return

        val_src_tower = self.disk_to_tower[val_target_disk]
        self.tower_var.set(val_src_tower)
        self.carrying_disk = self.towers[val_src_tower].pop()
        self.disk_to_tower.pop(self.carrying_disk, None)
        self.carrying_from = val_src_tower
        self.dragging_with_mouse = True
        self.celebrate_hop = 11.0
        self._play_tone(580, 55)

        self._update_mouse_drag_visuals(val_event.x, val_event.y)
        self.status_lbl.config(
            text=f"Arrastrando disco 3D {self.carrying_disk} desde Torre {val_src_tower}... Suelta sobre otra torre."
        )

    def _on_mouse_drag(self, val_event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return
        self._update_mouse_drag_visuals(val_event.x, val_event.y)

    def _update_mouse_drag_visuals(self, val_mx, val_my):
        val_w_canvas = max(self.canvas.winfo_width(), 760)
        val_clamped_x = max(45.0, min(val_w_canvas - 45.0, float(val_mx)))
        val_nearest = self._nearest_tower_to_x(val_clamped_x)
        self.tower_var.set(val_nearest)
        self.hover_tower = val_nearest

        val_dx = (val_clamped_x - 38.0) - self.char_x
        if abs(val_dx) > 1.0:
            self.hop_phase += abs(val_dx) * 0.10
            self.char_x = max(35.0, min(val_w_canvas - 35.0, val_clamped_x - 38.0))
        val_hop = abs(math.sin(self.hop_phase)) * 18.0

        self.draw_scenery_and_towers(floating_x=val_clamped_x, floating_y=float(val_my))
        self.draw_character(self.char_x, self.char_y, hop_height=val_hop, carrying=True)
        self._draw_confetti()
        self._draw_victory_banner()

    def _on_mouse_up(self, val_event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return

        dst = self._nearest_tower_to_x(val_event.x)
        self.tower_var.set(dst)
        self.hover_tower = None
        disk = self.carrying_disk
        src = self.carrying_from

        self.dragging_with_mouse = False
        self.carrying_disk = None
        self.carrying_from = None
        self.lifted_height = 0.0

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self.towers[src].append(disk)
            self.current_hop = 0.0
            self.celebrate_hop = 6.0
            self._play_tone(240, 120)
            self._redraw_frame()
            self.status_lbl.config(
                text=f"No permitido: el disco {disk} es mas grande que el disco {self.towers[dst][-1]} en Torre {dst}."
            )
            return

        self.towers[dst].append(disk)
        if src != dst:
            self.move_count += 1
            self._play_tone(740, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Mouse Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        val_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {val_total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado con el mouse en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} soltado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def open_user_manual(self):
        val_win = tk.Toplevel(self.root)
        val_win.title("Manual de Usuario - Torres de Hanoi 3D Antartida")
        val_win.geometry("560x540")
        val_win.configure(bg="#F2FAFF")

        tk.Label(
            val_win,
            text="Manual de Usuario - Torres de Hanoi 3D",
            font=("TkDefaultFont", 13, "bold"),
            bg="#DCEEFB",
            fg="#1B4965",
            pady=10,
        ).pack(fill="x")

        val_txt_frame = tk.Frame(val_win, bg="#F2FAFF", padx=14, pady=10)
        val_txt_frame.pack(fill="both", expand=True)

        val_scroll = tk.Scrollbar(val_txt_frame, orient="vertical")
        val_text_box = tk.Text(
            val_txt_frame,
            wrap="word",
            font=("TkDefaultFont", 9),
            bg="#F7FCFF",
            fg=self.text_ink,
            padx=10,
            pady=10,
            yscrollcommand=val_scroll.set,
        )
        val_scroll.config(command=val_text_box.yview)

        val_manual_content = (
            "1. OBJETIVO DEL JUEGO\n"
            "Trasladar todos los discos cilindricos 3D (de 1 hasta 20) desde la Torre A hasta la Torre C:\n"
            "- Solo se puede mover un disco a la vez (el disco superior de cada torre).\n"
            "- Nunca se puede colocar un disco grande encima de uno mas pequeno.\n"
            "- El minimo de movimientos es (2^n) - 1.\n\n"
            "2. TEMATICA ANTARTICA Y PINGUINO 3D\n"
            "- Disfruta de aurora boreal, copos de nieve, icebergs 3D, discos cilindricos y un pinguino 3D animado.\n"
            "- Usa Musica: ON/OFF y Sonido: ON/OFF cuando quieras.\n\n"
            "3. MOVER CON EL MOUSE Y CONTROLES\n"
            "- Arrastra el disco superior de una torre con el clic izquierdo y sueltalo en otra torre.\n"
            "- Usa Auto, Siguiente Paso, Reiniciar o los botones de desplazamiento y modo manual.\n\n"
            "4. CELEBRACION FINAL\n"
            "- Al completar la Torre C aparecen el mensaje de felicitacion, confeti y fanfarria."
        )

        val_text_box.insert("1.0", val_manual_content)
        val_text_box.config(state="disabled")

        val_scroll.pack(side="right", fill="y")
        val_text_box.pack(side="left", fill="both", expand=True)

        tk.Button(
            val_win,
            text="Cerrar",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_rose,
            fg="white",
            relief="flat",
            padx=14,
            pady=5,
            command=val_win.destroy,
        ).pack(pady=(0, 10))

    def _schedule(self, val_delay_ms, val_callback):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
        self.job_id = self.root.after(max(1, int(val_delay_ms)), val_callback)

    def on_disk_change(self):
        if not self.is_animating:
            self.prepare_session()

    def _get_rod_x(self):
        val_w = self.canvas.winfo_width()
        if val_w < 200:
            val_w = 760
        return {"A": val_w * 0.22, "B": val_w * 0.50, "C": val_w * 0.78}

    def _get_base_y(self):
        val_h = self.canvas.winfo_height()
        if val_h < 200:
            val_h = 450
        return val_h - 78

    def _get_rod_top_y(self):
        return 92

    def _get_disk_metrics(self):
        val_avail_h = max(140, self._get_base_y() - self._get_rod_top_y() - 18)
        val_slot_h = val_avail_h / max(1, self.num_disks)
        val_disk_h = max(7.0, min(23.0, val_slot_h * 0.78))
        val_gap = max(1.0, min(3.0, val_slot_h * 0.18))
        return val_disk_h, val_gap

    def draw_scenery_and_towers(self, floating_x=None, floating_y=None):
        self.canvas.delete("scenery")
        self.canvas.delete("disk")
        self.disk_items.clear()
        self.disk_to_tower.clear()

        val_w = max(self.canvas.winfo_width(), 760)
        val_h = max(self.canvas.winfo_height(), 450)
        val_base_y = self._get_base_y()
        val_rod_top_y = self._get_rod_top_y()
        val_rod_x = self._get_rod_x()

        # Cielo polar pastel y aurora boreal animada
        val_wave1 = math.sin(self.aurora_phase) * 8.0
        val_wave2 = math.cos(self.aurora_phase * 0.8 + 1.2) * 7.0
        self.canvas.create_polygon(
            0, 18 + val_wave1,
            val_w * 0.35, 34 - val_wave2,
            val_w * 0.70, 16 + val_wave1,
            val_w, 30 - val_wave2,
            val_w, 68 - val_wave1,
            val_w * 0.65, 52 + val_wave2,
            val_w * 0.30, 68 - val_wave1,
            0, 54 + val_wave2,
            fill="#D5F5F0", outline="", tags="scenery"
        )
        self.canvas.create_polygon(
            val_w * 0.12, 26 - val_wave2,
            val_w * 0.48, 12 + val_wave1,
            val_w * 0.85, 28 - val_wave2,
            val_w, 22 + val_wave1,
            val_w, 46 - val_wave2,
            val_w * 0.78, 52 + val_wave1,
            val_w * 0.42, 36 - val_wave2,
            val_w * 0.10, 48 + val_wave1,
            fill="#E8D8FA", outline="", tags="scenery"
        )

        # Icebergs y montanas nevadas 3D al fondo
        val_horizon_y = val_base_y - 4
        val_icebergs = [
            (val_w * 0.08, val_horizon_y, 75, 86, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (val_w * 0.36, val_horizon_y, 65, 68, "#D4EFFA", "#A3D7F0", "#F2FBFF"),
            (val_w * 0.65, val_horizon_y, 82, 78, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (val_w * 0.90, val_horizon_y, 70, 92, "#C2E4F5", "#8BC7E6", "#EBF8FF"),
        ]
        for val_ix, val_iy, val_iw, val_ih, val_front_ice, val_side_ice, val_hi_ice in val_icebergs:
            val_peak_x = val_ix + math.sin(self.aurora_phase * 0.5 + val_ix * 0.01) * 2.5
            val_peak_y = val_iy - val_ih
            # Cara derecha sombreada del iceberg 3D
            self.canvas.create_polygon(
                val_peak_x, val_peak_y,
                val_ix + val_iw * 0.58, val_iy,
                val_ix, val_iy,
                fill=val_side_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Cara frontal iluminada del iceberg 3D
            self.canvas.create_polygon(
                val_peak_x, val_peak_y,
                val_ix, val_iy,
                val_ix - val_iw * 0.56, val_iy,
                fill=val_front_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Reflejo nevado en la cumbre
            self.canvas.create_polygon(
                val_peak_x, val_peak_y + 4,
                val_peak_x + val_iw * 0.12, val_peak_y + val_ih * 0.32,
                val_peak_x - val_iw * 0.14, val_peak_y + val_ih * 0.30,
                fill=val_hi_ice, outline="", tags="scenery"
            )

        # Nubes polares esponjosas flotantes
        for val_c in self.clouds:
            val_cx, val_cy, val_sc = val_c["x"], val_c["y"], val_c["scale"]
            self.canvas.create_oval(val_cx - 26 * val_sc, val_cy - 11 * val_sc, val_cx + 10 * val_sc, val_cy + 13 * val_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(val_cx - 8 * val_sc, val_cy - 18 * val_sc, val_cx + 22 * val_sc, val_cy + 11 * val_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(val_cx + 10 * val_sc, val_cy - 9 * val_sc, val_cx + 35 * val_sc, val_cy + 13 * val_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")

        # Copos de nieve animados cayendo
        for val_sf in self.snowflakes:
            val_sx = (val_sf["x"] / 760.0) * val_w if val_w != 760 else val_sf["x"]
            val_sy = val_sf["y"]
            val_r = val_sf["r"]
            self.canvas.create_oval(
                val_sx - val_r, val_sy - val_r, val_sx + val_r, val_sy + val_r,
                fill="#FFFFFF", outline="#B3E5FC", width=0.8, tags="scenery"
            )

        # Banquisa / suelo nevado antartico en perspectiva 3D
        self.canvas.create_rectangle(0, val_base_y + 10, val_w, val_h, fill="#E3F4FC", outline="", tags="scenery")
        self.canvas.create_line(0, val_base_y + 10, val_w, val_base_y + 10, fill="#81D4FA", width=2, tags="scenery")

        # Base principal de hielo 3D (bloque frontal + cara superior nevada)
        val_bx1, val_bx2 = val_w * 0.07, val_w * 0.93
        self.canvas.create_rectangle(
            val_bx1, val_base_y + 6, val_bx2, val_base_y + 18,
            fill="#89C4E1", outline="#1B4965", width=1, tags="scenery"
        )
        self.canvas.create_polygon(
            val_bx1 + 10, val_base_y - 4,
            val_bx2 - 10, val_base_y - 4,
            val_bx2, val_base_y + 6,
            val_bx1, val_base_y + 6,
            fill="#F2FBFF", outline="#4FC3F7", width=1.5, tags="scenery"
        )

        # Varillas cilindricas 3D polares
        for val_name, val_x in val_rod_x.items():
            val_is_sel = val_name == self.tower_var.get()
            val_is_hover = val_name == self.hover_tower
            val_main_col = "#9575CD" if val_is_hover else ("#7E57C2" if val_is_sel else "#81D4FA")
            val_shade_col = "#5E35B1" if val_is_hover else ("#512DA8" if val_is_sel else "#4FC3F7")
            val_hi_col = "#EDE7F6" if (val_is_hover or val_is_sel) else "#E1F5FE"

            # Sombra eliptica en la base para cada torre
            self.canvas.create_oval(
                val_x - 28, val_base_y - 1, val_x + 28, val_base_y + 10,
                fill="#A8D5E8", outline="", tags="scenery"
            )
            # Base cilindrica de la varilla
            self.canvas.create_oval(
                val_x - 6, val_base_y - 1, val_x + 6, val_base_y + 5,
                fill=val_shade_col, outline="#1B4965", width=1.1, tags="scenery"
            )
            # Cuerpo cilindrico de la varilla
            self.canvas.create_rectangle(
                val_x - 6, val_rod_top_y, val_x + 6, val_base_y + 2,
                fill=val_main_col, outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_rectangle(
                val_x + 1, val_rod_top_y, val_x + 6, val_base_y + 2,
                fill=val_shade_col, outline="", tags="scenery"
            )
            self.canvas.create_line(
                val_x - 3, val_rod_top_y + 2, val_x - 3, val_base_y,
                fill=val_hi_col, width=2, tags="scenery"
            )
            # Remate superior esferico 3D (cristalito de hielo/rosa pastel)
            self.canvas.create_oval(
                val_x - 8, val_rod_top_y - 9, val_x + 8, val_rod_top_y + 6,
                fill="#F48FB1" if not (val_is_sel or val_is_hover) else "#FF80AB",
                outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_oval(
                val_x - 5, val_rod_top_y - 7, val_x - 1, val_rod_top_y - 3,
                fill="#FFFFFF", outline="", tags="scenery"
            )
            self.canvas.create_text(
                val_x,
                val_base_y + 30,
                text=f"Torre {val_name}",
                font=("TkDefaultFont", 10, "bold"),
                fill="#5E35B1" if (val_is_sel or val_is_hover) else self.text_ink,
                tags="scenery",
            )

        val_disk_h, val_gap = self._get_disk_metrics()
        for val_name, val_stack in self.towers.items():
            val_x = val_rod_x[val_name]
            for val_level, val_disk_size in enumerate(val_stack):
                self.disk_to_tower[val_disk_size] = val_name
                self._create_3d_disk(val_disk_size, val_x, val_base_y, val_level, val_disk_h, val_gap)

        if self.carrying_disk is not None:
            val_sel_x = val_rod_x[self.tower_var.get()] if floating_x is None else floating_x
            val_fy = (
                max(22.0, val_rod_top_y - 26 - self.lifted_height * 0.4)
                if floating_y is None
                else max(18.0, min(val_base_y - val_disk_h - 6, floating_y - val_disk_h / 2))
            )
            self._create_floating_3d_disk(self.carrying_disk, val_sel_x, val_fy, val_disk_h)

    def _disk_coords(self, val_disk_size, val_center_x, val_base_y, val_level, val_disk_h=23.0, val_gap=3.0):
        val_max_w = 162
        val_min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            val_ratio = (val_disk_size - 1) / (self.num_disks - 1)
            width = val_min_w + val_ratio * (val_max_w - val_min_w)

        val_y2 = val_base_y - (val_level * (val_disk_h + val_gap))
        val_y1 = val_y2 - val_disk_h
        val_x1 = val_center_x - width / 2
        val_x2 = val_center_x + width / 2
        return val_x1, val_y1, val_x2, val_y2

    def _paint_3d_disk_box(self, val_x1, val_y1, val_x2, val_y2, val_disk_size, is_floating=False):
        """Dibuja un disco cilindrico 3D en perspectiva isometrica con tapa superior, cuerpo y sombra."""
        val_front_col, val_shade_col, val_top_col = self.disk_3d_palette[(val_disk_size - 1) % len(self.disk_3d_palette)]
        val_h_box = max(5.0, val_y2 - val_y1)
        val_w_box = max(20.0, val_x2 - val_x1)
        val_cx = (val_x1 + val_x2) / 2.0

        val_ry = min(6.5, max(2.2, val_h_box * 0.30))
        val_body_top = val_y1 + val_ry * 0.45
        val_body_bot = val_y2 - val_ry * 0.45
        if val_body_bot <= val_body_top + 1.5:
            val_body_top = val_y1 + 1.0
            val_body_bot = val_y2 - 1.0

        val_outline_col = "#5E35B1" if is_floating else "#1B4965"
        val_outline_w = 1.8 if (is_floating or self.num_disks <= 12) else 1.1

        # 1. Sombra proyectada debajo del cilindro 3D
        val_shadow_offset = 6.0 if is_floating else 2.5
        val_shadow_id = self.canvas.create_oval(
            val_x1 + 3, val_body_bot + val_shadow_offset - val_ry * 0.4,
            val_x2 + 4, val_body_bot + val_shadow_offset + val_ry * 1.1,
            fill="#B7DDF0", outline="", tags="disk"
        )

        # 2. Base curva inferior del cilindro (elipse)
        val_bot_oval_id = self.canvas.create_oval(
            val_x1, val_body_bot - val_ry,
            val_x2, val_body_bot + val_ry,
            fill=val_shade_col, outline=val_outline_col, width=val_outline_w, tags="disk"
        )

        # 3. Cuerpo lateral del cilindro 3D
        val_body_rect_id = self.canvas.create_rectangle(
            val_x1, val_body_top,
            val_x2, val_body_bot,
            fill=val_front_col, outline="", tags="disk"
        )
        val_shade_rect_id = self.canvas.create_rectangle(
            val_cx + val_w_box * 0.14, val_body_top,
            val_x2, val_body_bot,
            fill=val_shade_col, outline="", tags="disk"
        )
        val_spec_rect_id = self.canvas.create_rectangle(
            val_x1 + val_w_box * 0.14, val_body_top,
            val_x1 + val_w_box * 0.25, val_body_bot,
            fill=val_top_col, outline="", tags="disk"
        )
        val_left_edge = self.canvas.create_line(
            val_x1, val_body_top, val_x1, val_body_bot,
            fill=val_outline_col, width=val_outline_w, tags="disk"
        )
        val_right_edge = self.canvas.create_line(
            val_x2, val_body_top, val_x2, val_body_bot,
            fill=val_outline_col, width=val_outline_w, tags="disk"
        )

        # 4. Cara superior eliptica iluminada (tapa 3D del disco)
        val_top_oval_id = self.canvas.create_oval(
            val_x1, val_body_top - val_ry,
            val_x2, val_body_top + val_ry,
            fill=val_top_col, outline=val_outline_col, width=val_outline_w, tags="disk"
        )

        # 5. Orificio central 3D por donde pasa la varilla
        val_hole_rx = min(10.0, val_w_box * 0.14)
        val_hole_ry = max(1.2, val_ry * 0.42)
        val_hole_id = self.canvas.create_oval(
            val_cx - val_hole_rx, val_body_top - val_hole_ry,
            val_cx + val_hole_rx, val_body_top + val_hole_ry,
            fill=val_shade_col, outline=val_outline_col, width=1.0, tags="disk"
        )

        val_txt_id = None
        if val_h_box >= 11:
            val_font_sz = 8 if val_h_box >= 16 else 7
            val_txt_y = max(val_body_top + val_ry * 0.55, (val_body_top + val_body_bot) / 2.0 + 1.0)
            val_txt_id = self.canvas.create_text(
                val_cx,
                val_txt_y,
                text=str(val_disk_size),
                font=("TkDefaultFont", val_font_sz, "bold"),
                fill="#243B53",
                tags="disk",
            )
        return (
            val_body_rect_id,
            val_bot_oval_id,
            val_shade_rect_id,
            val_spec_rect_id,
            val_left_edge,
            val_right_edge,
            val_top_oval_id,
            val_hole_id,
            val_shadow_id,
            val_txt_id,
        )

    def _create_3d_disk(self, val_disk_size, val_center_x, val_base_y, val_level, val_disk_h, val_gap):
        val_x1, val_y1, val_x2, val_y2 = self._disk_coords(val_disk_size, val_center_x, val_base_y, val_level, val_disk_h, val_gap)
        self.disk_items[val_disk_size] = self._paint_3d_disk_box(val_x1, val_y1, val_x2, val_y2, val_disk_size, is_floating=False)

    def _create_floating_3d_disk(self, val_disk_size, val_center_x, val_y1, val_disk_h):
        val_max_w = 162
        val_min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            val_ratio = (val_disk_size - 1) / (self.num_disks - 1)
            width = val_min_w + val_ratio * (val_max_w - val_min_w)
        val_x1 = val_center_x - width / 2
        val_x2 = val_center_x + width / 2
        val_y2 = val_y1 + val_disk_h
        self.disk_items[val_disk_size] = self._paint_3d_disk_box(val_x1, val_y1, val_x2, val_y2, val_disk_size, is_floating=True)

    def draw_character(self, val_x, val_y, hop_height=0.0, carrying=False):
        """Dibuja un pinguino 3D bien bonis y animado con gorrito pastel, bufanda y aletas."""
        self.canvas.delete("character")
        val_py = val_y - hop_height - self.lifted_height
        val_squash = max(0.0, 1.0 - hop_height / 24.0) * 2.2
        val_waddle = math.sin(self.hop_phase * 2.2) * 3.5
        val_flap = math.sin(self.tail_phase * 1.4) * (10.0 if carrying else 5.5)

        # 1. Sombra eliptica en la nieve
        val_shadow_rx = max(12.0, 21.0 - hop_height * 0.35)
        self.canvas.create_oval(
            val_x - val_shadow_rx, val_y + 14, val_x + val_shadow_rx, val_y + 22,
            fill="#A8D5E8", outline="", tags="character"
        )

        # 2. Patitas anaranjadas 3D animadas
        val_foot_lift = min(5.0, hop_height * 0.28)
        self.canvas.create_oval(
            val_x - 14 - val_waddle, val_py + 11 - val_foot_lift,
            val_x - 2 - val_waddle, val_py + 19 - val_foot_lift,
            fill="#FFA726", outline="#E65100", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            val_x + 3 + val_waddle, val_py + 11 - val_foot_lift,
            val_x + 15 + val_waddle, val_py + 19 - val_foot_lift,
            fill="#FFB74D", outline="#E65100", width=1.3, tags="character"
        )

        # 3. Cuerpo 3D redondeado del pinguino (sombra azul noche + cuerpo + barriguita crema/blanca)
        val_bx1 = val_x - 16 - val_squash * 0.4
        val_by1 = val_py - 14 + val_squash * 0.5
        val_bx2 = val_x + 16 + val_squash * 0.4
        val_by2 = val_py + 13

        # Profundidad 3D lateral
        self.canvas.create_oval(
            val_bx1 + 2, val_by1 + 1, val_bx2 + 3, val_by2 + 1,
            fill="#1A2B42", outline="", tags="character"
        )
        self.canvas.create_oval(
            val_bx1, val_by1, val_bx2, val_by2,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Barriguita 3D suave
        self.canvas.create_oval(
            val_x - 10, val_py - 8, val_x + 11, val_py + 11,
            fill="#F7FCFF", outline="#B0BEC5", width=1.0, tags="character"
        )
        # Brillo lateral en el lomo del pinguino
        self.canvas.create_oval(
            val_bx1 + 2, val_by1 + 3, val_bx1 + 8, val_by2 - 4,
            fill="#4A6572", outline="", tags="character"
        )

        # 4. Bufanda pastel bonis con colita que ondea
        self.canvas.create_oval(
            val_x - 14, val_py - 15, val_x + 14, val_py - 8,
            fill="#FF80AB", outline="#AD1457", width=1.3, tags="character"
        )
        self.canvas.create_polygon(
            val_x - 9, val_py - 11,
            val_x - 19, val_py - 4 + val_flap * 0.35,
            val_x - 11, val_py - 2 + val_flap * 0.35,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # 5. Cabeza 3D tierna del pinguino
        val_head_bob = math.sin(self.tail_phase * 0.9) * 1.4
        val_hx = val_x + 2
        val_hy = val_py - 24 + val_head_bob

        self.canvas.create_oval(
            val_hx - 14, val_hy - 12, val_hx + 15, val_hy + 11,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Carita clara en forma de corazon/ovalada
        self.canvas.create_oval(
            val_hx - 9, val_hy - 7, val_hx + 12, val_hy + 9,
            fill="#FFFFFF", outline="", tags="character"
        )

        # Gorrito pastel con pompón
        self.canvas.create_polygon(
            val_hx - 13, val_hy - 7,
            val_hx + 1, val_hy - 23,
            val_hx + 13, val_hy - 7,
            fill="#BA68C8", outline="#6A1B9A", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            val_hx - 14, val_hy - 10, val_hx + 14, val_hy - 5,
            fill="#F8BBD0", outline="#AD1457", width=1.1, tags="character"
        )
        self.canvas.create_oval(
            val_hx - 3, val_hy - 27, val_hx + 5, val_hy - 19,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # Mejillas rosadas bien bonis
        self.canvas.create_oval(
            val_hx - 8, val_hy + 0, val_hx - 3, val_hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )
        self.canvas.create_oval(
            val_hx + 7, val_hy + 0, val_hx + 12, val_hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )

        # Ojos brillantes con parpadeo
        if self.is_blinking:
            self.canvas.create_line(val_hx - 6, val_hy - 2, val_hx - 1, val_hy - 2, fill="#102030", width=1.6, tags="character")
            self.canvas.create_line(val_hx + 4, val_hy - 2, val_hx + 9, val_hy - 2, fill="#102030", width=1.6, tags="character")
        else:
            self.canvas.create_oval(val_hx - 6, val_hy - 5, val_hx - 1, val_hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(val_hx - 5, val_hy - 4, val_hx - 3, val_hy - 2, fill="#FFFFFF", outline="", tags="character")
            self.canvas.create_oval(val_hx + 4, val_hy - 5, val_hx + 9, val_hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(val_hx + 5, val_hy - 4, val_hx + 7, val_hy - 2, fill="#FFFFFF", outline="", tags="character")

        # Piquito anaranjado 3D
        self.canvas.create_polygon(
            val_hx - 2, val_hy + 1,
            val_hx + 6, val_hy + 1,
            val_hx + 2, val_hy + 6,
            fill="#FF9800", outline="#E65100", width=1.1, tags="character"
        )

        # 6. Aletas 3D animadas (se levantan mas si lleva un disco o celebra)
        if carrying or self.celebrate_hop > 2.0:
            val_left_tip_y = val_py - 22 - val_flap * 0.4
            val_right_tip_y = val_py - 24 + val_flap * 0.4
        else:
            val_left_tip_y = val_py + 5 + val_flap * 0.6
            val_right_tip_y = val_py + 5 - val_flap * 0.6

        # Aleta izquierda
        self.canvas.create_polygon(
            val_x - 14, val_py - 7,
            val_x - 25, val_left_tip_y,
            val_x - 13, val_py + 4,
            fill="#2C3E50", outline="#102030", width=1.3, tags="character"
        )
        # Aleta derecha
        self.canvas.create_polygon(
            val_x + 14, val_py - 7,
            val_x + 25, val_right_tip_y,
            val_x + 13, val_py + 4,
            fill="#37474F", outline="#102030", width=1.3, tags="character"
        )

    def nudge_character(self, val_dx):
        if self.is_animating:
            return
        val_w = max(self.canvas.winfo_width(), 760)
        self.char_x = max(35.0, min(val_w - 35.0, self.char_x + val_dx))
        self.current_hop = 12.0
        self.celebrate_hop = 9.0
        self._play_tone(520, 40)
        self._redraw_frame()
        self._schedule(140, lambda: setattr(self, "current_hop", 0.0))

    def adjust_lift(self, val_dy):
        if self.is_animating:
            return
        self.lifted_height = max(0.0, min(90.0, self.lifted_height + val_dy))
        self.current_hop = 7.0
        self._play_tone(600, 40)
        self._redraw_frame()
        self._schedule(120, lambda: setattr(self, "current_hop", 0.0))

    def select_and_go_tower(self, val_tower_name):
        if self.is_animating:
            return
        self.tower_var.set(val_tower_name)
        val_rod_x = self._get_rod_x()
        self.char_x = val_rod_x[val_tower_name] - 38
        self.current_hop = 15.0
        self.celebrate_hop = 11.0
        self._play_tone(560, 45)
        self._redraw_frame()
        self._schedule(160, lambda: setattr(self, "current_hop", 0.0))

    def manual_pick_disk(self):
        if self.is_animating or self.auto_mode:
            return
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Ya tienes un disco levantado. Usa 'Soltar en Torre' o suelta el mouse.")
            return
        val_t_name = self.tower_var.get()
        if not self.towers[val_t_name]:
            self.status_lbl.config(text=f"La Torre {val_t_name} no tiene discos para tomar.")
            self._play_tone(260, 90)
            return

        self.carrying_disk = self.towers[val_t_name].pop()
        self.carrying_from = val_t_name
        self.celebrate_hop = 11.0
        self._play_tone(620, 60)
        self._redraw_frame()
        self.status_lbl.config(
            text=f"Disco {self.carrying_disk} tomado de Torre {val_t_name}. Elige torre destino y pulsa 'Soltar en Torre'."
        )

    def manual_drop_disk(self):
        if self.is_animating or self.auto_mode or self.carrying_disk is None:
            return
        dst = self.tower_var.get()
        disk = self.carrying_disk
        src = self.carrying_from

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self._play_tone(240, 120)
            self.status_lbl.config(
                text=f"Movimiento no valido: no puedes poner el disco {disk} sobre el disco {self.towers[dst][-1]}."
            )
            return

        self.towers[dst].append(disk)
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0

        if src != dst:
            self.move_count += 1
            self._play_tone(760, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Manual Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        val_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {val_total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado manualmente en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} colocado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def hanoi_recursivo(self, val_n, val_origen, val_auxiliar, val_destino):
        if val_n == 1:
            self.moves_queue.append((1, val_origen, val_destino))
            return
        self.hanoi_recursivo(val_n - 1, val_origen, val_destino, val_auxiliar)
        self.moves_queue.append((val_n, val_origen, val_destino))
        self.hanoi_recursivo(val_n - 1, val_auxiliar, val_origen, val_destino)

    def _clear_trace_inner(self):
        for val_widget in self.trace_inner.winfo_children():
            val_widget.destroy()
        self.trace_cards.clear()

    def _add_trace_card(self, val_step_num, val_desc, val_a_txt, val_b_txt, val_c_txt, highlight=False):
        val_card_bg = "#B3E5FC" if highlight else ("#F0F9FF" if val_step_num % 2 == 1 else "#FFFFFF")
        val_border_fg = "#0288D1" if highlight else "#90CAF9"

        val_card = tk.Frame(
            self.trace_inner,
            bg=val_card_bg,
            padx=8,
            pady=5,
            highlightbackground=val_border_fg,
            highlightthickness=1,
        )
        val_card.pack(fill="x", pady=2)

        val_title_lbl = tk.Label(
            val_card,
            text=f"Paso {val_step_num}: {val_desc}" if val_step_num > 0 else f"Inicio: {val_desc}",
            font=("TkDefaultFont", 9, "bold"),
            bg=val_card_bg,
            fg=self.text_ink,
            anchor="w",
        )
        val_title_lbl.pack(fill="x")

        val_towers_lbl = tk.Label(
            val_card,
            text=f"A:{val_a_txt} | B:{val_b_txt} | C:{val_c_txt}",
            font=("TkFixedFont", 8),
            bg=val_card_bg,
            fg="#334E68",
            anchor="w",
            wraplength=310,
            justify="left",
        )
        val_towers_lbl.pack(fill="x")
        self.trace_cards.append((val_card, val_title_lbl, val_towers_lbl))
        return val_card

    def _fmt_stack(self, val_stack):
        if len(val_stack) <= 8:
            return str(val_stack)
        return f"[{val_stack[0]}..{val_stack[-1]} ({len(val_stack)}d)]"

    def _init_trace_view(self):
        self._clear_trace_inner()
        self.active_trace_idx = 0

        if self.num_disks <= 7:
            val_sim = {
                "A": list(range(self.num_disks, 0, -1)),
                "B": [],
                "C": [],
            }
            self.trace_steps = [
                {
                    "step": 0,
                    "desc": "Estado inicial",
                    "A": self._fmt_stack(val_sim["A"]),
                    "B": self._fmt_stack(val_sim["B"]),
                    "C": self._fmt_stack(val_sim["C"]),
                }
            ]
            for val_idx, (disk, src, dst) in enumerate(self.moves_queue, start=1):
                val_sim[dst].append(val_sim[src].pop())
                self.trace_steps.append(
                    {
                        "step": val_idx,
                        "desc": f"Disco {disk}: {src} -> {dst}",
                        "A": self._fmt_stack(val_sim["A"]),
                        "B": self._fmt_stack(val_sim["B"]),
                        "C": self._fmt_stack(val_sim["C"]),
                    }
                )
            for val_idx, val_item in enumerate(self.trace_steps):
                self._add_trace_card(
                    val_item["step"], val_item["desc"], val_item["A"], val_item["B"], val_item["C"], highlight=(val_idx == 0)
                )
        else:
            val_total_moves = (2 ** self.num_disks) - 1
            self.trace_steps = []
            self._add_trace_card(
                0,
                f"Inicio ({self.num_disks} discos, min {val_total_moves} pasos)",
                self._fmt_stack(self.towers["A"]),
                "[]",
                "[]",
                highlight=True,
            )

    def _highlight_trace_step(self, val_step_num, disk=None, src=None, dst=None):
        if self.num_disks <= 7 and 0 <= val_step_num < len(self.trace_cards):
            val_prev_idx = self.active_trace_idx
            if 0 <= val_prev_idx < len(self.trace_cards):
                val_p_card, val_p_t, val_p_w = self.trace_cards[val_prev_idx]
                val_p_bg = "#F0F9FF" if val_prev_idx % 2 == 1 else "#FFFFFF"
                val_p_card.config(bg=val_p_bg, highlightbackground="#90CAF9")
                val_p_t.config(bg=val_p_bg)
                val_p_w.config(bg=val_p_bg)

            val_card, val_t_lbl, val_w_lbl = self.trace_cards[val_step_num]
            val_card.config(bg="#B3E5FC", highlightbackground="#0288D1")
            val_t_lbl.config(bg="#B3E5FC")
            val_w_lbl.config(bg="#B3E5FC")
            self.active_trace_idx = val_step_num

            self.trace_inner.update_idletasks()
            val_frac = min(1.0, max(0.0, (val_step_num / max(1, len(self.trace_cards))) - 0.15))
            self.trace_canvas.yview_moveto(val_frac)
        elif disk is not None:
            if len(self.trace_cards) > 40:
                self._clear_trace_inner()
            self._add_trace_card(
                val_step_num,
                f"Disco {disk}: {src} -> {dst}",
                self._fmt_stack(self.towers["A"]),
                self._fmt_stack(self.towers["B"]),
                self._fmt_stack(self.towers["C"]),
                highlight=True,
            )
            self.trace_inner.update_idletasks()
            self.trace_canvas.yview_moveto(1.0)

    def _append_manual_trace_card(self, val_item):
        self._add_trace_card(
            val_item["step"],
            val_item["desc"],
            self._fmt_stack(val_item["A"]),
            self._fmt_stack(val_item["B"]),
            self._fmt_stack(val_item["C"]),
            highlight=True,
        )
        self.trace_inner.update_idletasks()
        self.trace_canvas.yview_moveto(1.0)

    def prepare_session(self):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
            self.job_id = None

        self.auto_mode = False
        self.is_animating = False
        self.victory_shown = False
        self.confetti_particles.clear()
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.current_hop = 0.0
        self.celebrate_hop = 10.0
        self.hover_tower = None
        self.manual_history.clear()
        self.auto_btn.config(text="Auto", bg=self.accent_rose)

        try:
            val_n = int(self.disk_var.get())
            val_n = max(1, min(20, val_n))
        except ValueError:
            val_n = 3
        self.disk_var.set(val_n)
        self.num_disks = val_n

        self.towers = {
            "A": list(range(self.num_disks, 0, -1)),
            "B": [],
            "C": [],
        }
        self.moves_queue.clear()
        self.hanoi_recursivo(self.num_disks, "A", "B", "C")
        self.move_count = 0

        val_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: 0 / {val_total_moves}")
        self.status_lbl.config(
            text=f"Listo en la Antartida con {self.num_disks} discos 3D (minimo {val_total_moves} pasos)."
        )
        self.step_btn.config(state="normal")
        self.disk_spin.config(state="normal")

        self._init_trace_view()

        self.root.update_idletasks()
        val_rod_x = self._get_rod_x()
        self.char_x = val_rod_x[self.tower_var.get()] - 38
        self._redraw_frame()

    def toggle_auto(self):
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Primero suelta el disco que llevas.")
            return

        if self.auto_mode:
            self.auto_mode = False
            self.auto_btn.config(text="Auto", bg=self.accent_rose)
            if not self.is_animating and self.moves_queue:
                self.step_btn.config(state="normal")
            return

        if not self.moves_queue and self.move_count > 0:
            self.prepare_session()

        self.auto_mode = True
        self.auto_btn.config(text="Pausar", bg="#D81B60")
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        if not self.is_animating:
            self.run_single_step()

    def run_single_step(self):
        if self.is_animating or not self.moves_queue or self.carrying_disk is not None:
            return

        self.is_animating = True
        self.victory_shown = False
        self.lifted_height = 0.0
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        disk, src, dst = self.moves_queue.pop(0)
        self.move_count += 1
        val_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {val_total_moves}")
        self.status_lbl.config(
            text=f"Paso {self.move_count}: El pinguino 3D lleva el disco {disk} de {src} a {dst}..."
        )
        self._highlight_trace_step(self.move_count, disk=disk, src=src, dst=dst)

        self._hop_to_tower(src, lambda: self._hop_carry_to_tower(disk, src, dst))

    def _anim_steps_and_delay(self):
        if self.auto_mode and self.num_disks >= 9:
            return 3, max(1, int(self.speed_var.get() / 80))
        if self.auto_mode and self.num_disks >= 6:
            return 6, max(4, int(self.speed_var.get() / 45))
        return 14, max(12, int(self.speed_var.get() / 30))

    def _hop_to_tower(self, val_tower_name, val_on_arrived):
        self.hover_tower = val_tower_name
        val_rod_x = self._get_rod_x()
        val_target_x = val_rod_x[val_tower_name] - 38
        val_start_x = self.char_x
        val_steps, val_delay = self._anim_steps_and_delay()

        def frame(val_i):
            if val_i <= val_steps:
                val_t = val_i / val_steps
                self.char_x = val_start_x + (val_target_x - val_start_x) * val_t
                self.hop_phase += 0.42
                val_hop = abs(math.sin(val_t * math.pi * 3.0)) * 21.0
                self.current_hop = val_hop
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=val_hop, carrying=False)
                self._draw_confetti()
                self._schedule(val_delay, lambda: frame(val_i + 1))
            else:
                self.char_x = val_target_x
                self.current_hop = 0.0
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=0.0, carrying=False)
                self._draw_confetti()
                val_on_arrived()

        frame(0)

    def _hop_carry_to_tower(self, disk, src, dst):
        self.hover_tower = dst
        val_disk_h, val_gap = self._get_disk_metrics()
        val_rod_x = self._get_rod_x()
        val_base_y = self._get_base_y()

        val_src_level = len(self.towers[src]) - 1
        val_x1, val_y1, val_x2, _ = self._disk_coords(disk, val_rod_x[src], val_base_y, val_src_level, val_disk_h, val_gap)
        val_w = val_x2 - val_x1

        val_moved_disk = self.towers[src].pop()

        val_dest_cx = val_rod_x[dst]
        val_dest_level = len(self.towers[dst])
        _, val_dest_y1, _, _ = self._disk_coords(val_moved_disk, val_dest_cx, val_base_y, val_dest_level, val_disk_h, val_gap)

        val_carry_y = max(24.0, self._get_rod_top_y() - 24.0)
        val_steps, val_delay = self._anim_steps_and_delay()

        val_target_char_x = val_dest_cx - 38
        val_start_char_x = self.char_x
        val_start_cx = val_rod_x[src]

        def frame(val_i):
            if val_i <= val_steps:
                val_t = val_i / val_steps
                self.char_x = val_start_char_x + (val_target_char_x - val_start_char_x) * val_t
                self.hop_phase += 0.42
                val_hop = abs(math.sin(val_t * math.pi * 3.0)) * 22.0
                self.current_hop = val_hop

                if val_t < 0.35:
                    val_sub_t = val_t / 0.35
                    val_ncx = val_start_cx
                    val_ny1 = val_y1 + (val_carry_y - val_y1) * val_sub_t
                elif val_t < 0.75:
                    val_sub_t = (val_t - 0.35) / 0.40
                    val_ncx = val_start_cx + (val_dest_cx - val_start_cx) * val_sub_t
                    val_ny1 = val_carry_y
                else:
                    val_sub_t = (val_t - 0.75) / 0.25
                    val_ncx = val_dest_cx
                    val_ny1 = val_carry_y + (val_dest_y1 - val_carry_y) * val_sub_t

                self.draw_scenery_and_towers()
                self._paint_3d_disk_box(
                    val_ncx - val_w / 2, val_ny1, val_ncx + val_w / 2, val_ny1 + val_disk_h, val_moved_disk, is_floating=True
                )
                self.draw_character(self.char_x, self.char_y, hop_height=val_hop, carrying=True)
                self._draw_confetti()
                self._schedule(val_delay, lambda: frame(val_i + 1))
            else:
                self.towers[dst].append(val_moved_disk)
                self.hover_tower = None
                self.current_hop = 0.0
                self.celebrate_hop = 13.0
                self._play_tone(720, 50)
                self._redraw_frame()
                self.is_animating = False

                self.status_lbl.config(
                    text=f"Paso {self.move_count} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
                )

                if not self.moves_queue:
                    self.auto_mode = False
                    self.auto_btn.config(text="Auto", bg=self.accent_rose)
                    self.step_btn.config(state="disabled")
                    self.disk_spin.config(state="normal")
                    self._trigger_victory_celebration()
                    self.status_lbl.config(
                        text=f"Felicitaciones. Completado en {self.move_count} pasos."
                    )
                elif self.auto_mode:
                    val_pause_ms = 1 if self.num_disks >= 9 else max(60, int(self.speed_var.get() * 0.25))
                    self._schedule(val_pause_ms, self.run_single_step)
                else:
                    self.step_btn.config(state="normal")

        frame(0)


if __name__ == "__main__":
    val_root = tk.Tk()
    val_app = TorresHanoiPastel3D(val_root)
    val_root.mainloop()