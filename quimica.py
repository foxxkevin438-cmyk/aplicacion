"""
NeoChem: Rise of Science  —  Dr. Stone Edition  [REMASTER + CREADORES]
Codigo original 100% intacto.
Panel de creadores pixel-art integrado DENTRO del canvas del juego
(esquina inferior derecha, sobre el fondo, sin afectar gameplay).
Niveles extra agregados: 9, 10, 11, 12.
"""

import tkinter as tk
import math, time, random

# ══════════════════════════════════════════════════════════════
#  PALETA — Inspirada en Dr. Stone Battle (verdes exuberantes, madera, tierra calida)
# ══════════════════════════════════════════════════════════════
C = {
    # Cielo / ambiente
    "sky_top":     "#7EC8A0",
    "sky_mid":     "#A8D8A8",
    "sky_bot":     "#C8E6B0",

    # Terreno
    "ground":      "#8B6914",
    "grass_dark":  "#4A8A3A",
    "grass_mid":   "#5EA84A",
    "grass_light": "#78C85A",
    "dirt":        "#C8A878",
    "dirt_dark":   "#A08858",

    # Agua
    "water":       "#5AAAC8",
    "water_light": "#7ACCE8",
    "water_dark":  "#3A8AAA",

    # Madera / estructuras
    "wood":        "#C8783A",
    "wood_dark":   "#8B4A1E",
    "wood_light":  "#E8A870",
    "roof":        "#8B4A2A",
    "roof_light":  "#B8724A",
    "thatch":      "#C8A83A",
    "rope":        "#7A5A3A",

    # Rocas
    "rock":        "#9A9A8A",
    "rock_dark":   "#6A6A5A",
    "rock_light":  "#C8C8B8",

    # Sprite Senku
    "senku_hair_g": "#2A7A5A",
    "senku_hair_l": "#48A878",
    "senku_hair_w": "#D0D0C8",
    "senku_skin":   "#F0C8A0",
    "senku_mark":   "#7A4A3A",
    "senku_coat":   "#F0EDE0",
    "senku_coat_s": "#D8D0C0",
    "senku_belt":   "#8B5A2A",
    "senku_pants":  "#D0C8A8",
    "senku_boots":  "#7A5A3A",
    "senku_flask":  "#4898E8",
    "senku_eyes":   "#CC2222",
    "senku_brow":   "#2A5A3A",

    # HUD profesional
    "hud_bg":      "#1A2810",
    "hud_border":  "#3A5828",
    "hud_accent":  "#78C83A",
    "hud_gold":    "#E8C840",
    "hud_blue":    "#48B8E8",
    "hud_red":     "#E84848",
    "hud_text":    "#E8F0D8",

    # Nodos del mapa
    "node_active":  "#E8C840",
    "node_done":    "#48C878",
    "node_locked":  "#484838",
    "node_hover":   "#F0D860",
    "path_col":     "#C8A858",
    "path_dark":    "#8A6838",

    # UI misiones
    "card_bg":     "#1E2E18",
    "card_border": "#4A7A2A",
    "card2_bg":    "#162010",
    "neon_grn":    "#88FF44",
    "white":       "#FFFFFF",
    "black":       "#000000",

    # Particulas
    "p_gold":      "#FFD700",
    "p_green":     "#44FF88",
    "p_blue":      "#44AAFF",
}

# ══════════════════════════════════════════════════════════════
#  CREADORES — datos de sprite pixel-art
# ══════════════════════════════════════════════════════════════
CREATORS = [
    {
        "name": "Maria Orozco",   "role": "DISEÑO",
        "skin": "#7A4A28",  "skin2": "#5A3018",
        "hair": "#1A0C04",  "hair2": "#2A1808",
        "eye":  "#5A3018",
        "shirt": "#C84848", "shirt2": "#902828",
        "pants": "#3A3A7A", "pants2": "#2A2A5A",
        "shoes": "#1A0808",
        "hair_style": "curly",
        "accessory":  "book",
    },
    {
        "name": "Angela Alza",    "role": "QUIMICA",
        "skin": "#F0D8B8",  "skin2": "#D8C0A0",
        "hair": "#7A5A28",  "hair2": "#A88A48",
        "eye":  "#3A7A3A",
        "shirt": "#48A8C8", "shirt2": "#3088A8",
        "pants": "#4A4A4A", "pants2": "#3A3A3A",
        "shoes": "#5A3A2A",
        "hair_style": "long",
        "accessory":  "flask",
    },
    {
        "name": "Brayan Cifuentes","role": "PROG.",
        "skin": "#F0C8A0",  "skin2": "#D8B088",
        "hair": "#5A3818",  "hair2": "#7A5030",
        "eye":  "#4878B8",
        "shirt": "#2A5A2A", "shirt2": "#1A4A1A",
        "pants": "#3A3A3A", "pants2": "#2A2A2A",
        "shoes": "#3A2A1A",
        "hair_style": "short",
        "accessory":  "laptop",
    },
    {
        "name": "Kevin Monsalve",  "role": "ARTE",
        "skin": "#EED0B0",  "skin2": "#D4B898",
        "hair": "#101010",  "hair2": "#222222",
        "eye":  "#2A5A2A",
        "shirt": "#6A3A8A", "shirt2": "#4A2A6A",
        "pants": "#1A1A2A", "pants2": "#0A0A1A",
        "shoes": "#101010",
        "hair_style": "spiky",
        "accessory":  "brush",
    },
]

# ══════════════════════════════════════════════════════════════
#  NODOS DEL MAPA
# ══════════════════════════════════════════════════════════════
NODES = [
    {"id":1, "x": 75,"y":330,"name":"Despertar",    "unlocked":True,  "cleared":False},
    {"id":2, "x":185,"y":268,"name":"Tabla Perdida","unlocked":False, "cleared":False},
    {"id":3, "x":298,"y":215,"name":"Electrones",   "unlocked":False, "cleared":False},
    {"id":4, "x":418,"y":168,"name":"La Forja",     "unlocked":False, "cleared":False},
    {"id":5, "x":538,"y":118,"name":"Agua de Vida", "unlocked":False, "cleared":False},
    {"id":6, "x":592,"y":248,"name":"Lab Medico",   "unlocked":False, "cleared":False},
    {"id":7, "x":468,"y":318,"name":"Mina Roja",    "unlocked":False, "cleared":False},
    {"id":8, "x":328,"y":358,"name":"El Reactor",   "unlocked":False, "cleared":False},
    # Niveles extra
    {"id":9, "x":200,"y":358,"name":"Gases Nobles", "unlocked":False, "cleared":False},
    {"id":10,"x":120,"y":268,"name":"pH y Acidos",  "unlocked":False, "cleared":False},
    {"id":11,"x":420,"y":390,"name":"Oxido-Reduc",  "unlocked":False, "cleared":False},
    {"id":12,"x":560,"y":390,"name":"Lab Final",    "unlocked":False, "cleared":False},
]

PATH_LINKS = [
    (0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(2,5),(6,7),
    # Conexiones niveles extra
    (7,8),(8,9),(0,9),(6,10),(10,11),
]

UNLOCK_ON_CLEAR = {
    1:  [1],
    2:  [2],
    3:  [3, 5],
    4:  [4],
    5:  [5],
    6:  [6],
    7:  [7],
    8:  [8],
    9:  [9],
    10: [10],
    11: [11],
    12: [],
}

REQUIRED_FOR_VICTORY = list(range(8))   # ganar con los 8 primeros

# ══════════════════════════════════════════════════════════════
#  MISIONES
# ══════════════════════════════════════════════════════════════
MISSIONS = {
    1:{
        "title":"NIVEL 1 — EL DESPERTAR",
        "story":("Senku despierta petrificado 3700 años en el futuro.\n"
                 "Encuentra resina mezclada con tierra. Para purificarla\n"
                 "sin destruir sus propiedades, ¿que metodo aplica?"),
        "opts":["A) Filtracion tras disolver en agua caliente",
                "B) Evaporacion directa al fuego",
                "C) Decantacion con lianas"],
        "correct":0,"reward":50,
        "senku":"10 BILLONES POR CIENTO correcto!\nAl disolver en agua caliente la resina se licua\ny se filtra separandola de la tierra.",
        "fail":"Incorrecto! La evaporacion destruiria las propiedades\nde la resina. Piensa cientificamente.",
    },
    2:{
        "title":"NIVEL 2 — LA TABLA PERDIDA",
        "story":("Senku reconstruye un transmisor de radio.\n"
                 "Necesita un metaloide semiconductor del grupo 14\n"
                 "para los circuitos. ¿Cual elemento busca?"),
        "opts":["A) Hierro (Fe)","B) Silicio (Si)","C) Sodio (Na)"],
        "correct":1,"reward":60,
        "senku":"El Silicio (Si) es EL metaloide semiconductor\ndel grupo 14. Base de toda la tecnologia moderna.",
        "fail":"El Hierro es metal del grupo 8.\nEl Silicio es el correcto.",
    },
    3:{
        "title":"NIVEL 3 — ELECTRONES",
        "story":("El generador necesita un elemento cuyo ultimo\n"
                 "electron ocupe el orbital 2p4.\n"
                 "¿Cual es?"),
        "opts":["A) Oxigeno (O)","B) Carbono (C)","C) Fluor (F)"],
        "correct":0,"reward":70,
        "senku":"O (Z=8): 1s2 2s2 2p4\nCarbono:2p2  Fluor:2p5. La ciencia no miente!",
        "fail":"Carbono:2p2  |  Fluor:2p5  |  Oxigeno:2p4\nEstudia la configuracion electronica!",
    },
    4:{
        "title":"NIVEL 4 — LA FORJA",
        "story":("Senku une un metal (baja electronegatividad)\n"
                 "con un no metal (alta electronegatividad).\n"
                 "¿Que tipo de enlace se forma?"),
        "opts":["A) Covalente - atomos comparten electrones",
                "B) Ionico - transferencia de electrones",
                "C) Metalico - mar de electrones libres"],
        "correct":1,"reward":80,
        "senku":"Diferencia de electroneg. grande = ENLACE IONICO.\nEstructura cristalina, alto punto de fusion.",
        "fail":"Diferencia electroneg.>1.7 = ionico.\nCovalente ocurre entre no metales similares.",
    },
    5:{
        "title":"NIVEL 5 — AGUA DE VIDA",
        "story":("Senku prepara suero para curar aldeanos.\n"
                 "Disuelve 5.85g NaCl (M=58.5g/mol) en 500mL.\n"
                 "¿Cual es la molaridad?"),
        "opts":["A) 0.1 M","B) 0.2 M","C) 1.0 M"],
        "correct":1,"reward":90,
        "senku":"n=5.85/58.5=0.1mol\nM=0.1mol/0.5L = 0.2M",
        "fail":"n=masa/M_molar=5.85/58.5=0.1mol\nM=n/V(L)=0.1/0.5=0.2M",
    },
    6:{
        "title":"NIVEL 6 — LAB MEDICO",
        "story":("Chrome necesita NaOH 2M para el laboratorio.\n"
                 "Solo tiene solucion concentrada de 10M.\n"
                 "¿Cuantos mL para preparar 500mL al 2M?"),
        "opts":["A) 50 mL","B) 100 mL","C) 200 mL"],
        "correct":1,"reward":100,
        "senku":"C1V1=C2V2 -> 10xV1=2x500 -> V1=100mL",
        "fail":"Usa C1V1=C2V2:\n10xV1=2x500 -> V1=1000/10=100mL",
    },
    7:{
        "title":"NIVEL 7 — MINA ROJA",
        "story":("Al bajar por un grupo en la tabla periodica,\n"
                 "¿que ocurre con el radio atomico?"),
        "opts":["A) Disminuye por mayor atraccion nuclear",
                "B) Aumenta por mas capas electronicas",
                "C) Se mantiene constante"],
        "correct":1,"reward":100,
        "senku":"Cada periodo agrega una capa.\nMas capas = MAYOR radio atomico.",
        "fail":"Al bajar en un grupo se anaden capas.\nMas capas = radio atomico MAYOR.",
    },
    8:{
        "title":"NIVEL 8 — EL REACTOR",
        "story":("2H2 + O2 -> 2H2O\n"
                 "Con 4 mol de H2 y exceso de O2,\n"
                 "¿cuantos mol de H2O se producen?"),
        "opts":["A) 2 mol","B) 4 mol","C) 8 mol"],
        "correct":1,"reward":120,
        "senku":"Relacion 1:1 -> 4mol H2 -> 4mol H2O\nLa civilizacion renace!",
        "fail":"2H2:2H2O = 1:1\n4mol H2 x(2/2) = 4mol H2O",
    },
    # ── NIVELES EXTRA ─────────────────────────────────────────
    9:{
        "title":"NIVEL 9 — GASES NOBLES",
        "story":("Senku estudia la tabla periodica.\n"
                 "¿Cual de estos elementos pertenece al\n"
                 "grupo 18 (gases nobles)?"),
        "opts":["A) Cloro (Cl)","B) Argon (Ar)","C) Potasio (K)"],
        "correct":1,"reward":110,
        "senku":"Argon (Ar) es gas noble, grupo 18.\nCapa de valencia completa: no reacciona!\n1s2 2s2 2p6 3s2 3p6",
        "fail":"Cloro es grupo 17 (halogeno).\nPotasio es grupo 1 (alcalino).\nArgon pertenece al grupo 18.",
    },
    10:{
        "title":"NIVEL 10 — pH Y ACIDOS",
        "story":("Senku mide el pH de una solucion.\n"
                 "Una solucion con [H+] = 1x10^-3 M,\n"
                 "¿que pH tiene y que tipo de solucion es?"),
        "opts":["A) pH=3, acida","B) pH=11, basica","C) pH=7, neutra"],
        "correct":0,"reward":115,
        "senku":"pH = -log[H+] = -log(10^-3) = 3\npH < 7 → SOLUCION ACIDA.\nLos acidos son fundamentales en quimica!",
        "fail":"pH = -log[H+] = -log(10^-3) = 3\nLos valores de pH < 7 indican acidez.",
    },
    11:{
        "title":"NIVEL 11 — OXIDO-REDUCCION",
        "story":("En la reaccion: Zn + CuSO4 → ZnSO4 + Cu\n"
                 "¿Que especie se OXIDA?"),
        "opts":["A) Cu2+ gana electrones",
                "B) Zn pierde electrones (se oxida)",
                "C) SO4 cambia de estado"],
        "correct":1,"reward":125,
        "senku":"Zn → Zn2+ + 2e-  (OXIDACION = pierde e-)\nCu2+ + 2e- → Cu  (REDUCCION = gana e-)\nZn es el agente reductor!",
        "fail":"Oxidacion = PERDIDA de electrones.\nZn pasa de 0 a +2: pierde 2 electrones.\nZn se oxida, Cu2+ se reduce.",
    },
    12:{
        "title":"NIVEL 12 — LAB FINAL",
        "story":("¡Prueba maestra de Senku!\n"
                 "¿Cuantos isomeros estructurales tiene\n"
                 "el butano (C4H10)?"),
        "opts":["A) 1 isomero","B) 2 isomeros","C) 4 isomeros"],
        "correct":1,"reward":150,
        "senku":"C4H10 tiene 2 isomeros:\n1) n-butano (cadena recta)\n2) isobutano (2-metilpropano, ramificado)\n¡10 billones por ciento!",
        "fail":"C4H10 tiene exactamente 2 isomeros:\nn-butano e isobutano (2-metilpropano).\nNo confundir con C5H12 que tiene 3.",
    },
}


# ══════════════════════════════════════════════════════════════
#  CLASE PRINCIPAL  —  codigo original 100% intacto
# ══════════════════════════════════════════════════════════════
class NeoChem(tk.Tk):
    W, H  = 700, 460
    HUD   = 58
    FPS   = 120
    LIVES = 3

    def __init__(self):
        super().__init__()
        self.title("NeoChem: Rise of Science — Dr. Stone Edition")
        self.resizable(False, False)
        self.configure(bg=C["hud_bg"])
        self._init_state()
        self._build_ui()
        self._bind_keys()
        self._loop()

    def _init_state(self):
        self.coins     = 0
        self.energy    = 100
        self.lives     = self.LIVES
        self.level     = 1
        self.game_over = False
        self.victory   = False
        self.nodes     = [dict(n) for n in NODES]
        self.cur_node  = 0
        self.px        = float(self.nodes[0]["x"])
        self.py        = float(self.nodes[0]["y"])
        self.walking   = False
        self.walk_from = 0
        self.walk_to   = -1
        self.walk_prog = 0.0
        self.walk_dir  = 1
        self.anim_tick = 0
        self.particles = []
        self.rng_bg    = random.Random(12345)
        self.clouds = [
            {"x": 40, "y": 30, "speed": 0.15, "w": 60, "h": 22},
            {"x": 200,"y": 50, "speed": 0.12, "w": 50, "h": 18},
            {"x": 370,"y": 20, "speed": 0.18, "w": 70, "h": 26},
            {"x": 560,"y": 40, "speed": 0.10, "w": 55, "h": 20},
        ]
        self.fish = [
            {"x": 450, "y": 320, "phase": 0.0, "speed": 0.02},
            {"x": 490, "y": 328, "phase": 1.5, "speed": 0.015},
        ]
        self.water_sparkles = []
        # Estado del panel de creadores
        self.cr_hover   = -1
        self.cr_visible = True   # siempre visible, mini panel

    def _build_ui(self):
        for w in self.winfo_children():
            w.destroy()

        # ── HUD superior profesional ──────────────────────────
        hud = tk.Frame(self, bg=C["hud_bg"], height=self.HUD)
        hud.pack(fill="x")
        hud.pack_propagate(False)

        hud_border = tk.Frame(self, bg=C["hud_border"], height=2)
        hud_border.pack(fill="x")

        fnt_title = ("Courier", 13, "bold")
        fnt_stat  = ("Courier", 9,  "bold")
        fnt_lives = ("Courier", 12, "bold")

        logo_frame = tk.Frame(hud, bg=C["hud_bg"])
        logo_frame.pack(side="left", padx=10)
        tk.Label(logo_frame, text="NEO", bg=C["hud_bg"], fg=C["hud_accent"],
                 font=("Courier", 14, "bold")).pack(side="left")
        tk.Label(logo_frame, text="CHEM", bg=C["hud_bg"], fg=C["hud_gold"],
                 font=("Courier", 14, "bold")).pack(side="left")

        stats_frame = tk.Frame(hud, bg=C["hud_bg"])
        stats_frame.pack(side="left", padx=16)

        self.lbl_coins  = self._hud_stat(stats_frame, "⬡ 000",  C["hud_gold"])
        self.lbl_energy = self._hud_stat(stats_frame, "⚡ 100%", C["hud_blue"])
        self.lbl_level  = self._hud_stat(stats_frame, "LV 1",   C["hud_accent"])

        energy_frame = tk.Frame(hud, bg=C["hud_bg"])
        energy_frame.pack(side="left", padx=6)
        tk.Label(energy_frame, text="STAMINA", bg=C["hud_bg"], fg=C["hud_text"],
                 font=("Courier", 7, "bold")).pack()
        self.energy_canvas = tk.Canvas(energy_frame, width=100, height=10,
                                       bg="#0A140A", highlightthickness=1,
                                       highlightbackground=C["hud_border"])
        self.energy_canvas.pack()

        self.lbl_lives = tk.Label(hud, text="♥ ♥ ♥", bg=C["hud_bg"], fg=C["hud_red"],
                                   font=fnt_lives)
        self.lbl_lives.pack(side="right", padx=16)
        tk.Label(hud, text="VIDAS", bg=C["hud_bg"], fg=C["hud_text"],
                 font=("Courier", 7)).pack(side="right")

        # Botón de menú ⋮ con creadores
        menu_btn = tk.Button(hud, text="⋮", bg=C["hud_accent"], fg=C["hud_bg"],
                             font=("Courier", 16, "bold"), padx=8, pady=0,
                             command=self._show_creators_menu,
                             activebackground=C["hud_gold"], activeforeground=C["hud_bg"],
                             relief="flat", bd=0)
        menu_btn.pack(side="right", padx=8)

        self.cv = tk.Canvas(self, width=self.W, height=self.H,
                            highlightthickness=0)
        self.cv.pack()

        ctrl_bar = tk.Frame(self, bg="#111A0A", height=22)
        ctrl_bar.pack(fill="x")
        ctrl_bar.pack_propagate(False)
        tk.Label(ctrl_bar,
                 text="◄ ► Mover    SPACE/ENTER Entrar al nivel    Click en nodo",
                 bg="#111A0A", fg="#4A6A3A", font=("Courier", 8)).pack(side="left", padx=12)

        self.cv.bind("<Button-1>", self._on_click)
        self.cv.bind("<Motion>",   self._on_motion)

    def _hud_stat(self, parent, text, color):
        lbl = tk.Label(parent, text=text, bg=C["hud_bg"], fg=color,
                       font=("Courier", 10, "bold"), padx=8)
        lbl.pack(side="left")
        return lbl

    def _bind_keys(self):
        self.bind("<Left>",   lambda e: self._move_dir(-1))
        self.bind("<Right>",  lambda e: self._move_dir( 1))
        self.bind("<a>",      lambda e: self._move_dir(-1))
        self.bind("<d>",      lambda e: self._move_dir( 1))
        self.bind("<space>",  lambda e: self._enter_node())
        self.bind("<Return>", lambda e: self._enter_node())

    def _loop(self):
        if not self.winfo_exists():
            return
        t0 = time.perf_counter()
        self._update()
        self._draw()
        elapsed = int((time.perf_counter()-t0)*1000)
        self.after(max(1, 1000//self.FPS - elapsed), self._loop)

    # ── Update — ORIGINAL INTACTO ─────────────────────────────
    def _update(self):
        if self.game_over or self.victory:
            self.anim_tick += 1
            return
        self.anim_tick += 1
        tick = self.anim_tick

        for cl in self.clouds:
            cl["x"] = (cl["x"] + cl["speed"]) % (self.W + 100)

        for f in self.fish:
            f["phase"] += f["speed"]
            f["x"] -= 0.4
            if f["x"] < 420: f["x"] = 530

        if tick % 8 == 0:
            self.water_sparkles.append({
                "x": random.randint(425, 545), "y": random.randint(305, 340),
                "life": 15, "max_life": 15
            })
        self.water_sparkles = [s for s in self.water_sparkles if s["life"] > 0]
        for s in self.water_sparkles:
            s["life"] -= 1

        if self.walking and self.walk_to >= 0:
            self.walk_prog += 0.034
            if self.walk_prog >= 1.0:
                self.walk_prog = 1.0
                self.walking   = False
                self.cur_node  = self.walk_to
                n = self.nodes[self.cur_node]
                self.px, self.py = float(n["x"]), float(n["y"])
                self.walk_to   = -1
                self._spawn_particles(self.px, self.py-14, C["p_gold"], 12)
            else:
                frm = self.nodes[self.walk_from]
                to  = self.nodes[self.walk_to]
                t   = self.walk_prog
                self.px = frm["x"] + (to["x"]-frm["x"])*t
                self.py = frm["y"] + (to["y"]-frm["y"])*t - math.sin(t*math.pi)*18
                dx = to["x"] - frm["x"]
                if dx != 0:
                    self.walk_dir = 1 if dx > 0 else -1

        self.particles = [p for p in self.particles if p["life"]>0]
        for p in self.particles:
            p["life"] -= 1; p["x"] += p["vx"]; p["y"] += p["vy"]; p["vy"] += 0.14

        # HUD — ORIGINAL INTACTO
        self.lbl_coins.config(text=f"⬡ {self.coins:03d}")
        self.lbl_energy.config(text=f"⚡ {self.energy}%")
        self.lbl_level.config(text=f"LV {self.level}")
        h = "♥ " * self.lives + "♡ " * (self.LIVES - self.lives)
        self.lbl_lives.config(text=h.strip())

        self.energy_canvas.delete("all")
        ew = int(self.energy)
        color = C["hud_accent"] if self.energy > 50 else (C["hud_gold"] if self.energy > 25 else C["hud_red"])
        self.energy_canvas.create_rectangle(0, 0, ew, 10, fill=color, outline="")
        self.energy_canvas.create_rectangle(ew, 0, 100, 10, fill="#0A180A", outline="")

    # ══════════════════════════════════════════════════════════
    #  DRAW PRINCIPAL — original + creadores
    # ══════════════════════════════════════════════════════════
    def _draw(self):
        self.cv.delete("all")
        if self.game_over:
            self._draw_game_over(); return
        if self.victory:
            self._draw_victory(); return
        self._draw_bg()
        self._draw_structures()
        self._draw_paths()
        self._draw_nodes()
        self._draw_particles()
        self._draw_player()
        self._draw_water_fx()
        # Panel creadores — MOVIDO a menú emergente ⋮
        # self._draw_creators_panel()

    # ══════════════════════════════════════════════════════════
    #  FONDO — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_bg(self):
        cv = self.cv
        W, H = self.W, self.H
        tick = self.anim_tick

        for i in range(8):
            t = i / 7
            r1,g1,b1 = 0x7E,0xC8,0xA0
            r2,g2,b2 = 0xA8,0xD8,0xA8
            r = int(r1 + (r2-r1)*t); g = int(g1 + (g2-g1)*t); b = int(b1 + (b2-b1)*t)
            y0 = int(H*0.0 + (H*0.42)*t/7*i)
            y1 = int(H*0.0 + (H*0.42)*(t+1/7)*i + H*0.42/7)
            cv.create_rectangle(0, y0, W, y0+H//8, fill=f"#{r:02X}{g:02X}{b:02X}", outline="")

        for cl in self.clouds:
            x,y,w,h2 = cl["x"],cl["y"],cl["w"],cl["h"]
            cv.create_oval(x+4,y+4,x+w+4,y+h2+4,fill="#B0C8A8",outline="")
            cv.create_oval(x,y,x+w,y+h2,fill="#EEFAF0",outline="#D8EED8")
            cv.create_oval(x+w//4,y-h2//3,x+w*3//4,y+h2//2,fill="#F8FCF8",outline="")
            cv.create_oval(x+w//3,y-h2//4,x+w,y+h2*2//3,fill="#F0FAF0",outline="")

        mts = [(0,185),(95,145),(190,158),(285,138),(380,150),(475,142),(570,155),(670,148),(700,185)]
        cv.create_polygon(mts, fill="#6A9A7A", outline="")
        cv.create_polygon([(95,145),(115,155),(75,162)], fill="#8ABE9A", outline="")
        cv.create_polygon([(285,138),(305,148),(265,155)], fill="#8ABE9A", outline="")
        cv.create_polygon([(475,142),(495,152),(455,158)], fill="#8ABE9A", outline="")

        for tx in range(0, W+20, 22):
            th = 30 + 10*math.sin(tx*0.13)
            cv.create_rectangle(tx-11, int(175-th), tx+11, 200, fill="#3A6A2A", outline="")
            cv.create_oval(tx-14, int(160-th), tx+14, int(190-th), fill="#4A8A3A", outline="")
            cv.create_oval(tx-10, int(152-th), tx+10, int(178-th), fill="#5AA04A", outline="")

        cv.create_rectangle(0, 185, W, H, fill=C["grass_mid"], outline="")

        rng = random.Random(9999)
        for _ in range(80):
            gx = rng.randint(0, W); gy = rng.randint(190, H-50)
            gs = rng.randint(12, 35)
            gc = rng.choice([C["grass_dark"], C["grass_light"], "#6ABE50"])
            cv.create_oval(gx-gs,gy-gs//2,gx+gs,gy+gs//2, fill=gc, outline="")

        river_pts = [415,300, 425,295, 445,300, 465,308, 480,315,
                     500,320, 520,318, 540,312, 555,305, 565,300,
                     580,308, 590,320, 580,335, 560,340, 540,338,
                     520,335, 500,340, 480,345, 460,340, 440,332,
                     425,320, 418,310]
        cv.create_polygon(river_pts, fill=C["water_dark"], outline="")

        river_inner = [420,302, 438,298, 458,306, 478,314,
                       500,318, 525,315, 545,308, 562,302,
                       578,312, 582,325, 565,334, 545,332,
                       520,330, 500,335, 475,338, 455,332,
                       435,324, 422,314]
        cv.create_polygon(river_inner, fill=C["water"], outline="")

        wave_off = math.sin(tick * 0.05) * 3
        for wx in range(425, 575, 18):
            wy = 315 + int(wave_off) + int(3*math.sin(wx*0.15 + tick*0.06))
            cv.create_oval(wx,wy,wx+12,wy+3, fill=C["water_light"], outline="")

        cv.create_rectangle(414,296, 590,302, fill="#D8C898", outline="")
        cv.create_rectangle(414,336, 590,342, fill="#D8C898", outline="")

        for f in self.fish:
            fx = int(f["x"]); fy = int(500 + math.sin(f["phase"])*6)
            fy = min(fy, 328)
            cv.create_oval(fx-5,fy-2,fx+5,fy+2, fill=C["water_light"], outline=C["water_dark"])
            cv.create_polygon([fx+5,fy, fx+10,fy-3, fx+10,fy+3], fill=C["water_light"], outline="")

        path_ground = [0,390, 700,390, 700,420, 0,420]
        cv.create_polygon(path_ground, fill=C["dirt"], outline="")
        for cx2 in range(0, W, 30):
            cv.create_oval(cx2+5,392,cx2+20,398, fill=C["dirt_dark"], outline="")

        for gx2 in range(0, W, 7):
            gh = random.Random(gx2*7).randint(6, 14)
            gc2 = random.Random(gx2*13).choice([C["grass_dark"], C["grass_mid"], "#4A9A3A"])
            cv.create_line(gx2, H-60, gx2+2, H-60-gh, fill=gc2, width=2)
            cv.create_line(gx2+1, H-58, gx2+4, H-58-gh+3, fill="#5AB04A", width=1)

    def _draw_water_fx(self):
        cv = self.cv
        for s in self.water_sparkles:
            a = s["life"] / s["max_life"]
            r = int(3 * a)
            cv.create_oval(s["x"]-r, s["y"]-r, s["x"]+r, s["y"]+r,
                          fill=C["water_light"], outline="")

    # ══════════════════════════════════════════════════════════
    #  ESTRUCTURAS — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_structures(self):
        cv = self.cv

        cv.create_rectangle(48, 240, 118, 300, fill=C["wood"], outline=C["wood_dark"], width=2)
        cv.create_rectangle(110, 244, 120, 300, fill=C["wood_dark"], outline="")
        cv.create_rectangle(58, 254, 78, 272, fill="#88C8E8", outline=C["wood_dark"])
        cv.create_line(68, 254, 68, 272, fill=C["wood_dark"])
        cv.create_line(58, 263, 78, 263, fill=C["wood_dark"])
        cv.create_rectangle(86, 272, 108, 300, fill=C["wood_dark"], outline=C["wood"])
        cv.create_oval(86, 268, 108, 296, fill=C["wood_dark"], outline=C["wood"])
        cv.create_polygon([48,244, 83,192, 118,244], fill=C["roof"], outline=C["wood_dark"])
        cv.create_polygon([53,244, 83,196, 113,244], fill=C["roof_light"], outline="")
        cv.create_polygon([60,244, 83,202, 106,244], fill=C["thatch"], outline="")
        cv.create_rectangle(92, 198, 102, 228, fill=C["rock"], outline=C["rock_dark"])
        for si in range(3):
            st = self.anim_tick * 0.04 + si * 0.8
            sx = 97 + int(4 * math.sin(st))
            sy = 195 - si * 10
            sr = 4 + si * 2
            alpha = max(0, 1 - si * 0.3)
            smoke_c = f"#{int(200*alpha):02X}{int(200*alpha):02X}{int(180*alpha):02X}"
            cv.create_oval(sx-sr, sy-sr, sx+sr, sy+sr, fill=smoke_c, outline="")

        mill_x, mill_y = 340, 230
        cv.create_rectangle(mill_x-22, mill_y-35, mill_x+22, mill_y+15,
                           fill=C["wood"], outline=C["wood_dark"], width=2)
        cv.create_polygon([mill_x-26, mill_y-32, mill_x, mill_y-62, mill_x+26, mill_y-32],
                         fill=C["roof"], outline=C["wood_dark"])
        cv.create_polygon([mill_x-22, mill_y-32, mill_x, mill_y-58, mill_x+22, mill_y-32],
                         fill=C["roof_light"], outline="")
        wheel_angle = self.anim_tick * 0.04
        for spoke in range(8):
            ang = wheel_angle + spoke * math.pi / 4
            wx1 = mill_x + 30; wy1 = mill_y
            wx2 = wx1 + int(18 * math.cos(ang))
            wy2 = wy1 + int(18 * math.sin(ang))
            cv.create_line(wx1, wy1, wx2, wy2, fill=C["wood"], width=3)
        cv.create_oval(mill_x+12, mill_y-18, mill_x+48, mill_y+18,
                      fill="", outline=C["wood_dark"], width=3)
        cv.create_oval(mill_x+20, mill_y-10, mill_x+40, mill_y+10,
                      fill=C["wood_light"], outline=C["wood_dark"], width=2)

        cv.create_rectangle(232, 270, 282, 310, fill=C["rock"], outline=C["rock_dark"], width=2)
        cv.create_rectangle(240, 258, 274, 272, fill=C["rock_dark"], outline=C["rock"], width=1)
        cv.create_rectangle(243, 252, 271, 260, fill="#5A5A4A", outline=C["rock_dark"])
        ember_bright = 0.5 + 0.5 * math.sin(self.anim_tick * 0.18)
        ember_c = f"#{int(255*ember_bright):02X}{int(100*ember_bright):02X}00"
        cv.create_oval(254, 278, 266, 286, fill=ember_c, outline="")
        cv.create_oval(257, 280, 263, 284, fill="#FFDD88", outline="")
        cv.create_line(252, 258, 248, 244, fill=C["wood_dark"], width=3)
        cv.create_rectangle(244, 238, 258, 248, fill=C["rock_dark"], outline=C["rock"])

        bx, by = 580, 290
        cv.create_oval(bx-14, by-8, bx+14, by+8, fill=C["wood_dark"], outline=C["wood"])
        cv.create_rectangle(bx-14, by-20, bx+14, by+0, fill=C["wood"], outline=C["wood_dark"])
        cv.create_oval(bx-14, by-32, bx+14, by-18, fill=C["wood_light"], outline=C["wood_dark"])
        for band_y in [by-24, by-12]:
            cv.create_rectangle(bx-15, band_y, bx+15, band_y+3, fill=C["rock_dark"], outline="")
        self._draw_flask_iso(bx-8, by-42, C["senku_flask"])
        self._draw_flask_iso(bx+4, by-38, "#E84848")

        tree_positions = [(20,360),(160,375),(380,368),(630,362),(680,358)]
        for tx, ty in tree_positions:
            cv.create_rectangle(tx-5, ty-30, tx+5, ty+5, fill=C["wood_dark"], outline=C["wood"])
            cv.create_oval(tx-22, ty-68, tx+22, ty-28, fill=C["grass_dark"], outline="")
            cv.create_oval(tx-18, ty-76, tx+18, ty-38, fill=C["grass_mid"], outline="")
            cv.create_oval(tx-12, ty-82, tx+12, ty-50, fill=C["grass_light"], outline="")
            cv.create_oval(tx-8, ty-80, tx+4, ty-60, fill="#9AE06A", outline="")

        rock_positions = [(138,370),(295,355),(500,350),(655,365)]
        for rx, ry in rock_positions:
            cv.create_oval(rx-12,ry-7,rx+12,ry+7, fill=C["rock_dark"], outline="")
            cv.create_oval(rx-16,ry-5,rx-2,ry+6, fill=C["rock"], outline=C["rock_dark"])
            cv.create_oval(rx+2,ry-6,rx+18,ry+5, fill=C["rock"], outline=C["rock_dark"])
            cv.create_oval(rx-6,ry-9,rx+6,ry-2, fill=C["rock_light"], outline="")

        for sx, sy in [(110,352),(510,272),(600,355)]:
            cv.create_line(sx,sy,sx+10,sy-32, fill=C["wood"], width=3)
            cv.create_polygon([sx+10,sy-32, sx+6,sy-42, sx+14,sy-42,
                               sx+18,sy-32], fill=C["rock_light"], outline=C["rock_dark"])
            for ri in range(2):
                cv.create_line(sx+2+ri*5,sy-12-ri*8, sx+6+ri*5,sy-16-ri*8,
                               fill=C["rope"], width=1)

    def _draw_flask_iso(self, x, y, color):
        cv = self.cv
        cv.create_rectangle(x-2,y-14,x+2,y-6, fill="#C0D0C8",outline=C["rock_dark"])
        cv.create_polygon([x-2,y-6,x-7,y+2,x+7,y+2,x+2,y-6],
                         fill="#D8E8E0",outline=C["rock_dark"])
        cv.create_polygon([x-3,y-4,x-6,y+1,x+6,y+1,x+3,y-4],
                         fill=color,outline="")
        cv.create_oval(x+1,y-3,x+4,y,fill="#FFFFFF",outline="")
        cv.create_rectangle(x-3,y-16,x+3,y-14,fill=C["wood_dark"],outline="")

    # ══════════════════════════════════════════════════════════
    #  PATHS — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_paths(self):
        cv = self.cv
        for ai,bi in PATH_LINKS:
            a,b  = self.nodes[ai],self.nodes[bi]
            unlk = a["unlocked"] and b["unlocked"]
            cv.create_line(a["x"]+2,a["y"]+2,b["x"]+2,b["y"]+2,
                          fill="#3A2A10",width=10,smooth=True)
            cv.create_line(a["x"],a["y"],b["x"],b["y"],
                          fill=C["path_dark"] if unlk else "#2A2010",width=10,smooth=True)
            cv.create_line(a["x"],a["y"],b["x"],b["y"],
                          fill=C["path_col"] if unlk else "#1E180A",width=6,smooth=True)
            if unlk:
                for s in range(1,7):
                    t = s/7
                    rx = int(a["x"]+(b["x"]-a["x"])*t)
                    ry = int(a["y"]+(b["y"]-a["y"])*t)
                    cv.create_oval(rx-4,ry-4,rx+4,ry+4,fill=C["dirt_dark"],outline=C["path_dark"])
                    cv.create_oval(rx-2,ry-2,rx+2,ry+2,fill=C["dirt"],outline="")

    # ══════════════════════════════════════════════════════════
    #  NODOS — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_nodes(self):
        cv   = self.cv
        tick = self.anim_tick
        for i, node in enumerate(self.nodes):
            x, y   = node["x"], node["y"]
            is_cur = (i == self.cur_node)
            r      = 20

            cv.create_oval(x-r+4,y-r+6,x+r+4,y+r+6,fill="#1A1408",outline="")
            cv.create_oval(x-r-2,y-r+4,x+r+2,y+r+8,fill=C["wood_dark"],outline="")
            cv.create_oval(x-r,  y-r,  x+r,  y+r,  fill=C["wood"],     outline=C["wood_dark"],width=2)

            if node["cleared"]:
                inner = C["node_done"]
                glow  = "#88FFAA"
            elif not node["unlocked"]:
                inner = C["node_locked"]
                glow  = "#404030"
            else:
                pulse = 0.6 + 0.4*math.sin(tick*0.10 + i*0.8)
                if is_cur:
                    v     = int(200*pulse + 55)
                    inner = f"#{v:02X}{int(v*0.8):02X}00"
                    glow  = C["hud_gold"]
                else:
                    inner = C["node_active"] if node["unlocked"] else C["node_locked"]
                    glow  = "#CCAA44"

            cv.create_oval(x-r+3,y-r+3,x+r-3,y+r-3,fill=inner,outline=glow,width=2)
            cv.create_arc(x-r+4,y-r+4,x+r-4,y-r+12,start=30,extent=120,
                         style="arc",outline=glow,width=2)

            text_color = C["white"] if node["unlocked"] else "#888870"
            cv.create_text(x,y+1,text=str(node["id"]),fill="#000000",font=("Courier",12,"bold"))
            cv.create_text(x,y,  text=str(node["id"]),fill=text_color, font=("Courier",12,"bold"))

            if node["cleared"]:
                cv.create_text(x,y-r-6,text="★",fill=C["hud_gold"],font=("Courier",9,"bold"))

            if node["unlocked"]:
                name = node["name"]
                nc   = C["hud_accent"] if node["cleared"] else C["hud_text"]
                cv.create_rectangle(x-36,y+r+4,x+36,y+r+17,fill=C["wood_dark"],outline=C["wood"])
                cv.create_rectangle(x-35,y+r+5,x+35,y+r+16,fill="#2A1E0A",outline="")
                cv.create_text(x,y+r+10,text=name,fill=nc,font=("Courier",6,"bold"),width=74)

            if is_cur and not self.walking:
                ay = y - r - 14 + int(5*math.sin(tick*0.14))
                cv.create_polygon([x-6,ay,x+6,ay,x,ay+9],
                                 fill=C["hud_gold"],outline=C["hud_accent"])
                cv.create_polygon([x-4,ay+1,x+4,ay+1,x,ay+7],
                                 fill=C["white"],outline="")

    # ══════════════════════════════════════════════════════════
    #  SPRITE SENKU — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_player(self):
        cv  = self.cv
        px  = int(self.px)
        py  = int(self.py)
        f   = (self.anim_tick // 5) % 4 if self.walking else 0
        arm = int(4 * math.sin(f * math.pi / 2))
        S   = 2
        d   = self.walk_dir

        def r(rx, ry, rw, rh, fill, ol=""):
            if d == -1:
                rx = -(rx + rw)
            cv.create_rectangle(
                px + rx*S,      py + ry*S,
                px + (rx+rw)*S, py + (ry+rh)*S,
                fill=fill, outline=ol)

        def oval(rx, ry, rw, rh, fill, ol=""):
            if d == -1:
                rx = -(rx + rw)
            cv.create_oval(
                px + rx*S,      py + ry*S,
                px + (rx+rw)*S, py + (ry+rh)*S,
                fill=fill, outline=ol)

        cv.create_oval(px-14,py+16,px+14,py+20,fill="#1A1408",outline="")

        r(-4, 7, 3, 4, C["senku_boots"])
        r(-4, 9, 3, 2, C["wood_dark"])
        r( 1, 7, 3, 4, C["senku_boots"])
        r( 1, 9, 3, 2, C["wood_dark"])

        r(-4, 3, 7, 5, C["senku_pants"])
        r(-4, 6, 7, 2, C["senku_coat_s"])

        r(-4, 2, 8, 1, C["senku_belt"])
        r(-1, 1, 2, 1, "#D4A818")

        r(-4,-5, 8, 8, C["senku_coat"])
        r(-1,-5, 1, 7, C["senku_coat_s"])
        r(-4,-5, 1, 8, C["senku_coat_s"])
        r( 3,-5, 1, 8, C["senku_coat_s"])

        r(-6,-4+arm, 2, 6, C["senku_coat"])
        r(-6,-2+arm, 2, 2, C["senku_coat_s"])
        r(-7, 1+arm, 2, 2, C["senku_skin"])

        r( 4,-4-arm, 2, 6, C["senku_coat"])
        r( 4,-2-arm, 2, 2, C["senku_coat_s"])
        r( 5, 1-arm, 2, 2, C["senku_skin"])
        r( 5,-1-arm, 2, 1, "#C0D8E8")
        r( 4, 0-arm, 3, 4, C["senku_flask"])
        oval(4, 0-arm, 3, 2, "#88CCFF")

        r(-2,-6, 4, 2, C["senku_skin"])

        r(-5,-16, 10, 10, C["senku_skin"])
        r( 3,-16, 2, 10, "#E0B890")

        r(-4,-13, 2, 1, C["senku_mark"])
        r( 2,-11, 2, 1, C["senku_mark"])
        r(-3, -9, 1, 1, C["senku_mark"])
        r(-2,-14, 1, 8, "#D8B890")

        r(-4,-12, 2, 2, "#000000")
        r(-4,-12, 2, 2, "#000000")
        oval(-4,-12, 2, 2, "#CC1111")
        r(-3,-12, 1, 1, "#FFFFFF")
        r( 2,-12, 2, 2, "#000000")
        oval( 2,-12, 2, 2, "#CC1111")
        r( 2,-12, 1, 1, "#FFFFFF")

        r(-5,-14, 3, 1, C["senku_brow"])
        r( 2,-14, 3, 1, C["senku_brow"])

        r(-2,-9, 4, 1, "#C07060")
        r(-1,-9, 1, 1, "#FF8870")

        r(-5,-17, 10, 3, C["senku_hair_w"])

        r(-5,-18, 10, 4, C["senku_hair_g"])
        r(-4,-24, 2, 7, C["senku_hair_g"])
        r(-1,-26, 2, 8, C["senku_hair_l"])
        r( 2,-24, 2, 7, C["senku_hair_g"])

        r(-7,-15, 2, 8, C["senku_hair_g"])
        r( 5,-15, 2, 8, C["senku_hair_g"])

        r(-3,-22, 1, 3, C["senku_hair_l"])
        r( 1,-24, 1, 4, "#6AC88A")

        r(-4,-6, 8, 1, C["senku_belt"])
        r(-3,-6, 1, 1, C["rock"])
        r(-1,-6, 1, 1, C["rock_light"])
        r( 1,-6, 1, 1, C["rock_dark"])

    # ══════════════════════════════════════════════════════════
    #  PARTICULAS — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_particles(self):
        cv = self.cv
        for p in self.particles:
            a  = max(0, p["life"] / p["max_life"])
            sz = max(1, int(p["size"]*a))
            cv.create_rectangle(p["x"],p["y"],p["x"]+sz,p["y"]+sz,
                               fill=p["color"],outline="")

    # ══════════════════════════════════════════════════════════
    #  PANEL DE CREADORES — integrado en el canvas
    #  Esquina inferior izquierda, semitransparente, no bloquea nodos
    # ══════════════════════════════════════════════════════════
    def _draw_creators_panel(self):
        cv   = self.cv
        tick = self.anim_tick

        # Dimensiones del panel
        PX   = 2       # x inicio
        PY   = 210     # y inicio (zona de cielo/fondo, no cubre nodos)
        PW   = 166     # ancho
        SLOT = 56      # alto por creador
        PH   = SLOT * 4 + 20

        # Fondo del panel con efecto de madera/piedra
        # Sombra exterior
        cv.create_rectangle(PX+3, PY+3, PX+PW+3, PY+PH+3,
                           fill="#0A0E06", outline="")
        # Fondo principal
        cv.create_rectangle(PX, PY, PX+PW, PY+PH,
                           fill="#0D1A08", outline=C["hud_border"], width=2)
        # Borde interno decorativo
        cv.create_rectangle(PX+2, PY+2, PX+PW-2, PY+PH-2,
                           fill="", outline="#1A3010", width=1)

        # Header del panel
        cv.create_rectangle(PX, PY, PX+PW, PY+16,
                           fill="#0A1406", outline="")
        cv.create_text(PX + PW//2, PY+8,
                      text="✦  CREADORES  ✦",
                      fill=C["hud_gold"],
                      font=("Courier", 7, "bold"))
        cv.create_line(PX+2, PY+16, PX+PW-2, PY+16,
                      fill=C["hud_border"], width=1)

        # Cada creador
        for i, cr in enumerate(CREATORS):
            sy0 = PY + 18 + i * SLOT
            sy1 = sy0 + SLOT - 2
            hov = (self.cr_hover == i)

            # Fondo slot
            slot_bg = "#111E0A" if not hov else "#182A10"
            cv.create_rectangle(PX+2, sy0, PX+PW-2, sy1,
                               fill=slot_bg, outline="")

            # Borde superior dorado si hover
            if hov:
                cv.create_line(PX+2, sy0, PX+PW-2, sy0,
                              fill=C["hud_gold"], width=1)

            # Franja de hierba animada en la base del slot
            for gx in range(PX+3, PX+PW-3, 6):
                gh = 3 + int(2*math.sin(gx*0.7 + tick*0.05 + i*1.2))
                cv.create_line(gx, sy1-5, gx+1, sy1-5-gh,
                              fill=C["grass_mid"], width=1)

            # Sprite pixel-art del creador (pequeño, S=1.5)
            sx = PX + 22
            sy = sy0 + SLOT//2 + int(2*math.sin(tick*0.08 + i*0.9))
            self._draw_creator_sprite(cv, sx, sy, cr, hov)

            # Nombre en plaquita de madera
            nx = PX + 44
            cv.create_rectangle(nx, sy0+4, PX+PW-4, sy0+16,
                               fill="#1A0E06", outline=C["wood_dark"])
            name_col = C["hud_gold"] if hov else C["hud_text"]
            cv.create_text(nx + (PX+PW-4-nx)//2, sy0+10,
                          text=cr["name"].upper(),
                          fill=name_col,
                          font=("Courier", 5, "bold"))

            # Badge de rol
            cv.create_rectangle(nx, sy0+20, nx+36, sy0+30,
                               fill="#081408", outline=C["hud_accent"], width=1)
            cv.create_text(nx+18, sy0+25,
                          text=cr["role"],
                          fill=C["hud_accent"],
                          font=("Courier", 5, "bold"))

            # Barra de progreso decorativa (stat aleatoria por seed)
            rng = random.Random(i * 77771)
            bw_max = PX+PW-4 - nx
            for si2, sc in enumerate(["#48C878","#48B8E8","#E8C840"]):
                byi = sy0 + 34 + si2*6
                val = rng.randint(45, 98)
                bfill = int(bw_max * val / 100)
                cv.create_rectangle(nx, byi, nx+bw_max, byi+4,
                                   fill="#060E04", outline="")
                cv.create_rectangle(nx, byi, nx+bfill, byi+4,
                                   fill=sc, outline="")

            # Separador entre creadores
            if i < 3:
                cv.create_line(PX+4, sy1, PX+PW-4, sy1,
                              fill=C["hud_border"], width=1)

    # ── Menú emergente de creadores ─────────────────────────────
    def _show_creators_menu(self):
        """Abre una ventana emergente con el panel de creadores (con sprites pixel-art)"""
        win = tk.Toplevel(self)
        win.title("✦ CREADORES ✦")
        win.resizable(False, False)
        win.configure(bg=C["hud_bg"])
        
        # Centrar ventana respecto a la ventana principal
        self.update_idletasks()
        x = self.winfo_x() + self.winfo_width() // 2 - 220
        y = self.winfo_y() + self.winfo_height() // 2 - 300
        win.geometry(f"440x600+{max(0, x)}+{max(0, y)}")
        
        # Título
        title_frame = tk.Frame(win, bg="#0A1406")
        title_frame.pack(fill="x", padx=10, pady=10)
        tk.Label(title_frame, text="✦  CREADORES - NeoChem  ✦",
                 bg="#0A1406", fg=C["hud_gold"],
                 font=("Courier", 11, "bold")).pack()
        
        # Canvas para dibujar creadores con sprites
        canvas_creators = tk.Canvas(win, bg=C["hud_bg"], highlightthickness=0,
                                    width=420, height=480)
        canvas_creators.pack(padx=10, pady=5, fill="both", expand=True)
        
        # Dibujar cada creador con sprite pixel-art
        Y_START = 20
        SLOT_H = 110
        
        for i, cr in enumerate(CREATORS):
            y_pos = Y_START + i * SLOT_H
            
            # Fondo del slot
            slot_bg = "#0D1A08"
            canvas_creators.create_rectangle(2, y_pos, 418, y_pos + SLOT_H,
                                            fill=slot_bg, outline=C["hud_border"], width=1)
            
            # Franja de hierba decorativa
            for gx in range(5, 415, 6):
                gh = 3 + int(2*math.sin(gx*0.7 + i*1.2))
                canvas_creators.create_line(gx, y_pos + SLOT_H - 5,
                                          gx+1, y_pos + SLOT_H - 5 - gh,
                                          fill=C["grass_mid"], width=1)
            
            # Sprite pixel-art del creador
            sx = 30
            sy = y_pos + SLOT_H // 2
            self._draw_creator_sprite_menu(canvas_creators, sx, sy, cr)
            
            # Nombre en plaquita
            nx = 70
            canvas_creators.create_rectangle(nx, y_pos+10, 410, y_pos+25,
                                            fill="#1A0E06", outline=C["wood_dark"])
            canvas_creators.create_text(nx + 170, y_pos+17.5,
                                       text=cr["name"].upper(),
                                       fill=C["hud_gold"],
                                       font=("Courier", 7, "bold"))
            
            # Badge de rol
            canvas_creators.create_rectangle(nx, y_pos+30, nx+60, y_pos+42,
                                            fill="#081408", outline=C["hud_accent"], width=1)
            canvas_creators.create_text(nx+30, y_pos+36,
                                       text=cr["role"],
                                       fill=C["hud_accent"],
                                       font=("Courier", 6, "bold"))
            
            # Barras de progreso (stats)
            rng = random.Random(i * 77771)
            bx = nx + 65
            bw_max = 340 - bx
            colors = ["#48C878","#48B8E8","#E8C840"]
            labels = ["SKL","INT","CRE"]
            for si, (sc, lbl) in enumerate(zip(colors, labels)):
                byi = y_pos + 48 + si*8
                val = rng.randint(55, 98)
                bfill = int(bw_max * val / 100)
                
                # Label
                canvas_creators.create_text(bx - 25, byi+3,
                                          text=lbl, fill=sc,
                                          font=("Courier", 5, "bold"))
                # Barra
                canvas_creators.create_rectangle(bx, byi, bx+bw_max, byi+5,
                                                fill="#060E04", outline="")
                canvas_creators.create_rectangle(bx, byi, bx+bfill, byi+5,
                                                fill=sc, outline="")
        
        # Botón cerrar
        btn_close = tk.Button(win, text="Cerrar", bg=C["hud_accent"],
                              fg=C["hud_bg"], font=("Courier", 10, "bold"),
                              command=win.destroy, activebackground=C["hud_gold"],
                              padx=20, pady=5)
        btn_close.pack(pady=10)
        
        # Hacer ventana modal
        win.grab_set()

    # ── Dibuja sprite pixel-art en ventana de creadores ──────────
    def _draw_creator_sprite_menu(self, cv, cx, cy, cr):
        """Dibuja sprite pixel-art del creador en la ventana menú"""
        S = 1.5  # escala ligeramente mayor que en canvas
        
        def r(rx, ry, rw, rh, fill, ol=""):
            cv.create_rectangle(
                cx + rx*S, cy + ry*S,
                cx + (rx+rw)*S, cy + (ry+rh)*S,
                fill=fill, outline=ol)
        
        def ov(rx, ry, rw, rh, fill):
            cv.create_oval(
                cx + rx*S, cy + ry*S,
                cx + (rx+rw)*S, cy + (ry+rh)*S,
                fill=fill, outline="")
        
        sk  = cr["skin"];   sk2 = cr["skin2"]
        h   = cr["hair"];   h2  = cr["hair2"]
        ey  = cr["eye"]
        sh  = cr["shirt"];  sh2 = cr["shirt2"]
        pt  = cr["pants"];  pt2 = cr["pants2"]
        bo  = cr["shoes"]
        
        # Sombra
        ov(-5,10,10,3,"#0A0A0A")
        
        # Zapatos
        r(-3,8,3,3,bo); r(1,8,3,3,bo)
        
        # Pantalón
        r(-3,3,6,6,pt); r(-3,6,2,3,pt2); r(2,6,2,3,pt2)
        
        # Cuerpo
        r(-4,-4,8,8,sh); r(-4,-1,1,6,sh2); r(3,-1,1,6,sh2)
        
        # Brazos
        r(-6,-3,2,7,sh); r(-6,2,2,2,sh2); r(-7,4,2,2,sk)
        r( 4,-3,2,7,sh); r( 4,2,2,2,sh2); r( 5,4,2,2,sk)
        
        # Cuello
        r(-1,-4,2,1,sk)
        
        # Cabeza
        r(-3,-6,6,2,h);  r(-4,-4,1,3,h2);  r(3,-4,1,3,h2)
        r(-3,-4,6,2,sk)
        
        # Ojos
        ov(-2,-2,1,1,ey); ov(1,-2,1,1,ey)

    # ── Sprite pixel-art para el panel de creadores ───────────
    def _draw_creator_sprite(self, cv, cx, cy, cr, hovered):
        S = 1   # escala reducida para caber en el panel

        def r(rx, ry, rw, rh, fill, ol=""):
            cv.create_rectangle(
                cx + rx*S, cy + ry*S,
                cx + (rx+rw)*S, cy + (ry+rh)*S,
                fill=fill, outline=ol)

        def ov(rx, ry, rw, rh, fill):
            cv.create_oval(
                cx + rx*S, cy + ry*S,
                cx + (rx+rw)*S, cy + (ry+rh)*S,
                fill=fill, outline="")

        sk  = cr["skin"];  sk2 = cr["skin2"]
        h   = cr["hair"];  h2  = cr["hair2"]
        ey  = cr["eye"]
        sh  = cr["shirt"]; sh2 = cr["shirt2"]
        pt  = cr["pants"]; pt2 = cr["pants2"]
        bo  = cr["shoes"]

        # Sombra
        ov(-5,10,10,3,"#0A0A0A")

        # Zapatos
        r(-3,8,3,3,bo); r(1,8,3,3,bo)

        # Pantalón
        r(-3,3,6,6,pt); r(-3,6,2,3,pt2); r(2,6,2,3,pt2)

        # Cuerpo
        r(-4,-4,8,8,sh); r(-4,-1,1,6,sh2); r(3,-1,1,6,sh2)

        # Brazos
        r(-6,-3,2,7,sh); r(-6,2,2,2,sh2); r(-7,4,2,2,sk)
        r( 4,-3,2,7,sh); r( 4,2,2,2,sh2); r( 5,4,2,2,sk)

        # Cuello + cabeza
        r(-1,-5,3,2,sk)
        r(-4,-14,9,9,sk); r(3,-14,1,9,sk2)

        # Ojos
        ov(-3,-12,2,2,ey); r(-2,-12,1,1,"#FFFFFF")
        ov( 1,-12,2,2,ey); r( 2,-12,1,1,"#FFFFFF")

        # Nariz
        r(0,-10,1,1,sk2)

        # Boca
        r(-2,-8,4,1,"#8A4040")
        if hovered:
            r(-1,-8,2,1,"#FF9988")

        # ── Pelo según estilo ─────────────────────────────────
        style = cr["hair_style"]

        if style == "curly":
            # Maria — crespo muy voluminoso
            r(-5,-15,10,4,h)
            r(-6,-18,3,5,h); r(-3,-21,3,5,h)
            r( 0,-20,3,5,h); r( 3,-18,3,5,h)
            r(-7,-14,2,6,h); r( 5,-14,2,6,h)
            r(-5,-22,4,3,h); r( 1,-23,4,3,h)
            r(-4,-19,1,2,h2); r(-1,-22,1,2,h2); r(2,-21,1,2,h2)
            r(-2,-24,2,2,h)

        elif style == "long":
            # Angela — largo liso castaño con toque rubio
            r(-5,-16,10,4,h)
            r(-6,-14,2,22,h); r( 4,-14,2,22,h)
            r(-5,-18,10,3,h)
            r(-3,-17,2,14,h2); r(1,-16,1,10,h2)
            r(-2,-16,2,5,h2)

        elif style == "short":
            # Brayan — corto castaño
            r(-5,-17,10,5,h)
            r(-5,-14,2,3,h); r(3,-14,2,3,h)
            r(-4,-19,8,3,h); r(-2,-20,4,2,h)
            r(-2,-18,3,2,h2)

        elif style == "spiky":
            # Kevin — picos negros
            r(-5,-15,10,4,h)
            r(-4,-23,2,9,h); r(-1,-25,2,10,h); r(2,-23,2,9,h)
            r(-6,-14,2,6,h); r( 4,-14,2,6,h)
            r(-3,-21,1,3,h2); r(0,-23,1,3,h2)

        # ── Accesorios ────────────────────────────────────────
        acc = cr["accessory"]

        if acc == "book":
            # Libro (Maria)
            r(-9,1,4,6,"#D8C88A"); r(-9,1,4,1,"#C8A858")
            r(-9,1,1,6,"#A88840"); r(-8,4,3,1,"#B89848")

        elif acc == "flask":
            # Frasco azul (Angela)
            r(6,-1,1,1,"#C0D8E8"); r(5,0,3,4,"#48A8E8")
            ov(5,0,2,2,"#88CCFF")

        elif acc == "laptop":
            # Laptop (Brayan)
            r(-10,2,6,4,"#484848"); r(-10,5,6,1,"#303030")
            r(-10,6,6,2,"#404040"); r(-9,3,4,2,"#44FF44")

        elif acc == "brush":
            # Pincel (Kevin)
            r(6,-3,1,9,"#C8783A"); r(6,-5,1,3,"#E8E8D8")
            r(5,-5,1,2,"#C84848")

    # ── Detección de hover para el panel de creadores ─────────
    def _on_motion(self, event):
        PX, PY, PW, SLOT = 2, 210, 166, 56
        PH = SLOT * 4 + 20
        mx, my = event.x, event.y

        if PX <= mx <= PX+PW and PY+18 <= my <= PY+PH:
            idx = (my - PY - 18) // SLOT
            self.cr_hover = max(0, min(3, idx))
        else:
            self.cr_hover = -1

    # ══════════════════════════════════════════════════════════
    #  GAME OVER — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_game_over(self):
        cv = self.cv; W,H = self.W,self.H; tick = self.anim_tick

        cv.create_rectangle(0,0,W,H,fill="#0A0F08",outline="")
        rng = random.Random(42)
        for _ in range(20):
            x1 = rng.randint(0,W); y1 = rng.randint(0,H)
            x2 = x1+rng.randint(30,80); y2 = y1+rng.randint(20,50)
            cv.create_rectangle(x1,y1,x2,y2,fill="#111810",outline="#1A2412")

        bx,by,bw,bh = 110,70,480,320
        cv.create_rectangle(bx+4,by+4,bx+bw+4,by+bh+4,fill="#060A04",outline="")
        cv.create_rectangle(bx,by,bx+bw,by+bh,fill="#121E0E",
                           outline=C["rock_dark"],width=3)
        cv.create_rectangle(bx+4,by+4,bx+bw-4,by+bh-4,
                           fill="",outline="#5A4A18",width=1)

        cv.create_text(W//2,by+36,text="⬡  PETRIFICADO  ⬡",
                      fill=C["rock_light"],font=("Courier",18,"bold"))
        cv.create_text(W//2,by+62,text="GAME  OVER",
                      fill=C["hud_red"],font=("Courier",20,"bold"))
        cv.create_text(W//2,by+84,
                      text='"La ciencia de Senku no fue suficiente... esta vez"',
                      fill="#4A6A3A",font=("Courier",8,"italic"))

        self._draw_player_stone(W//2, by+148)

        cv.create_rectangle(W//2-100,by+188,W//2+100,by+208,
                           fill="#0A1408",outline=C["rock_dark"])
        cv.create_text(W//2,by+198,
                      text=f"NeoCoins: {self.coins}     Nivel: {self.level}",
                      fill=C["rock_light"],font=("Courier",8))

        pulse = 0.6 + 0.4*math.sin(tick*0.08)
        rc = "#%02X%02X00" % (int(200*pulse+55), int(120*pulse+20))
        cv.create_rectangle(W//2-110,by+220,W//2+110,by+248,
                           fill=rc,outline=C["hud_gold"],width=2,tags="btn_retry")
        cv.create_text(W//2,by+234,text="▶  REINTENTAR",
                      fill="#000000",font=("Courier",11,"bold"),tags="btn_retry")

        cv.create_rectangle(W//2-70,by+256,W//2+70,by+278,
                           fill="#141E0E",outline=C["rock_dark"],width=1,tags="btn_quit")
        cv.create_text(W//2,by+267,text="SALIR",
                      fill=C["rock_light"],font=("Courier",9,"bold"),tags="btn_quit")

        cv.tag_bind("btn_retry","<Button-1>",lambda e:self._restart())
        cv.tag_bind("btn_quit", "<Button-1>",lambda e:self.destroy())

    # ══════════════════════════════════════════════════════════
    #  VICTORIA — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _draw_victory(self):
        cv = self.cv; W,H = self.W,self.H; tick = self.anim_tick

        cv.create_rectangle(0,0,W,H,fill="#080E04",outline="")

        flask_colors = [C["senku_flask"],C["hud_accent"],C["hud_gold"],C["hud_red"],C["node_done"]]
        for i in range(0,W,50):
            t  = (tick*0.05 + i*0.08) % (2*math.pi)
            fy = 15 + int((H-40)*(0.5+0.5*math.sin(t)))
            fc = flask_colors[(i//50) % 5]
            cv.create_oval(i+16,fy,i+24,fy+8,fill=fc,outline="")

        bx,by,bw,bh = 80,45,540,375
        cv.create_rectangle(bx+4,by+4,bx+bw+4,by+bh+4,fill="#030802",outline="")
        cv.create_rectangle(bx,by,bx+bw,by+bh,fill="#0A1808",
                           outline=C["hud_accent"],width=3)
        cv.create_rectangle(bx+5,by+5,bx+bw-5,by+bh-5,
                           fill="",outline="#2A5A18",width=1)

        p  = 0.65+0.35*math.sin(tick*0.06)
        gc = "#%02X%02X%02X" % (int(68*p),int(255*p),int(40*p))
        cv.create_text(W//2,by+35,text="★  ¡CIVILIZACION RESTAURADA!  ★",
                      fill=gc,font=("Courier",12,"bold"))
        cv.create_text(W//2,by+60,text="YOU  WIN",
                      fill=C["hud_gold"],font=("Courier",24,"bold"))

        flask_data = [
            (bx+50, by+120, C["senku_flask"]),
            (bx+130,by+115,"#E84848"),
            (bx+210,by+122,C["hud_accent"]),
            (bx+bw-140,by+118,C["hud_gold"]),
            (bx+bw-60, by+115,"#AA44FF"),
        ]
        for fx,fy,fc in flask_data:
            self._draw_flask_iso(fx,fy,fc)

        cv.create_text(W//2,by+148,
                      text='"10,000,000,000% de ciencia!"',
                      fill="#7ACC55",font=("Courier",10,"italic"))
        cv.create_text(W//2,by+164,text="— Senku Ishigami",
                      fill=C["rock_light"],font=("Courier",8))

        cv.create_rectangle(bx+50,by+182,bx+bw-50,by+230,
                           fill="#080E06",outline=C["rock_dark"],width=1)
        cv.create_text(W//2,by+197,text=f"NeoCoins totales: {self.coins}",
                      fill=C["hud_gold"],font=("Courier",11,"bold"))
        cv.create_text(W//2,by+216,text="Niveles superados: 8 / 8  ★★★★★★★★",
                      fill=C["hud_accent"],font=("Courier",9,"bold"))

        pulse2 = 0.6+0.4*math.sin(tick*0.07)
        g2 = "#00%02X00" % int(200*pulse2+55)
        cv.create_rectangle(W//2-120,by+242,W//2+120,by+268,
                           fill=g2,outline=C["hud_accent"],width=2,tags="btn_win_retry")
        cv.create_text(W//2,by+255,text="▶  JUGAR DE NUEVO",
                      fill="#000000",font=("Courier",11,"bold"),tags="btn_win_retry")

        cv.create_rectangle(W//2-70,by+276,W//2+70,by+298,
                           fill="#080E04",outline=C["rock_dark"],width=1,tags="btn_win_quit")
        cv.create_text(W//2,by+287,text="SALIR",
                      fill=C["rock_light"],font=("Courier",9,"bold"),tags="btn_win_quit")

        cv.tag_bind("btn_win_retry","<Button-1>",lambda e:self._restart())
        cv.tag_bind("btn_win_quit", "<Button-1>",lambda e:self.destroy())

    def _draw_player_stone(self, cx, cy):
        cv = self.cv; S = 2
        def r(rx,ry,rw,rh,fill,ol=""):
            cv.create_rectangle(cx+rx*S,cy+ry*S,cx+(rx+rw)*S,cy+(ry+rh)*S,
                               fill=fill,outline=ol)
        g = ["#707868","#808870","#686058","#787870","#909888"]
        r(-4,7,3,4,g[0]); r(1,7,3,4,g[0])
        r(-4,3,7,5,g[1]); r(-4,2,8,1,g[2])
        r(-4,-5,8,8,g[2])
        r(-6,-4,2,6,g[2]); r(4,-4,2,6,g[2])
        r(-2,-6,4,2,g[3]); r(-5,-16,10,10,g[3])
        r(-5,-18,10,4,g[0])
        r(-7,-15,2,8,g[0]); r(5,-15,2,8,g[0])
        r(-4,-24,2,7,g[0]); r(-1,-26,2,8,g[1]); r(2,-24,2,7,g[0])
        r(-4,-12,2,2,g[0]); r(2,-12,2,2,g[0])
        cv.create_line(cx-8,cy-14,cx-4,cy-8,fill="#484840",width=1)
        cv.create_line(cx+2,cy-10,cx+6,cy-4,fill="#484840",width=1)
        cv.create_line(cx-2,cy-4, cx+4,cy+2,fill="#484840",width=1)
        cv.create_line(cx-6,cy+2, cx-2,cy+8,fill="#484840",width=1)

    # ══════════════════════════════════════════════════════════
    #  MOVIMIENTO — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _move_dir(self, direction):
        if self.walking or self.game_over or self.victory:
            return
        cur = self.nodes[self.cur_node]
        best, best_score = -1, -9999
        for ai, bi in PATH_LINKS:
            other = bi if ai==self.cur_node else (ai if bi==self.cur_node else -1)
            if other < 0 or not self.nodes[other]["unlocked"]:
                continue
            dx = self.nodes[other]["x"] - cur["x"]
            score = dx * direction
            if score > 0 and score > best_score:
                best_score, best = score, other
        if best >= 0:
            self._walk_to(best)

    def _on_click(self, event):
        if self.game_over or self.victory:
            return
        for i, node in enumerate(self.nodes):
            if not node["unlocked"]: continue
            if math.hypot(event.x-node["x"], event.y-node["y"]) < 26:
                if i == self.cur_node:
                    self._enter_node()
                else:
                    conn = any((a==self.cur_node and b==i) or (b==self.cur_node and a==i)
                              for a,b in PATH_LINKS)
                    if conn:
                        self._walk_to(i)
                return

    def _walk_to(self, idx):
        if self.walking: return
        self.walk_from = self.cur_node
        self.walk_to   = idx
        self.walk_prog = 0.0
        self.walking   = True

    # ══════════════════════════════════════════════════════════
    #  MISIONES — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _enter_node(self):
        if self.walking or self.game_over or self.victory: return
        node = self.nodes[self.cur_node]
        if not node["unlocked"]: return
        if node["cleared"]: return
        lvl = node["id"]
        if lvl in MISSIONS:
            self._show_mission(lvl)

    def _show_mission(self, lvl):
        m = MISSIONS[lvl]
        win = tk.Toplevel(self)
        win.title(m["title"])
        win.configure(bg=C["card2_bg"])
        win.resizable(False, False)
        win.grab_set()
        win.geometry("580x460")
        win.update_idletasks()
        ox = self.winfo_x() + (self.winfo_width()-580)//2
        oy = self.winfo_y() + (self.winfo_height()-460)//2
        win.geometry(f"580x460+{ox}+{oy}")

        ft   = ("Courier",11,"bold")
        fb   = ("Courier", 9)
        fbtn = ("Courier", 9,"bold")

        header = tk.Frame(win, bg="#1A3010", height=44)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text=m["title"], bg="#1A3010", fg=C["hud_gold"],
                 font=ft).pack(pady=10)

        tk.Frame(win, bg=C["card_border"], height=2).pack(fill="x")

        story_frame = tk.Frame(win, bg=C["card_bg"], padx=16, pady=10,
                               highlightbackground=C["card_border"],
                               highlightthickness=1)
        story_frame.pack(fill="x", padx=18, pady=8)
        tk.Label(story_frame, text=m["story"], bg=C["card_bg"], fg="#C8DEB8",
                 font=fb, justify="left", wraplength=520).pack(anchor="w")

        answered    = [False]
        result_var  = tk.StringVar()

        def answer(idx, opt_btns_ref):
            if answered[0]: return
            answered[0] = True
            correct = (idx == m["correct"])

            for bi, btn in enumerate(opt_btns_ref):
                btn.config(state="disabled", cursor="")
                if bi == m["correct"]:
                    btn.config(bg="#0E3010", fg=C["hud_accent"],
                              highlightbackground=C["hud_accent"], highlightthickness=2)
                elif bi == idx and not correct:
                    btn.config(bg="#3A0808", fg=C["hud_red"],
                              highlightbackground=C["hud_red"], highlightthickness=2)

            if correct:
                self.coins  += m["reward"]
                self.energy  = min(100, self.energy+10)
                self.level   = max(self.level, lvl+1)
                for ni in UNLOCK_ON_CLEAR.get(lvl, []):
                    if ni < len(self.nodes):
                        self.nodes[ni]["unlocked"] = True
                self.nodes[lvl-1]["cleared"] = True
                self._spawn_particles(self.nodes[lvl-1]["x"],
                                     self.nodes[lvl-1]["y"]-14, C["p_gold"], 22)
                result_var.set(f"✓  CORRECTO!\n\n{m['senku']}\n\n+{m['reward']} NeoCoins  +10 Stamina")
                lbl_res.config(fg=C["hud_accent"])
                if all(self.nodes[ni]["cleared"] for ni in REQUIRED_FOR_VICTORY):
                    win.after(1300, lambda: (win.destroy(), self._trigger_victory()))
                else:
                    btn_cont.pack(pady=8)
            else:
                self.energy = max(0, self.energy-20)
                self.lives  = max(0, self.lives-1)
                result_var.set(f"✗  INCORRECTO!\n\n{m['fail']}\n\n-20 Stamina  -1 Vida")
                lbl_res.config(fg=C["hud_red"])
                btn_cont.pack(pady=8)
                if self.lives <= 0 or self.energy <= 0:
                    win.after(1400, lambda: (win.destroy(), self._trigger_game_over()))

        opts_frame = tk.Frame(win, bg=C["card2_bg"])
        opts_frame.pack(fill="x", padx=18, pady=2)

        opt_btns = []
        for i, opt in enumerate(m["opts"]):
            btn = tk.Button(opts_frame, text=opt,
                           bg=C["card_bg"], fg="#C8DEB8",
                           activebackground="#1A2E14",
                           font=fbtn, relief="flat", bd=0,
                           padx=12, pady=8, anchor="w",
                           cursor="hand2",
                           highlightbackground=C["card_border"],
                           highlightthickness=1)
            btn.pack(fill="x", pady=2)
            opt_btns.append(btn)

        for i, btn in enumerate(opt_btns):
            btn.config(command=lambda i=i: answer(i, opt_btns))

        lbl_res = tk.Label(win, textvariable=result_var,
                          bg=C["card2_bg"], fg=C["hud_accent"],
                          font=("Courier",8), justify="center", wraplength=540)
        lbl_res.pack(pady=4)

        btn_cont = tk.Button(win, text="CONTINUAR  ▶",
                            bg=C["node_active"], fg="#0A0A04",
                            activebackground=C["hud_gold"],
                            font=("Courier",10,"bold"),
                            relief="flat", padx=14, pady=6,
                            cursor="hand2", command=win.destroy)

    # ══════════════════════════════════════════════════════════
    #  UTILIDADES — ORIGINAL INTACTO
    # ══════════════════════════════════════════════════════════
    def _trigger_game_over(self):
        self.game_over = True; self.walking = False

    def _trigger_victory(self):
        self.victory = True; self.walking = False

    def _restart(self):
        self.game_over = False; self.victory = False
        self._init_state(); self._bind_keys()

    def _spawn_particles(self, x, y, color, n=10):
        for _ in range(n):
            self.particles.append({
                "x": x, "y": y,
                "vx": (random.random()-0.5)*5,
                "vy": -random.random()*4-1,
                "size": random.random()*4+2,
                "color": color,
                "life": 32+random.randint(0,20),
                "max_life": 52,
            })


# ══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = NeoChem()
    app.mainloop()